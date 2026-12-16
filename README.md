# `codeFolio2384-commit-15th-december`

Algorithmic composition scripts in Python (`music21`), real-time audio/DSP and `Gem` audiovisual patches in Pure Data / PlugData, neural sequence modeling pipelines for solo guitar improvisation, and LACM recital/composition works by **Mohammad Shaique Ali**.

This portfolio explores how structured musical constraints, formal grammars, real-time signal/data routing, and deep learning generate evolving harmonic, rhythmic, and textural behavior across symbolic, DSP, neural, and live ensemble environments.

## Performance & Recital Playlists
- **[MMus Thesis Recital](https://youtube.com/playlist?list=PLv7f22l4IHyn6BO_MauHuffgXyFtQnHYX&si=5f8n-Dd5Axfkk3rF)** *(2026 | Live Performance Video | Guitar & Ensemble)* — Master of Music in Guitar Performance thesis recital at the Los Angeles College of Music (LACM).
- **[Performance Playlist - Advanced Ensemble](https://youtube.com/playlist?list=PLv7f22l4IHykepNaEAEscX0UkgZU8gNF1&si=yz1wqL_-0rjitumz)** *(2025 | 4 Videos (YouTube Playlist) | Guitar & Ensemble)* — Live ensemble performances from LACM.

> **Datasets, Feature JSONs & Trained Weights (Cloudflare R2)**  
> Frame-level feature JSONs, token datasets, and PyTorch model checkpoints are hosted on Cloudflare R2 (`soloingshaique-files`) and served via a Cloudflare Worker proxy (`https://soloingshaique-files.shaique2384.workers.dev/<object_name>`) with `Last-Modified` and `ETag` headers stripped and `Content-Disposition: attachment` set on responses. See [`soloingShaique_gpt_model/README.md`](soloingShaique_gpt_model/README.md) and [`soloingShaiquegpt_model(UPDATED)/README.md`](soloingShaiquegpt_model(UPDATED)/README.md) for direct download links.  
> **Privacy Note:** Raw 48 kHz audio stems (`train.wav` and `val.wav`) are **not** hosted on R2 or included in public downloads to protect underlying recordings and royalty rights.

## Repository Structure

### `soloingShaique_gpt_model/` & `soloingShaiquegpt_model(UPDATED)/`
Two-stage 48 kHz mono solo guitar feature extraction, GPT-style sequence generation, and real-time DAW solo trading pipeline (see [`soloingShaique_gpt_model/README.md`](soloingShaique_gpt_model/README.md) and [`soloingShaiquegpt_model(UPDATED)/README.md`](soloingShaiquegpt_model(UPDATED)/README.md)):
- **`solo_stem_to_midi_quantized&unquantized_120BPM.py`** & **`.ipynb`** — Wiener–Khinchin autocorrelation pitch estimation (`freq_hz`, `midi_float`, `midi_note`) and RFFT band amplitude (`pitch_db`, `amp_128`) at a 10 ms hop, supporting both unquantized and 120 BPM grid-quantized output.
- **`train_melody_generator_from_quantized_midi.py`**, **`.ipynb`**, **`trained_melody_generator_from_quantized_midi.py`**, & **`export_melody_generator_tokens.py`** — Stage 1 quantized melody GPT training, inference, and token export.
- **`train_unquantized_from_quantized.py`**, **`.ipynb`**, **`trained_unquantized_from_quantized.py`**, & **`export_unquantize_from_quantize_tokens.py`** — Stage 2 expressive timing and dynamics unquantization pipeline.
- **`json_to_midi.py`**, **`val_midi_to_json.py`**, **`val_json_to_midi.py`**, **`live_solo_watcher.py`**, & **`reaper_trading_trigger.py`** — Real-time inference watcher, JSON/MIDI conversion utilities, validation artifacts (`train.midi`, `val.midi`, `val.json`, `val_raw.json`), and REAPER DAW integration for automated call-and-response solo trading.
- **`hello.py`** — Environment sanity check script.

### `python_projects/`
See [`python_projects/README.md`](python_projects/README.md) for full details:
- **`0.code'Folio.ipynb`** — Notebook documentation and walkthrough of the algorithmic composition studies.
- **`1.soloingCorea.py`** — Jazz-fusion-inspired algorithmic study in `music21` featuring constrained melodic random walks with non-repeating rests, `C2`–`C4` harmonic voicings, and four-bar minor-third (`m3`) modulations.
  - Rendered score & audio: [`1.soloing_corea-time_from_epoch.pdf`](python_projects/1.soloing_corea-time_from_epoch.pdf) | [`1.soloing_corea-time_from_epoch.wav`](python_projects/1.soloing_corea-time_from_epoch.wav)
- **`2.aestheticsOfThrift.py`** — L-system composition study in `music21` drawing on Catherine Dee's *"aesthetic of thrift"* in landscape design. Uses context-free and context-sensitive rewrite rules to pair a `C4`–`C7` melody (with 16th-note chromatic embellishments) against strictly diatonic `C`-major four-note closed chord cells in `C2`–`C4` across eight `4/4` measures.
  - Rendered score & audio: [`2.aesthetics_of_thrift-time_from_epoch.pdf`](python_projects/2.aesthetics_of_thrift-time_from_epoch.pdf) | [`2.aesthetics_of_thrift-time_from_epoch.wav`](python_projects/2.aesthetics_of_thrift-time_from_epoch.wav)

### `pure_data_projects/`
See [`pure_data_projects/README.md`](pure_data_projects/README.md) for full details:
- **`pantheon57.pd`**, [`pantheon57.pdf`](pure_data_projects/pantheon57.pdf), [`pantheon57.wav`](pure_data_projects/pantheon57.wav), & [`pantheon57.mp4`](pure_data_projects/pantheon57.mp4) — Pure Data / PlugData generative polymeter (`% 5` / `% 14`) and dual-cycle synthesis patch, documentation, and audio/video realizations.
- **`drumSoloKaspi.pd`**, [`drumSoloKaspi.pdf`](pure_data_projects/drumSoloKaspi.pdf), & [`drumSoloKaspi.mp4`](pure_data_projects/drumSoloKaspi.mp4) — Pure Data / PlugData 16-step modular hybrid sequencer and synthesis/effects patch, paired with 25 drum stem assets (`kick`, `snare`, `toms`, `CL`/`O` hi-hats).
- **`paperCaeneus.pd`** & [`paperCaeneus.pdf`](pure_data_projects/paperCaeneus.pdf) — Pure Data (`Gem`) audiovisual patch and documentation linking stereo audio playback (`pantheon57.wav`), `metro 120` array/delay sampling, and real-time 3D transformations (`colorRGB`, `scaleXYZ`, `rotateXYZ`, `cube`).
- **`melody.pd`** & [`soloingCorea.mp4`](pure_data_projects/soloingCorea.mp4) — Pure Data melodic/synthesis patch and companion video realization.

### `LACM Projects/`
See [`LACM Projects/README.md`](LACM%20Projects/README.md) for full details:
- **`First Year Recital Charts/`** — Performance charts and rearrangements (*"Litha"*, *"Sitting on Top of the World"*, *"Take Five"*).
- **`Thesis_Recital_Charts/`** — Seven jazz-fusion charts prepared for my M.Mus. thesis recital (*"500 Miles High"*, *"Birds of Fire"*, *"Proto Cosmos"*, *"Flamenco Sketches"*, *"Nardis"*, *"Everybody's Party"*, *"Bright Size Life"*).
- **`heNamazi_Mitch_Forman_on_piano/`** — Rearrangement lead sheet (`He_Namaji_Lead_Sheet.pdf`), WAV mix (`He_Namaji_rearrange.wav`), and performance video (`heNamzi.mp4`) of Kazi Nazrul Islam's *"He Namaji"*, featuring **Mitchell Forman** on piano.
- **`voyager2_maidenVoyage_implementation_project/`** — Original 56-measure quartet composition (*Voyager 2 — Event Horizon*, `voyager2.pdf`, `.mp3`, `.mp4`) inspired by Herbie Hancock's *"Maiden Voyage"*.
- **`String Quartet in F Lydian/`** — Original 16-measure contrapuntal string quartet score (`String Quartet in F Lydian.pdf`, `.musicxml`, `.mp3`).

## Tools & Environment
- **Python & ML / Audio:** `music21`, `NumPy`, `SciPy`, `SoundFile`, `PyTorch`, Jupyter Notebook, MuseScore, REAPER ReaScript
- **Audio / DSP & Visuals:** Pure Data / PlugData, `Gem`

## License
Released under the [GNU General Public License v3.0](LICENSE).
