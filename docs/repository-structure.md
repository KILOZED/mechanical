# Repository Structure

## Purpose

This document defines the directory structure and organizational conventions for the KILOZED mechanical design repository.

The repository is organized by mechanical component, with each component containing its respective native CAD source files, interchange models, and additive manufacturing files.

## Directory Structure

The following represents the intended repository structure. Directories are created as needed.

```text
mechanical/
├── models/
│   ├── case/
│   │   ├── creo/
│   │   ├── step/
│   │   └── stl/
│   ├── keyboard-bezel/
│   │   ├── creo/
│   │   ├── step/
│   │   └── stl/
│   ├── top-hatch/
│   │   ├── creo/
│   │   ├── step/
│   │   └── stl/
│   └── badge/
│       ├── creo/
│       ├── step/
│       └── stl/
├── assembly/
├── docs/
│   ├── interfaces/
│   ├── manufacturing/
│   └── repository-structure.md
├── images/
├── .gitattributes
├── .gitignore
├── CHANGELOG.md
├── CONTRIBUTING.md
├── manifest.yaml
├── LICENSE
└── README.md
```

## Mechanical Components

| Directory                | Description                                                                                                 |
| ------------------------ | ----------------------------------------------------------------------------------------------------------- |
| `models/case/`           | Monobody enclosure accommodating the motherboard, ZX-Wespi carrier board, keyboard assembly, and top hatch. |
| `models/keyboard-bezel/` | Integrated key switch mounting plate, keyboard PCB bezel, and keyboard assembly mounting frame.             |
| `models/top-hatch/`      | Press-fit access cover incorporating an opening for the KILOZED badge.                                      |
| `models/badge/`          | Decorative KILOZED identification plate.                                                                    |

## Model Formats

| Directory  | Purpose                                                                                  |
| ---------- | ---------------------------------------------------------------------------------------- |
| `creo/`    | Authoritative native Pro/ENGINEER or Creo CAD source files.                              |
| `step/`    | Vendor-neutral solid geometry for CAD interoperability.                                  |
| `stl/`     | Tessellated geometry for additive manufacturing.                                         |
| `3mf/`     | Additive manufacturing models, including color or material assignments where applicable. |
| `freecad/` | Independently maintained editable FreeCAD models, where available.                       |

Additional format-specific directories may be introduced as required.

## Supporting Directories

| Directory             | Purpose                                                                                 |
| --------------------- | --------------------------------------------------------------------------------------- |
| `assembly/`           | Mechanical assembly models and assembly-level CAD files.                                |
| `docs/`               | Engineering and project documentation.                                                  |
| `docs/interfaces/`    | Mechanical interface specifications, mating dimensions, and compatibility requirements. |
| `docs/manufacturing/` | Manufacturing instructions, material specifications, tolerances, and print settings.    |
| `images/`             | Mechanical design photographs, illustrations, and CAD renders.                          |

## Repository Configuration Files

| File              | Purpose                                                                           |
| ----------------- | --------------------------------------------------------------------------------- |
| `README.md`       | Project introduction and documentation navigation.                                |
| `CHANGELOG.md`    | Record of released mechanical design changes.                                     |
| `CONTRIBUTING.md` | Guidelines for contributing to the mechanical designs.                            |
| `manifest.yaml`   | Machine-readable mechanical assembly configuration and component revisions.       |
| `LICENSE`         | Applicable licensing terms.                                                       |
| `.gitattributes`  | Git file handling and Git LFS configuration.                                      |
| `.gitignore`      | Exclusion rules for temporary, generated, and application-specific working files. |

## Organizational Conventions

- Directory names use lowercase kebab-case.
- Each mechanical component has a dedicated directory.
- Native CAD source files are distinguished from exported geometry.
- Exported models must correspond to an identifiable source revision.
- Historical revisions are maintained through Git rather than duplicated in version-specific directories.
- Empty directories are not maintained.
- Additional directories and file formats are introduced as required.
- This document is updated whenever the repository structure or organizational conventions change.
