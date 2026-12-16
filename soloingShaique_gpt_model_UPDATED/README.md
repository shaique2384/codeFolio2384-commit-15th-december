# `soloingShaiquegpt_model(UPDATED)`

An end-to-end audio-to-MIDI feature extraction and GPT-style sequence modeling pipeline for expressive solo guitar improvisation.

> **Datasets, Feature JSONs & Trained Weights (Cloudflare R2)**  
> Because frame-level feature JSONs and model checkpoints exceed GitHub's file size limits, processed artifacts are served via Cloudflare R2 (`soloingshaique-files`) through a Cloudflare Worker proxy (`https://soloingshaique-files.shaique2384.workers.dev/<object_name>`) with `Last-Modified` and `ETag` headers stripped and `Content-Disposition: attachment` set on responses.  
> **Privacy Note:** Raw 48 kHz audio stems (`train.wav` and `val.wav`) are **not** hosted on R2 or included in public downloads to protect underlying recordings and royalty rights.

---

## Project Overview

This sub-repository contains the Python scripts, notebooks, MIDI files, and validation data used to extract symbolic and expressive performance features from solo guitar audio and train autoregressive transformer models in two stages:

1. **Audio-to-MIDI Feature Extraction (`solo_stem_to_midi_quantized&unquantized_120BPM.py`)**
   - Processes **48 kHz mono** solo stems (isolated via Demucs, centered in the key of **C**, aligned around a **120 BPM** grid, filtered with ~70 Hz high-pass / 15 kHz low-pass, manually cleaned/crossfaded, and limited at a `-3 dB` ceiling).
   - Extracts frame-by-frame fundamental frequency (`freq_hz`, continuous `midi_float`, nearest `midi_note`) via **Wiener–Khinchin autocorrelation** with parabolic peak interpolation, alongside spectral band amplitude (`pitch_db` mapped to `0–127` `amp_128`) at a **10 ms hop** (`40 ms` Hann window).
   - Outputs both **120 BPM grid-quantized** and **unquantized** JSON streams (`train` ~1 hour / `val` ~5 minutes) so metrical structure and expressive micro-timing can be modeled separately.

2. **Stage 1 — Quantized Melody Generator (`train_melody_generator_from_quantized_midi.py`)**
   - Trains a GPT-style autoregressive transformer on the 120 BPM grid-quantized pitch/amplitude sequences to learn phrasing, contour, and tonal structure in C.
   - Includes inference and export scripts (`trained_melody_generator_from_quantized_midi.py`, `export_melody_generator_tokens.py`) to generate and export symbolic token sequences.

---

## Repository Structure

| File | Role |
| :--- | :--- |
| `README.md` | Sub-repository documentation, pipeline overview, and R2 artifact links |
| `solo_stem_to_midi_quantized&unquantized_120BPM.py` | 48 kHz mono WAV $\rightarrow$ quantized & unquantized MIDI/amplitude JSON feature extractor (`NumPy`, `SciPy`, `SoundFile`) |
| `train_melody_generator_from_quantize...` | Training script & notebook for Stage 1 (120 BPM grid-quantized melody GPT) |
| `trained_melody_generator_from_quantized_midi.py` | Inference & generation script using the trained Stage 1 checkpoint |
| `export_melody_generator_tokens.py` | Tokenizes and exports generated Stage 1 quantized sequences |
| `json_to_midi.py` | Converts JSON note/frame predictions into standard `.mid` files |
| `val_midi_to_json.py` | Converts validation MIDI data into JSON format for evaluation/processing |
| `val_json_to_midi.py` | Converts processed validation JSON data back into MIDI format |
| `live_solo_watcher.py` | Live inference watcher for real-time solo response generation |
| `reaper_trading_trigger.py` | REAPER DAW integration trigger for automated call-and-response trading |
| `train.midi` | Training set MIDI reference file |
| `val.midi` | Validation set MIDI reference file |
| `val.json` | Cleaned validation set feature JSON |
| `val_raw.json` | Raw/unfiltered validation set feature JSON |
| `hello.py` | Environment / quick sanity check script |

---

## Quickstart

1. **Download the checkpoints and datasets** via `curl` (or the direct links below) into your local working directory:
   ```bash
   curl -fsSL "[https://soloingshaique-files.shaique2384.workers.dev/solo_bot_c_8m_2buf.pt](https://soloingshaique-files.shaique2384.workers.dev/solo_bot_c_8m_2buf.pt)" -o solo_bot_c_8m_2buf.pt
   curl -fsSL "[https://soloingshaique-files.shaique2384.workers.dev/unquantizer_c_8m_2buf.pt](https://soloingshaique-files.shaique2384.workers.dev/unquantizer_c_8m_2buf.pt)" -o unquantizer_c_8m_2buf.pt
   curl -fsSL "[https://soloingshaique-files.shaique2384.workers.dev/val.json](https://soloingshaique-files.shaique2384.workers.dev/val.json)" -o val.json

 * Install dependencies:
   pip install numpy scipy soundfile torch

Model Checkpoints, Datasets & Artifacts
Core Checkpoints
 * Solo Bot Checkpoint (solo_bot_c_8m_2buf.pt): Download
 * Unquantizer Checkpoint (unquantizer_c_8m_2buf.pt): Download
Datasets & Token Files
 * JSON Splits:
   * train.json: Download
   * unquantized_train.json: Download
   * val.json: Download
   * val_nonsilent.json: Download
   * unquantized_val.json: Download
 * Token Files:
   * train_tokens.txt: Download
   * quantized_train_x_token.txt: Download
   * unquantized_train_token.txt: Download
   * val_tokens.txt: Download
   * quantized_val_x_token.txt: Download
   * unquantized_val_token.txt: Download
Inference, MIDI Outputs & Logs
 * JSON & Trigger Outputs:
   * live_melody_out.json: Download
   * live_melody_quantized.json: Download
   * live_unquantized_out.json: Download
   * unquantized_val_out.json: Download
   * live_trade_trigger.json: Download
 * MIDI Outputs:
   * live_response_out.mid: Download
   * unquantized_val_out.mid: Download
 * Training Logs:
   * tmux_train_log.txt: Download
   * tmux_unquantizer_25k_log.txt: Download

