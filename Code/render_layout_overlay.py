"""Overlay keymap metadata and power zones onto an Ergogen DXF / KiCad PCB layout.

Reads switch coordinates and Ergogen point IDs from ``left_keyboard.kicad_pcb``,
draws exact key outlines from ``left_keyboard.dxf``, mirrors the layout
horizontally when rendering both halves (or the right half), and overlays
per-key Base / Shift / Fn labels plus power-zone colour shading.
"""

from __future__ import annotations

import argparse
import math
import re
from dataclasses import dataclass
from pathlib import Path

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
import yaml

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
ERGOGEN_DIR = REPO_ROOT / "ECAD" / "Ergogen"
FIGS_DIR = SCRIPT_DIR / "figs"


@dataclass(frozen=True)
class SwitchPlacement:
    point_id: str
    ref: str
    x: float  # mm (DXF coordinate frame, Y-up)
    y: float  # mm (DXF coordinate frame, Y-up)
    rot_deg: float  # CCW degrees in DXF coordinate frame


def parse_dxf_lines(dxf_path: Path) -> list[tuple[float, float, float, float]]:
    """Return ``(x0, y0, x1, y1)`` tuples for all LINE entities in a DXF file."""
    lines = dxf_path.read_text(encoding="utf-8").splitlines()
    segments: list[tuple[float, float, float, float]] = []
    in_entities = False
    i = 0
    while i < len(lines) - 1:
        code = lines[i].strip()
        val = lines[i + 1].strip()
        if code == "2" and val == "ENTITIES":
            in_entities = True
        elif in_entities and code == "0" and val == "ENDSEC":
            break
        elif in_entities and code == "0" and val == "LINE":
            fields: dict[str, str] = {}
            i += 2
            while i < len(lines) - 1 and lines[i].strip() != "0":
                fields[lines[i].strip()] = lines[i + 1].strip()
                i += 2
            segments.append(
                (
                    float(fields["10"]),
                    float(fields["20"]),
                    float(fields["11"]),
                    float(fields["21"]),
                )
            )
            continue
        i += 2
    return segments


def parse_pcb_switches(pcb_path: Path) -> list[SwitchPlacement]:
    """Extract switch centers, rotations, and Ergogen point IDs from a KiCad PCB."""
    text = pcb_path.read_text(encoding="utf-8")
    fp_blocks = re.findall(r'\(footprint "[^"]*switch[^"]*"(.*?)\n  \)', text, re.S)
    switches: list[SwitchPlacement] = []
    for block in fp_blocks:
        m_at = re.search(r"\(at ([\-\d\.]+) ([\-\d\.]+)(?: ([\-\d\.]+))?\)", block)
        m_ref = re.search(r'\(property "Reference" "([^"]+)"', block)
        nets = set(re.findall(r'\(net \d+ "([^"]+)"\)', block))
        nets.discard("GND")
        if not (m_at and m_ref and nets):
            continue
        x = float(m_at.group(1))
        # KiCad PCB is Y-down; DXF / Ergogen is Y-up.
        y = -float(m_at.group(2))
        rot = float(m_at.group(3) or 0.0)
        switches.append(
            SwitchPlacement(
                point_id=sorted(nets)[0],
                ref=m_ref.group(1),
                x=x,
                y=y,
                rot_deg=rot,
            )
        )
    return switches


def mirror_segments(
    segments: list[tuple[float, float, float, float]],
    x_axis: float,
) -> list[tuple[float, float, float, float]]:
    """Mirror 2D line segments horizontally across ``x = x_axis``."""
    return [
        (2.0 * x_axis - x0, y0, 2.0 * x_axis - x1, y1)
        for (x0, y0, x1, y1) in segments
    ]


def mirror_switches(
    switches: list[SwitchPlacement],
    x_axis: float,
) -> list[SwitchPlacement]:
    """Mirror switch placements horizontally across ``x = x_axis``."""
    return [
        SwitchPlacement(
            point_id=sw.point_id,
            ref=sw.ref,
            x=2.0 * x_axis - sw.x,
            y=sw.y,
            rot_deg=-sw.rot_deg,
        )
        for sw in switches
    ]


def export_dxf_lines(
    segments: list[tuple[float, float, float, float]],
    out_path: Path,
) -> None:
    """Write a minimal valid ASCII DXF (mm units) containing the given LINE segments."""
    parts = [
        "0", "SECTION", "2", "HEADER",
        "9", "$INSUNITS", "70", "4",
        "0", "ENDSEC",
        "0", "SECTION", "2", "ENTITIES",
    ]
    for x0, y0, x1, y1 in segments:
        parts.extend(
            [
                "0", "LINE", "8", "0",
                "10", f"{x0:.6f}", "20", f"{y0:.6f}",
                "11", f"{x1:.6f}", "21", f"{y1:.6f}",
            ]
        )
    parts.extend(["0", "ENDSEC", "0", "EOF"])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(parts) + "\n", encoding="utf-8")


