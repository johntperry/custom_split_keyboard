---
name: keyboard-layout-workflow
description: >-
  Workflow for maintaining the split keyboard physical layout and keymap metadata,
  rendering mirrored/1:1 power-zone overlay PDFs and DXFs, and bridging Ergogen
  coordinates into KiCad MCP. Use when editing keyboard_layout.yaml or
  keymap_metadata.yaml, regenerating layout diagrams, mirroring split geometry,
  or placing/wiring switches and sensors in KiCad MCP.
---

# Keyboard Layout, Overlay & KiCad MCP Workflow

## Source-of-Truth Files

- **Physical geometry**: `ECAD/Ergogen/keyboard_layout.yaml` (compiled via Ergogen to `ECAD/Ergogen/left_keyboard.dxf` and `ECAD/Ergogen/left_keyboard.kicad_pcb`).
- **Logical keymap & power zones**: `ECAD/Ergogen/keymap_metadata.yaml`, keyed 1-to-1 by exact Ergogen point IDs (`<zone>_<col>_<row>` or `key.name`) under top-level `left:` and `right:` sections.
- **Overlay & mirroring script**: `Code/render_layout_overlay.py` → outputs to `Code/figs/keyboard_layout_overlay.pdf`.

## Keymap Metadata & Visual Overlay Conventions

When updating `ECAD/Ergogen/keymap_metadata.yaml` or `Code/render_layout_overlay.py`:

1. **Key IDs**: Always key entries by the exact Ergogen point ID (matching pad-2 net names in `left_keyboard.kicad_pcb`), never by `S1..S30` reference numbers (which can renumber when Ergogen regenerates).
2. **Per-key fields**:
   - `base`, optional `shift`, optional `fn`
   - `zone`: one of the keys defined under `power_zones` (`priority`, `bank_1`, `bank_2`)
   - `homing: true` on home-row index keys (`F` on left, `J` on right)
3. **Overlay visual layout**:
   - **Bottom-Left**: `base` (bold)
   - **Top-Left**: `shift`
   - **Top-Right**: `fn`
   - **Power zones**: translucent colour shading inside each 18×18 mm rotated key box, with a non-overlapping legend above the layout.
   - **Homing bumps**: small rounded horizontal bar centered near the bottom edge on keys with `homing: true`.
   - **Right half**: horizontally mirrored across `x_axis = max_x_left + mirror_gap_mm / 2`, flipping rotation (`rot' = -rot`) while keeping text orientation readable.

## Rendering & Verification Steps

Run from the repository root (set `MPLCONFIGDIR=/tmp/mpl` inside the sandbox so Matplotlib has a writable cache):

```bash
# Default full mirrored split overlay (vector PDF)
MPLCONFIGDIR=/tmp/mpl uv run python Code/render_layout_overlay.py

# True 1:1 physical mm scale PDF for paper ergonomics printing
MPLCONFIGDIR=/tmp/mpl uv run python Code/render_layout_overlay.py --true-scale --out Code/figs/keyboard_layout_1to1.pdf

# Export mirrored combined DXF for Onshape
MPLCONFIGDIR=/tmp/mpl uv run python Code/render_layout_overlay.py --export-dxf ECAD/Ergogen/full_keyboard.dxf
```

Verification:
1. Confirm zero `[warn]` lines (1-to-1 match between PCB point IDs and `keymap_metadata.yaml`).
2. Visually inspect the generated PDF via `read_file` to verify corner legends, homing bars, colour shading, and zero overlap.

## Bridging to KiCad MCP

KiCad MCP operates on `.kicad_sch` / `.kicad_pcb` files and Reference Designators (not `.yaml` or `.dxf` directly):

1. Read resolved `(x, y, rot)` and `point_id` from Ergogen's `left_keyboard.kicad_pcb` (mirroring for the right half) instead of re-computing Ergogen stagger/splay math from `keyboard_layout.yaml`.
2. Read power-zone assignments (`priority`, `bank_1`, `bank_2`) from `keymap_metadata.yaml` to group load switches, power rails, and analog mux channels in the schematic.
3. Build the schematic first, run `sync_schematic_to_board`, then place components via `batch_move_components`.
4. Preserve 1-to-1 point-ID traceability on per-key sensor nets (e.g., `SENS_<point_id>`) and paired references (`SW<n>` + `U<n>`) where switch footprints have no electrical switch pins.
