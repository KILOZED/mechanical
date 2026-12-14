# KILOZED Mechanical

Mechanical designs, native CAD source files, interchange models, and additive manufacturing resources for KILOZED — an open-source hardware reimagining of the Sinclair ZX81 and Timex Sinclair 1000.

## Product Family

| Product   | Designation | Status             |
| --------- | ----------- | ------------------ |
| KILOZED   | Classic     | Active development |
| KILOZED E | Enhanced    | Planned            |

Classic and Enhanced share no mechanical components: each product has its own case, keyboard bezel, top hatch, and badge. Product definitions are maintained in the [system repository](https://github.com/KILOZED/system/blob/main/docs/product-architecture.md).

## Mechanical Components

| Component      | Classic Part Number | Description                                                                      |
| -------------- | ------------------- | -------------------------------------------------------------------------------- |
| Monobody Case  | KZ-00003            | Main enclosure accommodating the electronics and keyboard assembly.              |
| Keyboard Bezel | KZ-00004            | Integrated key switch mounting plate, PCB surround, and keyboard mounting frame. |
| Top Hatch      | KZ-00005            | Press-fit access cover for the internal electronics.                             |
| Badge          | KZ-00006            | Decorative KILOZED identification plate.                                         |

The keyboard bezel is maintained in this repository because it forms an integral interface with the enclosure. It is also a constituent of the keyboard assembly; keyboard documentation references the bezel design here rather than duplicating it.

## Downloads

The following KILOZED Classic files are development files: they are not yet released revisions and may change. The FreeCAD models have not yet been verified against the reference STEP exports of the original Creo designs.

| Component      | Part Number | FreeCAD                                                                | STEP                                                              | STL                                                            |
| -------------- | ----------- | ---------------------------------------------------------------------- | ----------------------------------------------------------------- | -------------------------------------------------------------- |
| Monobody Case  | KZ-00003    | [kz-00003.FCStd](models/classic/case/freecad/kz-00003.FCStd)           | [kz-00003.step](models/classic/case/step/kz-00003.step)           | [kz-00003.stl](models/classic/case/stl/kz-00003.stl)           |
| Keyboard Bezel | KZ-00004    | [kz-00004.FCStd](models/classic/keyboard-bezel/freecad/kz-00004.FCStd) | [kz-00004.step](models/classic/keyboard-bezel/step/kz-00004.step) | [kz-00004.stl](models/classic/keyboard-bezel/stl/kz-00004.stl) |
| Top Hatch      | KZ-00005    | [kz-00005.FCStd](models/classic/top-hatch/freecad/kz-00005.FCStd)      | [kz-00005.step](models/classic/top-hatch/step/kz-00005.step)      | [kz-00005.stl](models/classic/top-hatch/stl/kz-00005.stl)      |
| Badge          | KZ-00006    | [kz-00006.FCStd](models/classic/badge/freecad/kz-00006.FCStd)          | [kz-00006.step](models/classic/badge/step/kz-00006.step)          | [kz-00006.stl](models/classic/badge/stl/kz-00006.stl)          |

All files use millimeters. Print-ready files, oriented and with support fins, will follow.

## CAD and Manufacturing Formats

- **FreeCAD** — Authoritative parametric source models, saved with FreeCAD 1.1. Open them with FreeCAD 1.1 or later.
- **STEP** — Vendor-neutral solid models for CAD interoperability.
- **STL / 3MF** — Models for additive manufacturing, including print-ready files with orientation and support fins where available.

The Classic designs were originally developed in Pro/ENGINEER / Creo. They are published as parametric FreeCAD recreations, each of which becomes the design authority once verified. See [Design Repository Conventions](https://github.com/KILOZED/system/blob/main/docs/design-repository-conventions.md#mechanical-source-models).

## Documentation

- [Repository Structure](docs/repository-structure.md)
- [Changelog](CHANGELOG.md)
- [Design Repository Conventions](https://github.com/KILOZED/system/blob/main/docs/design-repository-conventions.md)

## Development Status

KILOZED is under active development. Mechanical designs, manufacturing resources, and documentation will be published as they become available.

## License

The KILOZED mechanical designs and associated documentation are licensed under the [CERN Open Hardware Licence Version 2 — Strongly Reciprocal (CERN-OHL-S v2)](LICENSE).

SPDX-License-Identifier: `CERN-OHL-S-2.0`

Copyright 2026 Code Surfer LLC and KILOZED contributors.

The license does not grant any rights to the KILOZED name or logo.

## Project Links

- [KILOZED GitHub Organization](https://github.com/KILOZED)
- [KILOZED System Repository](https://github.com/KILOZED/system)
- [KILOZED Website](https://kilozed.codesurfer.dev)
