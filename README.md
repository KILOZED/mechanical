# KILOZED Mechanical

Mechanical designs, native CAD source files, interchange models, and additive manufacturing resources for KILOZED — an open-source hardware reimagining of the Sinclair ZX81 and Timex Sinclair 1000.

## Product Family

| Product   | Designation | Status             |
| --------- | ----------- | ------------------ |
| KILOZED   | Classic     | Active development |
| KILOZED E | Enhanced    | Planned            |

Classic and Enhanced share no mechanical components: each product has its own case, keyboard bezel, top hatch, and badge. Product definitions are maintained in the [system repository](https://github.com/KILOZED/system/blob/main/docs/product-architecture.md).

## Mechanical Components

| Component      | Description                                                                      |
| -------------- | -------------------------------------------------------------------------------- |
| Monobody Case  | Main enclosure accommodating the electronics and keyboard assembly.              |
| Keyboard Bezel | Integrated key switch mounting plate, PCB surround, and keyboard mounting frame. |
| Top Hatch      | Press-fit access cover for the internal electronics.                             |
| Badge          | Decorative KILOZED identification plate.                                         |

The keyboard bezel is maintained in this repository because it forms an integral interface with the enclosure. It is also a constituent of the keyboard assembly; keyboard documentation references the bezel design here rather than duplicating it.

## CAD and Manufacturing Formats

- **FreeCAD** — Authoritative parametric source models.
- **STEP** — Vendor-neutral solid models for CAD interoperability.
- **STL / 3MF** — Models for additive manufacturing, including print-ready files with orientation and support fins where available.

The Classic designs were originally developed in Pro/ENGINEER / Creo. They are published as verified parametric FreeCAD recreations, which are the design authority from verification onward. See [Design Repository Conventions](https://github.com/KILOZED/system/blob/main/docs/design-repository-conventions.md#mechanical-source-models).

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