def local_to_world(
    cx: float, cy: float, rot_deg: float, u: float, v: float
) -> tuple[float, float]:
    """Transform local key coordinates ``(u, v)`` (mm) into world DXF coordinates."""
    rad = math.radians(rot_deg)
    cos_r, sin_r = math.cos(rad), math.sin(rad)
    return (cx + u * cos_r - v * sin_r, cy + u * sin_r + v * cos_r)


def validate_metadata(
    switches: list[SwitchPlacement],
    metadata: dict,
    halves: list[str],
) -> None:
    """Warn if Ergogen point IDs and auxiliary YAML entries do not match 1-to-1."""
    pcb_ids = {sw.point_id for sw in switches}
    for half in halves:
        yaml_ids = set(metadata.get(half, {}).keys())
        missing = sorted(pcb_ids - yaml_ids)
        extra = sorted(yaml_ids - pcb_ids)
        if missing:
            print(f"[warn] {half}: missing from YAML -> {missing}")
        if extra:
            print(f"[warn] {half}: in YAML but not in PCB -> {extra}")


def draw_half(
    ax: plt.Axes,
    segments: list[tuple[float, float, float, float]],
    switches: list[SwitchPlacement],
    key_defs: dict,
    power_zones: dict,
    keycap_mm: float,
) -> None:
    """Draw shaded key boxes, DXF outlines, and rotated legends for one half."""
    half_w = keycap_mm / 2.0
    pad_x = 1.4
    pad_y = 1.4

    # 1. Shaded polygons for power zones (drawn underneath DXF outlines)
    corners_local = np.array(
        [
            [-half_w, -half_w],
            [half_w, -half_w],
            [half_w, half_w],
            [-half_w, half_w],
        ]
    )
    for sw in switches:
        kdef = key_defs.get(sw.point_id, {})
        zone_id = kdef.get("zone")
        zone_color = power_zones.get(zone_id, {}).get("color", "#D9D9D9")

        rad = math.radians(sw.rot_deg)
        rot_m = np.array(
            [[math.cos(rad), -math.sin(rad)], [math.sin(rad), math.cos(rad)]]
        )
        poly_pts = corners_local @ rot_m.T + np.array([sw.x, sw.y])
        ax.add_patch(
            mpatches.Polygon(
                poly_pts,
                closed=True,
                facecolor=zone_color,
                edgecolor="none",
                alpha=0.26,
                zorder=1,
            )
        )

    # 2. Exact DXF line geometry
    for x0, y0, x1, y1 in segments:
        ax.plot([x0, x1], [y0, y1], color="#222222", linewidth=0.9, zorder=2)

    # 3. Key legends: Base (bottom-left), Shift (top-left), Fn (top-right)
    for sw in switches:
        kdef = key_defs.get(sw.point_id, {})
        base = str(kdef.get("base", ""))
        shift = str(kdef.get("shift", ""))
        fn = str(kdef.get("fn", ""))
        homing = bool(kdef.get("homing", False))

        if base:
            bx, by = local_to_world(
                sw.x, sw.y, sw.rot_deg, -half_w + pad_x, -half_w + pad_y
            )
            base_fs = 7.5 if len(base) <= 2 else (6.0 if len(base) <= 4 else 5.2)
            ax.text(
                bx,
                by,
                base,
                ha="left",
                va="bottom",
                fontsize=base_fs,
                fontweight="bold",
                color="#111111",
                rotation=sw.rot_deg,
                rotation_mode="anchor",
                zorder=4,
            )

        if shift:
            sx, sy = local_to_world(
                sw.x, sw.y, sw.rot_deg, -half_w + pad_x, half_w - pad_y
            )
            shift_fs = 6.8 if len(shift) == 1 else (5.6 if len(shift) <= 3 else 4.8)
            ax.text(
                sx,
                sy,
                shift,
                ha="left",
                va="top",
                fontsize=shift_fs,
                color="#333333",
                rotation=sw.rot_deg,
                rotation_mode="anchor",
                zorder=4,
            )

        if fn:
            fx, fy = local_to_world(
                sw.x, sw.y, sw.rot_deg, half_w - pad_x, half_w - pad_y
            )
            fn_fs = 6.8 if len(fn) == 1 else (5.6 if len(fn) <= 3 else 4.8)
            ax.text(
                fx,
                fy,
                fn,
                ha="right",
                va="top",
                fontsize=fn_fs,
                fontweight="normal",
                color="#1B4F72",
                rotation=sw.rot_deg,
                rotation_mode="anchor",
                zorder=4,
            )

        if homing:
            hx0, hy0 = local_to_world(sw.x, sw.y, sw.rot_deg, -2.0, -half_w + 1.2)
            hx1, hy1 = local_to_world(sw.x, sw.y, sw.rot_deg, 2.0, -half_w + 1.2)
            ax.plot(
                [hx0, hx1],
                [hy0, hy1],
                color="#444444",
                linewidth=1.8,
                solid_capstyle="round",
                zorder=4,
            )


