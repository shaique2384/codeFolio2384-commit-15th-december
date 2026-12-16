# `brickDance` — Sonic-to-Spatial Parametric Architecture Pipeline

**Author:** Md. Shaique Ali (`shaique2384`)  
**Context:** Computational Design & Audiovisual Systems Portfolio.

> **BRICK-DANCE under a PAPER-SUN!**  
> Imagine instead of a black hole our sun ending up as paper Caeneus? What will happen then? All the bricks around us will start dancing! Prove me wrong!

## Conceptual & Artistic Framing

`brickDance` investigates how temporal musical structure can directly govern tectonic, architectural form[span_2](start_span)[span_2](end_span)[span_3](start_span)[span_3](end_span). Bridging my background in architectural design (B.Arch., BUET) and jazz-fusion music performance/composition (M.Mus., LACM), the system pairs a *Pantheon* (2022)-inspired soundtrack with a speculative "paper-sun / paper Caeneus" visual world—integrating `paperCaeneus.pd` Gem paper-sky visuals alongside a rippling parametric brick wall and scattered botanical ground plane[span_4](start_span)[span_4](end_span)[span_5](start_span)[span_5](end_span). Rather than treating visualization as post-hoc accompaniment, `brickDance` establishes a cross-domain translation pipeline where dual-channel left/right stereo data, spectral curves, and rhythmic cadences articulate spatial geometry over time[span_6](start_span)[span_6](end_span)[span_7](start_span)[span_7](end_span).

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
| **01. Acoustic & Gem Signal Source** | `01_pd_stereo_array_sender.pd` (`paperCaeneus.pd` sky visuals) | Generates the *Pantheon*-inspired soundtrack and left/right stereo-array data via `[tabwrite~]` and `[netsend]` over sockets `9001` and `9003` (128 floats per channel at a 42 ms bang interval), paired with `paperCaeneus.pd` Gem paper-sky visuals[span_8](start_span)[span_8](end_span)[span_9](start_span)[span_9](end_span). |
| **02. Cross-Domain Bridge** | `02_pd_to_json_bridge.py` | Listens to PlugData socket streams (`9001` and `9003`) and writes two JSON files containing 128 floating-point values per channel for per-frame 24 fps evaluation[span_10](start_span)[span_10](end_span). |
| **03a. CAD Stream Receiver** | `03a_gh_pd_to_py_receiver.py` | Grasshopper `#! python 3` script handling incoming stream/frame state alongside toggle controls[span_11](start_span)[span_11](end_span)[span_12](start_span)[span_12](end_span). |
| **03b. Dual-Channel Parametric Mapping** | `03b_gh_json_to_geometry.py` (`'L'` & `'R'` channels) | Runs parallel `#! python 3` channel evaluators for `'L'` and `'R'` channels, driving unit-vector motion transforms, curve contour/frame subdivisions, pattern dispatches, and `Brep -> Mesh` / joined mesh assembly across the masonry wall[span_13](start_span)[span_13](end_span)[span_14](start_span)[span_14](end_span). |
| **03c. Cross-Platform Exporter** | `03c_gh_wine_obj_exporter.py` | `#! python 3` script using Rhino Python modules to export sequential `.obj` meshes (~10 MB each) via Linux/Wine paths[span_15](start_span)[span_15](end_span)[span_16](start_span)[span_16](end_span). |
| **04. Tectonic Definition** | `04_brickDance_parametric_wall.gh` | Encapsulates the parametric brick wall geometry, contour/frame logic, and mesh assembly in Grasshopper[span_17](start_span)[span_17](end_span)[span_18](start_span)[span_18](end_span)[span_19](start_span)[span_19](end_span). |
| **05. Render & Interpolation Layer** | `05_blender_frame_updater.py` (`brickDance.blender.py`) + `Practical-RIFE` | Uses Blender’s `bpy` module (`frame_change_pre`, `render_init`, `render_pre`) to swap frame meshes onto `wall_frame_0001` in Cycles with NVIDIA OptiX denoising, followed by **Practical-RIFE** (PyTorch/CUDA) frame interpolation[span_20](start_span)[span_20](end_span)[span_21](start_span)[span_21](end_span). |
| **Visual & Companion Files** | `brickDance_gh_architecture.png`, `brickDance-unde_a_paper_sun.m...` | Grasshopper canvas schematic and companion piece/score artifact in the `brickDance` directory[span_22](start_span)[span_22](end_span)[span_23](start_span)[span_23](end_span). |

