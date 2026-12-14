#!/usr/bin/env python3
# SPDX-License-Identifier: CERN-OHL-S-2.0
# Copyright 2026 Code Surfer LLC and KILOZED contributors.
"""Render thumbnail images of the KILOZED Classic parts from their STL files.

Each image is named after the part number, for example kz-00003.png.
Each part is rendered in neutral grey on white, 1200 x 800 pixels, with a
parallel projection. The badge lettering is black. The images show exactly
the published STL files, so render them again whenever a model changes.

By default the images are written to images/classic/, where the README
shows them. The website uses the same images: copy them to iCloud Drive at
Documents/kilozed-original-images/parts/ and run scripts/generate-images.sh
in the landing-page repository.

Setup:

    python3 -m venv .venv
    .venv/bin/pip install -r tools/requirements.txt

Usage:

    .venv/bin/python tools/render-thumbnails.py [OUTPUT_DIR]
"""
import argparse
from pathlib import Path

import pyvista as pv

ROOT = Path(__file__).resolve().parent.parent
MODELS = ROOT / "models" / "classic"
DEFAULT_OUTPUT = ROOT / "images" / "classic"

SIZE = (1200, 800)
BACKGROUND = "white"
PART_COLOR = "#a3a8ae"
LETTERING_COLOR = "#1c1c1e"
EDGE_COLOR = "#5f6368"
LOOK = dict(smooth_shading=True, specular=0.25, specular_power=20, ambient=0.25, diffuse=0.8)

ISOMETRIC = (1.0, -1.3, 0.9)
FROM_ABOVE = (0.25, -1.0, 1.6)

# Component, STL path, rotation about X so that the outside faces up,
# rotation about Z (positive is counter-clockwise seen from above), view direction.
PARTS = [
    ("case", "case/stl/kz-00003.stl", -90, -90, ISOMETRIC),
    ("keyboard-bezel", "keyboard-bezel/stl/kz-00004.stl", 0, 0, ISOMETRIC),
    ("top-hatch", "top-hatch/stl/kz-00005.stl", 90, 90, ISOMETRIC),
    ("badge", "badge/stl/kz-00006.stl", 0, 0, FROM_ABOVE),
]

BADGE_LETTER_HEIGHT = 0.5  # mm above the plate, as in the badge model


def render(name, stl, rotate_x, rotate_z, direction, output_dir):
    """Render one part to OUTPUT_DIR/kz-NNNNN.png, named after its part number."""
    mesh = pv.read(MODELS / stl)
    if rotate_x:
        mesh = mesh.rotate_x(rotate_x)
    if rotate_z:
        mesh = mesh.rotate_z(rotate_z)
    mesh = mesh.translate([-c for c in mesh.center])
    mesh = mesh.compute_normals(feature_angle=30, split_vertices=True)

    plotter = pv.Plotter(off_screen=True, window_size=SIZE)
    plotter.set_background(BACKGROUND)
    if name == "badge":
        # The lettering is every face above the plate's top surface.
        raised = mesh.cell_centers().points[:, 2] > mesh.bounds[5] - BADGE_LETTER_HEIGHT + 0.01
        plotter.add_mesh(mesh.extract_cells(~raised), color=PART_COLOR, **LOOK)
        plotter.add_mesh(mesh.extract_cells(raised), color=LETTERING_COLOR, **LOOK)
    else:
        plotter.add_mesh(mesh, color=PART_COLOR, **LOOK)
    edges = mesh.extract_feature_edges(
        feature_angle=30, boundary_edges=True, non_manifold_edges=False, manifold_edges=False
    )
    plotter.add_mesh(edges, color=EDGE_COLOR, line_width=1.2)
    plotter.enable_parallel_projection()
    plotter.camera_position = [tuple(d * 1000 for d in direction), (0, 0, 0), (0, 0, 1)]
    plotter.reset_camera()
    plotter.camera.zoom(1.15)
    plotter.enable_anti_aliasing("ssaa")
    output = output_dir / f"{Path(stl).stem}.png"
    plotter.screenshot(output)
    plotter.close()
    print(f"Rendered {output}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "output_dir", type=Path, nargs="?", default=DEFAULT_OUTPUT,
        help="folder for the PNG files (default: images/classic)",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for part in PARTS:
        render(*part, args.output_dir)


if __name__ == "__main__":
    main()
