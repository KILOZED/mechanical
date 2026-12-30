#!/usr/bin/env python3
# SPDX-License-Identifier: CERN-OHL-S-2.0
# Copyright 2026 Code Surfer LLC and KILOZED contributors.
"""Render the images that show how to remove the top hatch from the case.

The case has a tube that runs from a small hole in its bottom straight up to
the front right corner of the hatch ledge. A 2 mm hex key pushed up through
the tube lifts the hatch out. Two images are written, both from the published
case STL file, kz-00003.stl:

- kz-00003-hatch-release-below.png: the case from below, with the hole
  circled in red.
- kz-00003-hatch-release-key.png: the case shown see-through, with a 2 mm
  hex key in red, pushed up through the tube to the hatch ledge.

Render them again whenever the case model changes. Setup is the same as for
render-thumbnails.py.

Usage:

    .venv/bin/python tools/render-hatch-release.py [OUTPUT_DIR]
"""
import argparse
from pathlib import Path

import numpy as np
import pyvista as pv

ROOT = Path(__file__).resolve().parent.parent
CASE = ROOT / "models" / "classic" / "case" / "stl" / "kz-00003.stl"
DEFAULT_OUTPUT = ROOT / "images" / "classic"

SIZE = (1200, 800)
PART_COLOR = "#a3a8ae"
EDGE_COLOR = "#5f6368"
MARK_COLOR = "#e8141c"
LOOK = dict(smooth_shading=True, specular=0.25, specular_power=20, ambient=0.25, diffuse=0.8)

# The case is turned upright as in render-thumbnails.py: rotated -90 degrees
# about X, then -90 degrees about Z. In that frame the tube's axis is at
# x = 102.0, y = -1.5. It runs from the bottom face, z = -54.1, to the hatch
# ledge, z = -12.8, and its bore is 3.0 mm.
TUBE_X, TUBE_Y = 102.0, -1.5
TUBE_BOTTOM, TUBE_TOP = -54.1, -12.8

# A 2 mm hex key to ISO 2936: 2.0 mm across flats, long arm 56 mm, short arm 18 mm.
KEY_ACROSS_CORNERS = 2.0 / np.cos(np.radians(30))
KEY_LONG, KEY_SHORT = 56.0, 18.0


def load_case():
    mesh = pv.read(CASE).rotate_x(-90).rotate_z(-90)
    return mesh.compute_normals(feature_angle=30, split_vertices=True)


def hex_key():
    """The key with the tip of its long arm at the hatch ledge."""
    r = KEY_ACROSS_CORNERS / 2
    bottom = TUBE_TOP - KEY_LONG
    long_arm = pv.Cylinder(center=(TUBE_X, TUBE_Y, (TUBE_TOP + bottom) / 2), direction=(0, 0, 1),
                           radius=r, height=KEY_LONG, resolution=6)
    short_arm = pv.Cylinder(center=(TUBE_X + KEY_SHORT / 2, TUBE_Y, bottom), direction=(1, 0, 0),
                            radius=r, height=KEY_SHORT, resolution=6)
    return long_arm + short_arm


def plotter_for(case, opacity=1.0):
    plotter = pv.Plotter(off_screen=True, window_size=SIZE)
    plotter.set_background("white")
    plotter.add_mesh(case, color=PART_COLOR, opacity=opacity, **LOOK)
    if opacity == 1.0:
        edges = case.extract_feature_edges(feature_angle=30, boundary_edges=True,
                                           non_manifold_edges=False, manifold_edges=False)
        plotter.add_mesh(edges, color=EDGE_COLOR, line_width=1.2)
    return plotter


def finish(plotter, case, direction, output):
    d = np.array(direction, float)
    d /= np.linalg.norm(d)
    centre = np.array(case.center)
    plotter.enable_parallel_projection()
    plotter.camera_position = [tuple(centre + d * 1000), tuple(centre), (0, 0, 1)]
    plotter.reset_camera()
    plotter.camera.zoom(1.15)
    plotter.enable_anti_aliasing("ssaa")
    plotter.screenshot(output)
    plotter.close()
    print(f"Rendered {output}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("output_dir", type=Path, nargs="?", default=DEFAULT_OUTPUT,
                        help="folder for the PNG files (default: images/classic)")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    case = load_case()

    plotter = plotter_for(case)
    ring = pv.Disc(center=(TUBE_X, TUBE_Y, TUBE_BOTTOM - 0.3), inner=5.5, outer=8.0,
                   normal=(0, 0, 1), c_res=80)
    plotter.add_mesh(ring, color=MARK_COLOR, lighting=False)
    finish(plotter, case, (0.35, -0.6, -1.0), args.output_dir / "kz-00003-hatch-release-below.png")

    plotter = plotter_for(case, opacity=0.25)
    plotter.add_mesh(hex_key(), color=MARK_COLOR, lighting=False)
    finish(plotter, case, (0.6, -1.0, 0.35), args.output_dir / "kz-00003-hatch-release-key.png")


if __name__ == "__main__":
    main()
