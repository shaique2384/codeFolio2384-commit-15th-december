# `soloingShaique_gpt_model_UPDATED`

An end-to-end audio-to-MIDI feature extraction and GPT-style sequence modeling pipeline for expressive solo guitar improvisation.

> **Datasets, Feature JSONs & Trained Weights (Google Drive)**  
> Because large JSON feature files, token datasets, and PyTorch model checkpoints exceed GitHub's **100 MB per-file limit**, those processed artifacts, inference outputs, and training logs are excluded from this repository and shared via Google Drive (`soloingShaique_gpt_model_UPDATED` folder). *(Google Drive share link to be inserted here.)*  
> **Privacy Note:** Raw 48 kHz audio stems (`train.wav` and `val.wav`) are **not** included in public downloads to protect underlying recordings and royalty rights.

---

## Project Overview

This sub-repository contains the Python scripts and MIDI reference files used to extract symbolic and expressive performance features from solo guitar audio and train autoregressive transformer models in two stages:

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
| `README.md` | Sub-repository documentation, pipeline overview, and Google Drive artifact notes |
| `export_melody_generator_tokens.py` | Tokenizes and exports generated Stage 1 quantized sequences |
| `json_to_midi.py` | Converts JSON note/frame predictions into standard `.mid` files |
| `live_solo_watcher.py` | Live inference watcher for real-time solo response generation |
| `reaper_trading_trigger.py` | REAPER DAW integration trigger for automated call-and-response trading |
| `solo_stem_to_midi_quantized&unquantized_120BPM.py` | 48 kHz mono WAV → quantized & unquantized MIDI/amplitude JSON feature extractor (`NumPy`, `SciPy`, `SoundFile`) |
| `train.midi` | Training set MIDI reference file |
| `train_melody_generator_from_quantized_midi.py` | Training script for Stage 1 (120 BPM grid-quantized melody GPT) |
| `trained_melody_generator_from_quantized_midi.py` | Inference & generation script using the trained Stage 1 checkpoint |
| `val.midi` | Validation set MIDI reference file |
| `val_json_to_midi.py` | Converts processed validation JSON data back into MIDI format |
| `val_midi_to_json.py` | Converts validation MIDI data into JSON format for evaluation/processing |

---

**Download the checkpoints and datasets** from the shared Google Drive folder into your local working directory 
