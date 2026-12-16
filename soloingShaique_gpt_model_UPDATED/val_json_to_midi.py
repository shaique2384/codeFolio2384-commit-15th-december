"""Convert quantized frame-level pitch/amplitude JSON (e.g., val.json / val_raw.json)
into a 32nd-note-quantized MIDI file suitable for DAW piano-roll inspection.

Musical & physical constraints enforced:
1. 32nd-note grid quantization: snaps `beat_120bpm` to 0.125-beat steps
   (8 steps/beat, 32 steps/bar at 120 BPM in 4/4).
2. Rest stacking: consecutive non-sounding frames accumulate into one silent
   gap (delta ticks) before the next note.
3. Articulation merging: consecutive frames with the same pitch merge into one
   sustained note with added duration.
4. Diatonic pitch-class filter, guitar range (MIDI 40..88), and <=11-semitone
   leap guardrail in C major.
"""

import argparse
import json
from mido import Message, MetaMessage, MidiFile, MidiTrack, bpm2tempo
from music21 import pitch as m21_pitch, scale as m21_scale

MIN_GUITAR_MIDI = 40          # E2 (low E open string)
MAX_GUITAR_MIDI = 88          # E6 (24th fret on high E string)
MAX_LEAP_SEMITONES = 11       # Strict cap: no melodic leap > 11 semitones
SUBDIVISIONS_PER_BEAT = 8     # 32nd notes in 4/4 time (0.125 beats/step)
STEP_BEATS = 1.0 / SUBDIVISIONS_PER_BEAT

C_MAJOR_SCALE = m21_scale.MajorScale("C")
C_MAJOR_PCS = {p.pitchClass for p in C_MAJOR_SCALE.getPitches("C1", "C8")}


def _snap_to_c_scale_in_range(
    midi_val, min_midi=MIN_GUITAR_MIDI, max_midi=MAX_GUITAR_MIDI
):
    """Snap `midi_val` to the nearest C-major pitch class inside `[min_midi, max_midi]`."""
    clamped = max(min_midi, min(max_midi, int(round(midi_val))))
    if m21_pitch.Pitch(midi=clamped).pitchClass in C_MAJOR_PCS:
        return clamped

    for offset in range(1, 12):
        candidates = []
        up = clamped + offset
        down = clamped - offset
        if up <= max_midi and m21_pitch.Pitch(midi=up).pitchClass in C_MAJOR_PCS:
            candidates.append(up)
        if down >= min_midi and m21_pitch.Pitch(midi=down).pitchClass in C_MAJOR_PCS:
            candidates.append(down)
        if candidates:
            return min(candidates, key=lambda n: (abs(n - clamped), n))

    return clamped


def _fold_into_max_interval(
    target_midi,
    anchor_midi,
    max_semitones=MAX_LEAP_SEMITONES,
    min_midi=MIN_GUITAR_MIDI,
    max_midi=MAX_GUITAR_MIDI,
):
    """Octave-fold `target_midi` so `|val - anchor_midi| <= max_semitones` in C major."""
    folded = int(target_midi)
    while folded - anchor_midi > max_semitones:
        folded -= 12
    while anchor_midi - folded > max_semitones:
        folded += 12

    snapped = _snap_to_c_scale_in_range(folded, min_midi=min_midi, max_midi=max_midi)
    if abs(snapped - anchor_midi) <= max_semitones:
        return snapped

    lo = max(min_midi, anchor_midi - max_semitones)
    hi = min(max_midi, anchor_midi + max_semitones)
    in_window = [
        n for n in range(lo, hi + 1) if m21_pitch.Pitch(midi=n).pitchClass in C_MAJOR_PCS
    ]
    if in_window:
        return min(in_window, key=lambda n: (abs(n - folded), abs(n - anchor_midi), n))

    return max(lo, min(hi, folded))


def _sanitize_note_sequence(raw_notes):
    """Apply scale, range, <=11-semitone leap cap, and same-pitch merging rules."""
    if not raw_notes:
        return []

    sanitized = []
    prev_pitch = None

    for start_tick, end_tick, raw_pitch, vel in raw_notes:
        if end_tick <= start_tick:
            continue

        p = _snap_to_c_scale_in_range(raw_pitch)

        if prev_pitch is not None and abs(p - prev_pitch) > MAX_LEAP_SEMITONES:
            p = _fold_into_max_interval(
                p, prev_pitch, max_semitones=MAX_LEAP_SEMITONES
            )

        if sanitized and sanitized[-1][2] == p:
            prev_start, prev_end, prev_p, prev_vel = sanitized[-1]
            # Merge adjacent same-pitch notes (including across 0-gap boundaries)
            if start_tick <= prev_end:
                sanitized[-1] = (
                    prev_start,
                    max(prev_end, end_tick),
                    prev_p,
                    max(prev_vel, vel),
                )
                prev_pitch = p
                continue

        sanitized.append((start_tick, end_tick, p, vel))
        prev_pitch = p

    return sanitized


