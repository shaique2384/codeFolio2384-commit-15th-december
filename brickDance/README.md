# `brickDance` — Sonic-to-Spatial Parametric Architecture Pipeline

**Author:** Md. Shaique Ali (`shaique2384`)  
**Context:** Computational Design & Audiovisual Systems Portfolio.

> **BRICK-DANCE under a PAPER-SUN!**  
> *“Imagine instead of a black hole our sun ending up as paper Caeneus? What will happen then? All the bricks around us will start dancing. Prove me wrong!”*

## Conceptual & Artistic Framing

`brickDance` investigates how temporal musical structure can directly govern tectonic, architectural form. Bridging my background in architectural design (B.Arch., BUET) and jazz-fusion music performance/composition (M.Mus., LACM), the system pairs a *Pantheon* (2022)-inspired soundtrack with a speculative "paper-sun / paper Caeneus" visual world—integrating `paperCaeneus.pd` Gem paper-sky visuals alongside a rippling parametric brick wall and scattered botanical ground plane. Rather than treating visualization as post-hoc accompaniment, `brickDance` establishes a cross-domain translation pipeline where dual-channel left/right stereo data, spectral curves, and rhythmic cadences articulate spatial geometry over time.

![Grasshopper Architecture](brickDance_gh_architecture.png)

## System Architecture

```
PlugData / Pure Data (Stereo DSP + paperCaeneus.pd Gem Sky Visuals)
   │  [tabwrite~] & [netsend] on ports 9001 (L) and 9003 (R) — 2 × 128 floats (42 ms bang cadence)
   ▼
Python Listener & Serialization Bridge
   │  02_pd_to_json_bridge.py  (Writes left/right 128-float JSON state buffers)
   ▼
Rhino 9 / Grasshopper Parametric Engine (`#! python 3` nodes)
   ├─ 03a_gh_pd_to_py_receiver.py   (Stream ingestion & state control)
   ├─ 03b_gh_json_to_geometry.py    (Dual 'L' and 'R' channel vector motion & contour/frame mapping)
   ├─ 03c_gh_wine_obj_exporter.py   (Rhino Python exporter writing per-frame .obj meshes under Wine/Linux)
   └─ 04_brickDance_parametric_wall.gh
   ▼
Blender Cycles + OptiX + Practical-RIFE Pipeline
   ├─ 05_blender_frame_updater.py   (bpy handler hot-swapping mesh datablocks per frame)
   └─ Practical-RIFE (PyTorch/CUDA) (Frame interpolation between rendered frames)
```

## Portfolio Artifacts

| Module | File / Artifact | Technical & Artistic Role |
| :--- | :--- | :--- |
| **01. Acoustic & Gem Signal Source** | `01_pd_stereo_array_sender.pd` (`paperCaeneus.pd` sky visuals) | Generates the *Pantheon*-inspired soundtrack and left/right stereo-array data via `[tabwrite~]` and `[netsend]` over sockets `9001` and `9003` (128 floats per channel at a 42 ms bang interval), paired with `paperCaeneus.pd` Gem paper-sky visuals. |
| **02. Cross-Domain Bridge** | `02_pd_to_json_bridge.py` | Listens to PlugData socket streams (`9001` and `9003`) and writes two JSON files containing 128 floating-point values per channel for per-frame 24 fps evaluation. |
| **03a. CAD Stream Receiver** | `03a_gh_pd_to_py_receiver.py` | Grasshopper `#! python 3` script handling incoming stream/frame state alongside toggle controls. |
| **03b. Dual-Channel Parametric Mapping** | `03b_gh_json_to_geometry.py` (`'L'` & `'R'` channels) | Runs parallel `#! python 3` channel evaluators for `'L'` and `'R'` channels, driving unit-vector motion transforms, curve contour/frame subdivisions, pattern dispatches, and `Brep -> Mesh` / joined mesh assembly across the masonry wall. |
| **03c. Cross-Platform Exporter** | `03c_gh_wine_obj_exporter.py` | `#! python 3` script using Rhino Python modules to export sequential `.obj` meshes (~10 MB each) via Linux/Wine paths. |
| **04. Tectonic Definition** | `04_brickDance_parametric_wall.gh` | Encapsulates the parametric brick wall geometry, contour/frame logic, and mesh assembly in Grasshopper. |
| **05. Render & Interpolation Layer** | `05_blender_frame_updater.py` (`brickDance.blender.py`) + `Practical-RIFE` | Uses Blender’s `bpy` module (`frame_change_pre`, `render_init`, `render_pre`) to swap frame meshes onto `wall_frame_0001` in Cycles with NVIDIA OptiX denoising, followed by **Practical-RIFE** (PyTorch/CUDA) frame interpolation. |
| **Video Realization & Architecture Diagram** | [`brickDance-under_a_paper_Sun.mp4`](brickDance-under_a_paper_Sun.mp4), [`brickDance_gh_architecture.png`](brickDance_gh_architecture.png) | Rendered audiovisual work (*BRICK-DANCE under a PAPER-SUN*) and Grasshopper canvas schematic in the `brickDance` directory. |

