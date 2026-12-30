# KILOZED Mechanical

Mechanical designs, native CAD source files, interchange models, and additive manufacturing resources for KILOZED — an open-source hardware reimagining of the Sinclair ZX81 and Timex Sinclair 1000.

## Product Family

| Product   | Designation | Status             |
| --------- | ----------- | ------------------ |
| KILOZED   | Classic     | Active development |
| KILOZED-E | Enhanced    | Planned            |

Classic and Enhanced share no mechanical components: each product has its own case, keyboard bezel, top hatch, and badge. Product definitions are maintained in the [system repository](https://github.com/KILOZED/system/blob/main/docs/product-architecture.md).

KILOZED keeps its current design. Suggestions that fix a problem or improve fit, printing, or assembly go into its revisions. New features are collected for KILOZED-E in [Ideas for KILOZED-E](https://github.com/KILOZED/mechanical/issues/8). See [Design Scope](https://github.com/KILOZED/system/blob/main/docs/product-architecture.md#design-scope).

The ZXpand cannot be fitted directly to KILOZED: the shape of the case and the position of the VGA port do not allow it. A bus extender card, now a prototype, will connect the ZXpand and other expansion devices outside the case, with KILOZED unchanged. It will be published as open-source hardware. Support for the ZXpand is also being considered for KILOZED-E.

## How to Help

Print a part and tell us how it went, report a problem, or suggest an improvement:

1. Open a [new issue](https://github.com/KILOZED/mechanical/issues/new/choose) in this repository. You need a free GitHub account.
2. Choose **Print report**, **Problem report**, or **Suggestion**.
3. Fill in the form, and drag your photos into it.

No GitHub account? Email [kilozed@codesurfer.dev](mailto:kilozed@codesurfer.dev) with your photos, and say whether we may post them, with your name or without it, in a public issue.

Changes to the models are welcome as pull requests. See [Contributing](CONTRIBUTING.md).

## Mechanical Components

| Component      | Classic Part Number | Description                                                                      | Render |
| -------------- | ------------------- | -------------------------------------------------------------------------------- | ------ |
| Monobody Case  | KZ-00003            | Main enclosure accommodating the electronics and keyboard assembly.              | <img src="images/classic/kz-00003.png" alt="Render of the KILOZED monobody case" width="240"> |
| Keyboard Bezel | KZ-00004            | Integrated key switch mounting plate, PCB surround, and keyboard mounting frame. | <img src="images/classic/kz-00004.png" alt="Render of the KILOZED keyboard bezel" width="240"> |
| Top Hatch      | KZ-00005            | Press-fit access cover for the internal electronics.                             | <img src="images/classic/kz-00005.png" alt="Render of the KILOZED top hatch" width="240"> |
| Badge          | KZ-00006            | Decorative KILOZED identification plate.                                         | <img src="images/classic/kz-00006.png" alt="Render of the KILOZED badge" width="240"> |

The renders are generated from the published STL files by [`tools/render-thumbnails.py`](tools/render-thumbnails.py). The badge lettering is shown in black for legibility.

The keyboard bezel is maintained in this repository because it forms an integral interface with the enclosure. It is also a constituent of the keyboard assembly; keyboard documentation references the bezel design here rather than duplicating it.

## History and Status

### Where the Designs Come From

| Component      | Part Number | Designed by                                       | Original CAD | Published FreeCAD source                    |
| -------------- | ----------- | ------------------------------------------------- | ------------ | ------------------------------------------- |
| Monobody Case  | KZ-00003    | Misha Schmied                                     | Pro/ENGINEER | Recreation                                  |
| Keyboard Bezel | KZ-00004    | Ingo Schmied                                      | FreeCAD      | Original design                             |
| Top Hatch      | KZ-00005    | Misha Schmied; badge notch added by Ingo Schmied  | Pro/ENGINEER | Recreation, with the badge notch added      |
| Badge          | KZ-00006    | Ingo Schmied                                      | FreeCAD      | Original design, lettering from [Zeddy](https://github.com/KILOZED/zeddy-font) |

The case and top hatch were designed in Pro/ENGINEER, a proprietary CAD system, so their original files are not published. Instead, they have been rebuilt as parametric FreeCAD models, which anyone can open and change with free software. The keyboard bezel and badge were designed in FreeCAD from the start.

### Current State

| Component      | Export check | Checked against original | Test print and fit                                                                                       | Released revision |
| -------------- | ------------ | ------------------------ | -------------------------------------------------------------------------------------------------------- | ----------------- |
| Monobody Case  | Passed       | Pending                  | The original Pro/ENGINEER design has been printed and fitted. The FreeCAD recreation has not been printed yet. | None yet          |
| Keyboard Bezel | Passed       | Not applicable           | Printed and fitted as published.                                                                         | None yet          |
| Top Hatch      | Passed       | Pending                  | An earlier version was printed and fitted; it was too wide. The published model fixes the width but has not been printed yet. It still needs manual finishing after printing. | None yet          |
| Badge          | Passed       | Not applicable           | Printed and fitted with earlier lettering. The current lettering has not been printed yet.              | None yet          |

All files are **development files** and may change. Of the published files, only the keyboard bezel has been printed and fitted as it is. You are welcome to print the others, but expect fit problems.

- **Export check:** each STEP and STL file was compared with its FreeCAD model, using FreeCAD with the help of Claude Code. Each contains one valid solid, the volumes agree within 0.002 %, and each STL is closed. This shows that the files match each other, not that they match the original design.
- **Checked against original:** a FreeCAD recreation is compared with a STEP export of the original Pro/ENGINEER design: overall dimensions within 0.05 mm, volume within 0.1 %, and no unintended differences. The badge notch in the top hatch is an intended difference. Only then does the recreation become the design authority. The keyboard bezel and badge were designed in FreeCAD, so they have no other original.
- **Test print and fit:** the published files have been printed and fitted together with the parts they mate with. A print of the original design or of an earlier version does not count.
- **Released revision:** a part becomes revision A once it has passed these checks. Its files are then fixed under a Git tag, for example `kz-00003-a`, and print-ready files with orientation and support fins are added.

## Downloads

The following KILOZED files are development files. See [History and Status](#history-and-status).

| Component      | Part Number | FreeCAD                                                                | STEP                                                              | STL                                                            |
| -------------- | ----------- | ---------------------------------------------------------------------- | ----------------------------------------------------------------- | -------------------------------------------------------------- |
| Monobody Case  | KZ-00003    | [kz-00003.FCStd](models/classic/case/freecad/kz-00003.FCStd)           | [kz-00003.step](models/classic/case/step/kz-00003.step)           | [kz-00003.stl](models/classic/case/stl/kz-00003.stl)           |
| Keyboard Bezel | KZ-00004    | [kz-00004.FCStd](models/classic/keyboard-bezel/freecad/kz-00004.FCStd) | [kz-00004.step](models/classic/keyboard-bezel/step/kz-00004.step) | [kz-00004.stl](models/classic/keyboard-bezel/stl/kz-00004.stl) |
| Top Hatch      | KZ-00005    | [kz-00005.FCStd](models/classic/top-hatch/freecad/kz-00005.FCStd)      | [kz-00005.step](models/classic/top-hatch/step/kz-00005.step)      | [kz-00005.stl](models/classic/top-hatch/stl/kz-00005.stl)      |
| Badge          | KZ-00006    | [kz-00006.FCStd](models/classic/badge/freecad/kz-00006.FCStd)          | [kz-00006.step](models/classic/badge/step/kz-00006.step)          | [kz-00006.stl](models/classic/badge/stl/kz-00006.stl)          |

All files use millimeters. Print-ready files, oriented and with support fins, will follow.

## Removing the Top Hatch

The top hatch is pressed into a ledge in the case. To lift it out, use a 2 mm hex key (Allen key) with a long arm of at least 50 mm.

1. Find the small hole in the bottom of the case. It lies directly below the front right corner of the hatch, seen from the front with the case upright.
2. Push the long arm of the hex key into the hole and straight up through the tube inside the case, holding the short arm as a handle.
3. Push gently until the hatch lifts out of its ledge.

To refit the hatch, press it back into the ledge.

| The hole in the bottom of the case | The hex key in the tube, case shown see-through |
| ---------------------------------- | ----------------------------------------------- |
| <img src="images/classic/kz-00003-hatch-release-below.png" alt="The KILOZED case seen from below, with the hatch release hole circled in red" width="400"> | <img src="images/classic/kz-00003-hatch-release-key.png" alt="The KILOZED case shown see-through, with a 2 mm hex key pushed up through the tube to the hatch ledge" width="400"> |

The hole is 3.0 mm in the model and usually prints a little smaller; a 2 mm hex key still fits. The images are generated from the case STL file by [`tools/render-hatch-release.py`](tools/render-hatch-release.py).

## CAD and Manufacturing Formats

- **FreeCAD** — Authoritative parametric source models, saved with FreeCAD 1.1. Open them with FreeCAD 1.1 or later.
- **STEP** — Vendor-neutral solid models for CAD interoperability.
- **STL / 3MF** — Models for additive manufacturing, including print-ready files with orientation and support fins where available.

FreeCAD recreations of designs from proprietary CAD follow the rules in [Design Repository Conventions](https://github.com/KILOZED/system/blob/main/docs/design-repository-conventions.md#mechanical-source-models).

## Documentation

- [Contributing](CONTRIBUTING.md)
- [Repository Structure](docs/repository-structure.md)
- [Changelog](CHANGELOG.md)
- [Design Repository Conventions](https://github.com/KILOZED/system/blob/main/docs/design-repository-conventions.md)

## License

The KILOZED mechanical designs and associated documentation are licensed under the [CERN Open Hardware Licence Version 2 — Strongly Reciprocal (CERN-OHL-S v2)](LICENSE).

SPDX-License-Identifier: `CERN-OHL-S-2.0`

Copyright 2026 Code Surfer LLC and KILOZED contributors.

The license does not grant any rights to the KILOZED name or logo.

## Project Links

- [KILOZED GitHub Organization](https://github.com/KILOZED)
- [KILOZED System Repository](https://github.com/KILOZED/system)
- [KILOZED Website](https://kilozed.codesurfer.dev)
