# Repository Structure

## Purpose

This document defines the directory structure and organizational conventions for the KILOZED mechanical design repository.

The repository is organized by product and then by mechanical component. Each component contains its native CAD source files, interchange models, and additive manufacturing files.

## Directory Structure

The following represents the intended repository structure. Directories are created as needed.

```text
mechanical/
├── models/
│   └── classic/
│       ├── case/
│       │   ├── freecad/
│       │   ├── step/
│       │   └── stl/
│       ├── keyboard-bezel/
│       │   ├── freecad/
│       │   ├── step/
│       │   └── stl/
│       ├── top-hatch/
│       │   ├── freecad/
│       │   ├── step/
│       │   └── stl/
│       ├── badge/
│       │   ├── freecad/
│       │   ├── step/
│       │   └── stl/
│       └── assembly/
│           ├── bom/
│           ├── freecad/
│           └── step/
├── docs/
│   ├── interfaces/
│   ├── manufacturing/
│   └── repository-structure.md
├── images/
│   └── classic/
├── tools/
│   ├── render-thumbnails.py
│   └── requirements.txt
├── .github/
│   └── workflows/
│       └── validate.yml
├── .gitattributes
├── .gitignore
├── CHANGELOG.md
├── LICENSE
└── README.md
```

## Products

| Directory          | Product                                                                   |
| ------------------ | ------------------------------------------------------------------------- |
| `models/classic/`  | KILOZED (Classic).                                                        |
| `models/enhanced/` | KILOZED E (Enhanced). Created when Enhanced mechanical designs exist.     |

Classic and Enhanced share no mechanical components. Each product directory contains a complete, independent set of component designs and the product's mechanical assembly. If a component is later verified as common to both products, it will be maintained once in `models/common/`.

## Mechanical Components

Each product directory contains the following component directories.

| Directory         | Description                                                                                                 |
| ----------------- | ----------------------------------------------------------------------------------------------------------- |
| `case/`           | Monobody enclosure accommodating the motherboard, ZX-Wespi carrier board, keyboard assembly, and top hatch. |
| `keyboard-bezel/` | Integrated key switch mounting plate, keyboard PCB bezel, and keyboard assembly mounting frame.             |
| `top-hatch/`      | Press-fit access cover incorporating an opening for the KILOZED badge.                                      |
| `badge/`          | Decorative KILOZED identification plate.                                                                    |
| `assembly/`       | Product-level mechanical assembly models referencing the product's components.                              |

## Model Formats

| Directory  | Purpose                                                                                  |
| ---------- | ---------------------------------------------------------------------------------------- |
| `step/`    | Vendor-neutral solid geometry for CAD interoperability.                                  |
| `stl/`     | Tessellated geometry for additive manufacturing.                                         |
| `3mf/`     | Additive manufacturing models, including color or material assignments where applicable. |
| `freecad/` | Authoritative FreeCAD source models.                                                     |
| `bom/`     | Bill of materials of the assembly, as defined in the system repository's [Bills of Materials](https://github.com/KILOZED/system/blob/main/docs/bills-of-materials.md). |

Additional format-specific directories may be introduced as required.

## Supporting Directories

| Directory             | Purpose                                                                                 |
| --------------------- | --------------------------------------------------------------------------------------- |
| `docs/`               | Engineering and project documentation.                                                  |
| `docs/interfaces/`    | Mechanical interface specifications, mating dimensions, and compatibility requirements. |
| `docs/manufacturing/` | Manufacturing instructions, material specifications, tolerances, and print settings.    |
| `images/`             | Mechanical design photographs, illustrations, and CAD renders.                          |
| `images/classic/`     | Renders of the Classic parts, generated from the STL files by `tools/render-thumbnails.py`. |
| `tools/`              | Scripts for working with the models. Python requirements are in `tools/requirements.txt`. |

## Repository Configuration Files

| File              | Purpose                                                                           |
| ----------------- | --------------------------------------------------------------------------------- |
| `README.md`       | Project introduction and documentation navigation.                                |
| `CHANGELOG.md`    | Record of released mechanical design changes.                                     |
| `LICENSE`         | Complete CERN-OHL-S-2.0 license text.                                             |
| `.gitattributes`  | File type handling. Git LFS is not used.                                          |
| `.gitignore`      | Exclusion rules for temporary, generated, and application-specific working files. |

## Organizational Conventions

- Directory names use lowercase kebab-case.
- Mechanical designs are organized by product, then by component.
- Each product's components and mechanical assembly are maintained within its product directory.
- Each mechanical component has a dedicated directory.
- Native CAD source files are distinguished from exported geometry.
- Exported files are named after their part number in lowercase, for example `kz-00003.stl`.
- Print-ready files add `-print`, for example `kz-00004-print.3mf`.
- Proprietary CAD files are not published.
- Product configurations and component revisions are defined in the system repository, not in this repository.
- Exported models must correspond to an identifiable source revision.
- Historical revisions are maintained through Git rather than duplicated in version-specific directories.
- Empty directories are not maintained.
- Additional directories and file formats are introduced as required.
- This document is updated whenever the repository structure or organizational conventions change.

Conventions common to all design repositories are defined in [Design Repository Conventions](https://github.com/KILOZED/system/blob/main/docs/design-repository-conventions.md).