## Engineering Highlights & Production Benchmarks

- **Dual-Channel `'L'`/`'R'` Socket & Geometry Topology:** Streams left and right channel vectors (`128` floats each, `2 × 128` total per frame) from PlugData (`[tabwrite~]` + `[netsend]` on ports `9001` and `9003`) into JSON buffers and two dedicated `'L'` and `'R'` Grasshopper `#! python 3` nodes that shape directional motion vectors, curve frames, and joined masonry meshes for a 24 fps target.
- **High-Density `.obj` Interchange Under Wine:** Rhino 9 Python geometry export generated ~10 MB `.obj` meshes per frame (scaled up to ~7,000 exported frames in full runs) across Linux/Wine paths into Blender.
- **Cycles + OptiX Rendering & Practical-RIFE Interpolation:** Ray tracing on an **RTX 3060 Ti** with the **NVIDIA OptiX** denoiser rendered frames in ~11 seconds each (e.g., ~4 hours for 1,600 of 3,000 720p PNGs for a 2:11 piece). Running **Practical-RIFE** on PyTorch and CUDA interpolated intermediate frames cleanly between rendered frames—highlighting a major optimization for future iterations: exporting ~1,500 geometry frames from Grasshopper and triggering `[tabwrite~]` in PlugData at **84 ms** intervals instead of 42 ms cuts geometry/compute overhead roughly in half.
- **Memory-Safe `bpy` Frame Updates & Shader Preservation:** `05_blender_frame_updater.py` swaps mesh datablocks on `wall_frame_0001` while preserving `BrickWall_Mat`, sky/paper visuals, and ground scatter elements, and purges unused mesh datablocks across long sequences.

## Reproducibility & Execution

1. **Audio & Socket Stream:** Run the PlugData patch (`01_pd_stereo_array_sender.pd` / `paperCaeneus.pd` setup) with `[tabwrite~]` and `[netsend]` on ports `9001` and `9003`, paired with `02_pd_to_json_bridge.py` to write the left/right 128-float JSON buffers.
2. **Grasshopper Geometry Export:** Open `04_brickDance_parametric_wall.gh` in Rhino/Grasshopper (`03a`–`03c` wired for `'L'` and `'R'` channels) to evaluate masonry displacement and export sequential `.obj` frames.
3. **Blender Cycles + OptiX Render:** Load the scene in Blender, run/register `05_blender_frame_updater.py` (`Alt+P` in Scripting) so `bpy` updates `wall_frame_0001` across frames, and render PNGs with Cycles + OptiX.
4. **Practical-RIFE Interpolation & Video Assembly:** Run **Practical-RIFE** (PyTorch + CUDA) on the rendered PNG sequence to synthesize in-between frames, then encode the final MP4 ([`brickDance-under_a_paper_Sun.mp4`](brickDance-under_a_paper_Sun.mp4)) with `ffmpeg`. *(Large `.blend`/`.blend1` scene files and raw frame dumps are excluded via `.gitignore`.)*