## Engineering Highlights & Production Benchmarks

- **Dual-Channel `'L'`/`'R'` Socket & Geometry Topology:** Streams left and right channel vectors (`128` floats each, `2 × 128` total per frame) from PlugData (`[tabwrite~]` + `[netsend]` on ports `9001` and `9003`) into JSON buffers and two dedicated `'L'` and `'R'` Grasshopper `#! python 3` nodes that shape directional motion vectors, curve frames, and joined masonry meshes for a 24 fps target[span_24](start_span)[span_24](end_span)[span_25](start_span)[span_25](end_span).
- **High-Density `.obj` Interchange Under Wine:** Rhino 9 Python geometry export generated ~10 MB `.obj` meshes per frame (scaled up to ~7,000 exported frames in full runs) across Linux/Wine paths into Blender[span_26](start_span)[span_26](end_span)[span_27](start_span)[span_27](end_span).
- **Cycles + OptiX Rendering & Practical-RIFE Interpolation:** Ray tracing on an **RTX 3060 Ti** with the **NVIDIA OptiX** denoiser rendered frames in ~11 seconds each (e.g., ~4 hours for 1,600 of 3,000 720p PNGs for a 2:11 piece)[span_28](start_span)[span_28](end_span). Running **Practical-RIFE** on PyTorch and CUDA interpolated intermediate frames cleanly between rendered frames—highlighting a major optimization for future iterations: exporting ~1,500 geometry frames from Grasshopper and triggering `[tabwrite~]` in PlugData at **84 ms** intervals instead of 42 ms cuts geometry/compute overhead roughly in half[span_29](start_span)[span_29](end_span).
- **Memory-Safe `bpy` Frame Updates & Shader Preservation:** `05_blender_frame_updater.py` swaps mesh datablocks on `wall_frame_0001` while preserving `BrickWall_Mat`, sky/paper visuals, and ground scatter elements, and purges unused mesh datablocks across long sequences[span_30](start_span)[span_30](end_span)[span_31](start_span)[span_31](end_span).

## Reproducibility & Execution

1. **Audio & Socket Stream:** Run the PlugData patch (`01_pd_stereo_array_sender.pd` / `paperCaeneus.pd` setup) with `[tabwrite~]` and `[netsend]` on ports `9001` and `9003`, paired with `02_pd_to_json_bridge.py` to write the left/right 128-float JSON buffers[span_32](start_span)[span_32](end_span)[span_33](start_span)[span_33](end_span).
2. **Grasshopper Geometry Export:** Open `04_brickDance_parametric_wall.gh` in Rhino/Grasshopper (`03a`–`03c` wired for `'L'` and `'R'` channels) to evaluate masonry displacement and export sequential `.obj` frames[span_34](start_span)[span_34](end_span)[span_35](start_span)[span_35](end_span).
3. **Blender Cycles + OptiX Render:** Load the scene in Blender, run/register `05_blender_frame_updater.py` (`Alt+P` in Scripting) so `bpy` updates `wall_frame_0001` across frames, and render PNGs with Cycles + OptiX[span_36](start_span)[span_36](end_span).
4. **Practical-RIFE Interpolation & Video Assembly:** Run **Practical-RIFE** (PyTorch + CUDA) on the rendered PNG sequence to synthesize in-between frames, then encode the final MP4 with `ffmpeg`[span_37](start_span)[span_37](end_span). *(Large `.blend`/`.blend1` scene files and raw frame dumps are excluded via `.gitignore`.)*