def _extract_raw_notes(frames, ticks_per_beat, step_ticks):
    """Quantize frames to 32nd-note steps, stack rests, and merge same-pitch runs."""
    raw_notes = []
    active = None       # (pitch, vel, start_step, end_step)
    rest_steps = 0
    last_end_step = 0

    def flush_active():
        nonlocal active, last_end_step
        if active is not None:
            pitch_int, vel, start_step, end_step = active
            if end_step > start_step:
                raw_notes.append(
                    (start_step * step_ticks, end_step * step_ticks, pitch_int, vel)
                )
                last_end_step = max(last_end_step, end_step)
            active = None

    for idx, fr in enumerate(frames):
        beat = float(fr.get("beat_120bpm", idx * STEP_BEATS))
        step_idx = max(0, int(round(beat * SUBDIVISIONS_PER_BEAT)))

        pitch = fr.get("midi_note")
        amp_val = fr.get("amp_128")
        amp_int = int(amp_val) if amp_val is not None else 80
        is_sounding = pitch is not None and amp_int > 0

        if not is_sounding:
            # Stack consecutive rests into a single duration gap
            if active is not None:
                flush_active()
            rest_steps = max(rest_steps, step_idx - last_end_step)
            continue

        pitch_int = int(pitch)
        vel = int(max(1, min(127, amp_int)))
        next_end_step = step_idx + 1

        if active is None:
            # Start after any stacked rest gap (honoring explicit beat_120bpm position)
            start_step = max(step_idx, last_end_step + rest_steps)
            active = (pitch_int, vel, start_step, max(start_step + 1, next_end_step))
            rest_steps = 0
        elif active[0] == pitch_int and rest_steps == 0 and step_idx <= active[3]:
            # Same consecutive MIDI pitch with no intervening rest: extend duration
            active = (
                active[0],
                max(active[1], vel),
                active[2],
                max(active[3], next_end_step),
            )
        else:
            flush_active()
            start_step = max(step_idx, last_end_step + rest_steps)
            active = (pitch_int, vel, start_step, max(start_step + 1, next_end_step))
            rest_steps = 0

    flush_active()
    return raw_notes


def val_json_to_midi(in_json="val.json", out_midi="val.midi", ticks_per_beat=480):
    """Read `in_json` frames and write a 32nd-note-quantized MIDI file to `out_midi`."""
    with open(in_json, "r", encoding="utf-8") as f:
        data = json.load(f)

    bpm = float(data.get("bpm", 120.0) or 120.0)
    frames = data.get("frames", [])

    if ticks_per_beat % SUBDIVISIONS_PER_BEAT != 0:
        raise ValueError(
            f"ticks_per_beat ({ticks_per_beat}) must be divisible by {SUBDIVISIONS_PER_BEAT}."
        )
    step_ticks = ticks_per_beat // SUBDIVISIONS_PER_BEAT  # 60 ticks at 480 TPB

    mid = MidiFile(ticks_per_beat=ticks_per_beat)
    tempo_track = MidiTrack()
    note_track = MidiTrack()
    mid.tracks.extend([tempo_track, note_track])

    tempo_track.append(MetaMessage("set_tempo", tempo=bpm2tempo(bpm), time=0))
    note_track.append(Message("program_change", program=0, time=0))

    raw_notes = _extract_raw_notes(
        frames, ticks_per_beat=ticks_per_beat, step_ticks=step_ticks
    )
    notes = _sanitize_note_sequence(raw_notes)

    events = []
    for on_t, off_t, pitch, vel in notes:
        events.append((on_t, 1, "note_on", pitch, vel))
        events.append((off_t, 0, "note_off", pitch, 0))
    events.sort(key=lambda e: (e[0], e[1]))

    cur_tick = 0
    for tick, _, mtype, pitch, vel in events:
        note_track.append(
            Message(mtype, note=pitch, velocity=vel, time=max(0, tick - cur_tick))
        )
        cur_tick = tick

    mid.save(out_midi)
    print(f"Wrote {len(notes)} notes @ {bpm} BPM (32nd grid) -> {out_midi}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(
        description="Convert pitch-tracked JSON frames to a 32nd-note-quantized MIDI file."
    )
    p.add_argument("--in-json", default="val.json", help="Input JSON path")
    p.add_argument("--out-midi", default="val.midi", help="Output MIDI path")
    args = p.parse_args()
    val_json_to_midi(args.in_json, args.out_midi)
