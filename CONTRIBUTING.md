# Contributing to KILOZED Mechanical

Thank you for your interest in the KILOZED mechanical designs. The [organization contributing guidelines](https://github.com/KILOZED/.github/blob/main/CONTRIBUTING.md) apply to this repository: Developer Certificate of Origin sign-off (`git commit -s`), licensing, commit messages, and the [Code of Conduct](https://github.com/KILOZED/.github/blob/main/CODE_OF_CONDUCT.md). This file adds what is specific to the mechanical designs.

## Print Reports

The most useful contribution right now is a test print. See the pinned [call for test prints](https://github.com/KILOZED/mechanical/issues/1), then open a [print report](https://github.com/KILOZED/mechanical/issues/new?template=print-report.yml), whether the print went well or not. State the commit or download date of the files you printed.

## Suggestions

KILOZED keeps its current design: suggestions that fix a problem or improve fit, printing, or assembly go into its revisions. New features, such as room for a ZXpand, are collected for KILOZED E in the pinned [Ideas for KILOZED E](https://github.com/KILOZED/mechanical/issues/8) issue: comment there, or open a [suggestion](https://github.com/KILOZED/mechanical/issues/new?template=suggestion.yml) and choose the product it is for. See [Design Scope](https://github.com/KILOZED/system/blob/main/docs/product-architecture.md#design-scope).

## Before Changing a Model

FreeCAD files cannot be merged. Two pull requests that change the same model cannot both be accepted without one of them being redone. Open an issue first and say which model you intend to change, so that work is not duplicated.

## Changing a Model

- Use FreeCAD 1.1 or later. Make the change in the FreeCAD model, which is the design authority, not only in the STEP or STL file.
- Keep each model a single PartDesign Body that produces one valid solid. Use millimeters.
- Keep the model self-contained: no references to fonts, images, or other files outside the model, and no imported working geometry that the design does not use.
- Leave the document properties unchanged: License `CERN-OHL-S-2.0`, the CERN-OHL version 2 License URL, Company `Code Surfer LLC`, and empty Created By and Last Modified By. If FreeCAD's **Set on save** option under Settings → General → Document is enabled, check these properties after saving.
- Regenerate the STEP and the binary STL from the changed model and commit them in the same pull request, under the existing names (`kz-NNNNN.step`, `kz-NNNNN.stl`).
- Regenerate the renders with `tools/render-thumbnails.py` and commit the changed images in `images/classic/`. The maintainers update the website from these renders.
- Do not commit FreeCAD backup files (`*.FCBak`); they are ignored.
- Files larger than 50 MB need agreement before they are added.

Naming, revisions, and the rules for recreated models are defined in the [Design Repository Conventions](https://github.com/KILOZED/system/blob/main/docs/design-repository-conventions.md).

## Describing the Change

Because FreeCAD files cannot be reviewed as text, describe the change in the pull request:

- what changed and why, with the features or sketches affected;
- before and after screenshots of the changed area;
- whether the change affects a mating part, such as the case and top hatch;
- whether you have printed the changed part.

Add an entry to `CHANGELOG.md` under **Unreleased**.
