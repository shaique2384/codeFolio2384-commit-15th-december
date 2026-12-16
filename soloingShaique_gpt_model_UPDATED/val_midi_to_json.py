"""Sync a manually edited or quantized MIDI file back into a frame-level JSON
(such as val.json / val_raw.json) while preserving metadata and guarding
against beat-alignment mismatches.

Uses `mido` directly to parse delta ticks into beats so `music21` cannot
collapse or shift offsets on long MIDI files.
"""

import argparse
import bisect
import copy
import json
from mido import MidiFile

EPS = 1e-5
DEFAULT_STEP_BEATS = 0.125  # 32nd-note grid at 120 BPM in 4/4


def extract_notes_beats(midi_path):
    """Parse a MIDI file with mido and return sorted `(start_beat, end_beat, midi_note, vel)`."""
    mid = MidiFile(midi_path)
    tpb = max(1, int(mid.ticks_per_beat))
    notes = []

    for track in mid.tracks:
        cur_tick = 0
        # Map midi_note -> list of (start_tick, vel) stacks for overlapping/legato safety
        active = {}

        for msg in track:
            cur_tick += int(msg.time)

            if msg.type == "note_on" and msg.velocity > 0:
                active.setdefault(int(msg.note), []).append((cur_tick, int(msg.velocity)))
            elif msg.type == "note_off" or (msg.type == "note_on" and msg.velocity == 0):
                note_num = int(msg.note)
                stack = active.get(note_num)
                if stack:
                    start_tick, vel = stack.pop(0)
                    if not stack:
                        del active[note_num]
                    end_tick = max(start_tick + 1, cur_tick)
                    notes.append((start_tick / tpb, end_tick / tpb, note_num, vel))

        # Close any unclosed notes at track end
        for note_num, stack in active.items():
            for start_tick, vel in stack:
                end_tick = max(start_tick + 1, cur_tick)
                notes.append((start_tick / tpb, end_tick / tpb, note_num, vel))

    notes.sort(key=lambda item: (item[0], item[1], item[2]))
    return notes


def val_midi_to_json(
    base_json="val.json",
    edited_midi="val_cleaned.midi",
    out_json="val_cleaned.json",
    step_beats=DEFAULT_STEP_BEATS,
    gap_mode="rest",
):
    """Map note spans from `edited_midi` onto `base_json` frames and save `out_json`."""
    if step_beats <= 0:
        raise ValueError(f"step_beats must be > 0, got {step_beats}")
    if gap_mode not in {"rest", "preserve", "hold"}:
        raise ValueError(f"Unsupported gap_mode: {gap_mode}")

    with open(base_json, "r", encoding="utf-8") as f:
        data = copy.deepcopy(json.load(f))

    notes = extract_notes_beats(edited_midi)
    frames = data.get("frames", [])
    starts = [n[0] for n in notes]

    active_frames = 0
    changed_pitches = 0
    last_matched = None

    for idx, fr in enumerate(frames):
        beat = float(fr.get("beat_120bpm", idx * step_beats))
        right_idx = bisect.bisect_right(starts, beat + EPS)

        matched = None
        for i in range(right_idx - 1, -1, -1):
            start_b, end_b, pitch, vel = notes[i]
            if (start_b - EPS) <= beat < (end_b - EPS):
                matched = (pitch, vel)
                break

        old_pitch = fr.get("midi_note")
        old_amp = int(fr.get("amp_128") or 0)

        if matched is not None:
            new_pitch, new_vel = matched
            last_matched = matched
            if old_pitch != new_pitch or old_amp != new_vel:
                changed_pitches += 1
            fr["midi_note"] = new_pitch
            fr["amp_128"] = new_vel
            active_frames += 1
        elif gap_mode == "hold" and last_matched is not None:
            new_pitch, new_vel = last_matched
            if old_pitch != new_pitch or old_amp != new_vel:
                changed_pitches += 1
            fr["midi_note"] = new_pitch
            fr["amp_128"] = new_vel
            active_frames += 1
        elif gap_mode == "preserve":
            if old_pitch is not None and old_amp > 0:
                active_frames += 1
        else:  # "rest"
            if old_pitch is not None or old_amp != 0:
                changed_pitches += 1
            fr["midi_note"] = None
            fr["amp_128"] = 0

    if frames and (active_frames / len(frames)) < 0.05:
        midi_end = max((n[1] for n in notes), default=0.0)
        json_end = max(
            (float(fr.get("beat_120bpm", i * step_beats)) for i, fr in enumerate(frames)),
            default=0.0,
        )
        print(
            f"WARNING: Low active coverage ({active_frames}/{len(frames)} frames). "
            f"MIDI ends ~{midi_end:.2f} beats vs JSON ~{json_end:.2f} beats."
        )

    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print(
        f"Synced {len(notes)} MIDI notes into {len(frames)} frames "
        f"({active_frames} active, {changed_pitches} pitch/amp updates, mode={gap_mode}) -> {out_json}"
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(
        description="Sync manually edited MIDI back into frame-level JSON while keeping metadata intact."
    )
    p.add_argument("--base-json", default="val.json", help="Original frame JSON path")
    p.add_argument("--in-midi", default="val_cleaned.midi", help="Refined MIDI file path")
    p.add_argument("--out-json", default="val_cleaned.json", help="Output JSON file path")
    p.add_argument(
        "--step-beats",
        type=float,
        default=DEFAULT_STEP_BEATS,
        help="Fallback beat step when beat_120bpm is absent (default: 0.125)",
    )
    p.add_argument(
        "--gap-mode",
        choices=["rest", "preserve", "hold"],
        default="rest",
        help="How to handle frames outside MIDI note spans (default: rest)",
    )
    args = p.parse_args()
    val_midi_to_json(
        base_json=args.base_json,
        edited_midi=args.in_midi,
        out_json=args.out_json,
        step_beats=args.step_beats,
        gap_mode=args.gap_mode,
    )

# !python val_midi_to_json.py --base-json val_raw.json --in-midi val.midi --out-json val.json --gap-mode rest