def render_overlay(
    metadata_path: Path,
    out_path: Path,
    mode: str = "both",
    gap_mm: float | None = None,
    true_scale: bool = False,
    export_dxf: Path | None = None,
) -> Path:
    """Render the layout overlay PDF and optionally export the mirrored DXF."""
    metadata = yaml.safe_load(metadata_path.read_text(encoding="utf-8"))
    meta = metadata.get("meta", {})
    base_dir = metadata_path.parent

    dxf_path = base_dir / meta.get("dxf_source", "left_keyboard.dxf")
    pcb_path = base_dir / meta.get("pcb_source", "left_keyboard.kicad_pcb")
    keycap_mm = float(meta.get("keycap_size_mm", 18.0))
    mirror_gap = float(
        gap_mm if gap_mm is not None else meta.get("mirror_gap_mm", 35.0)
    )
    power_zones = metadata.get("power_zones", {})

    left_segments = parse_dxf_lines(dxf_path)
    left_switches = parse_pcb_switches(pcb_path)

    max_x_left = max(max(x0, x1) for x0, _, x1, _ in left_segments)
    x_axis = max_x_left + mirror_gap / 2.0

    right_segments = mirror_segments(left_segments, x_axis)
    right_switches = mirror_switches(left_switches, x_axis)

    halves = ["left", "right"] if mode == "both" else [mode]
    validate_metadata(left_switches, metadata, halves)

    all_segments: list[tuple[float, float, float, float]] = []
    if "left" in halves:
        all_segments.extend(left_segments)
    if "right" in halves:
        all_segments.extend(right_segments)

    if export_dxf is not None:
        export_dxf_lines(all_segments, export_dxf)

    xs = [x for seg in all_segments for x in (seg[0], seg[2])]
    ys = [y for seg in all_segments for y in (seg[1], seg[3])]
    margin = 8.0
    x_min, x_max = min(xs) - margin, max(xs) + margin
    y_min, y_max = min(ys) - margin, max(ys) + margin

    width_mm = x_max - x_min
    height_mm = y_max - y_min
    legend_band_mm = 22.0

    if true_scale:
        fig_w_in = width_mm / 25.4
        fig_h_in = (height_mm + legend_band_mm) / 25.4
    else:
        scale = 0.036  # inches per mm (~12 in wide for full split)
        fig_w_in = width_mm * scale
        fig_h_in = (height_mm + legend_band_mm) * scale

    fig, ax = plt.subplots(figsize=(fig_w_in, fig_h_in))
    ax.set_aspect("equal", adjustable="box")
    ax.axis("off")

    if "left" in halves:
        draw_half(
            ax,
            left_segments,
            left_switches,
            metadata.get("left", {}),
            power_zones,
            keycap_mm,
        )
    if "right" in halves:
        draw_half(
            ax,
            right_segments,
            right_switches,
            metadata.get("right", {}),
            power_zones,
            keycap_mm,
        )

    ax.set_xlim(x_min, x_max)
    ax.set_ylim(y_min, y_max + legend_band_mm)

    # Compact legend in the reserved top band (guaranteed not to overlap keys)
    handles = [
        mpatches.Patch(
            facecolor=zcfg["color"],
            edgecolor="#222222",
            alpha=0.45,
            linewidth=0.7,
            label=zcfg["label"],
        )
        for zcfg in power_zones.values()
    ]
    handles.append(
        mpatches.Patch(
            facecolor="none",
            edgecolor="none",
            label="Key legend:  TL = Shift  |  TR = Fn  |  BL = Base",
        )
    )
    ax.legend(
        handles=handles,
        loc="upper center",
        bbox_to_anchor=(0.5, 1.0),
        ncol=2,
        frameon=False,
        fontsize=7.5,
        handlelength=1.4,
        columnspacing=1.5,
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    if true_scale:
        fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
        fig.savefig(out_path, dpi=300)
    else:
        fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Overlay keymap labels and power zones onto Ergogen DXF layout."
    )
    parser.add_argument(
        "--metadata",
        type=Path,
        default=ERGOGEN_DIR / "keymap_metadata.yaml",
        help="Path to auxiliary keymap metadata YAML.",
    )
    parser.add_argument(
        "--half",
        choices=["left", "right", "both"],
        default="both",
        help="Which keyboard half to render (default: both).",
    )
    parser.add_argument(
        "--gap",
        type=float,
        default=None,
        help="Horizontal gap (mm) between mirrored halves (overrides YAML).",
    )
    parser.add_argument(
        "--true-scale",
        action="store_true",
        help="Export exact 1:1 physical mm scale PDF for printing.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=FIGS_DIR / "keyboard_layout_overlay.pdf",
        help="Output PDF path.",
    )
    parser.add_argument(
        "--export-dxf",
        type=Path,
        default=None,
        help="Optional path to export the rendered/mirrored DXF geometry.",
    )
    args = parser.parse_args()

    saved = render_overlay(
        metadata_path=args.metadata,
        out_path=args.out,
        mode=args.half,
        gap_mm=args.gap,
        true_scale=args.true_scale,
        export_dxf=args.export_dxf,
    )
    print(f"Saved overlay to {saved}")


if __name__ == "__main__":
    main()
