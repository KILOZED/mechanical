# Changelog

All notable changes to the KILOZED mechanical designs are documented in this file. The format follows [Keep a Changelog](https://keepachangelog.com/). Released revisions receive sections named after their revision tags, for example `kz-00003-b`.

## Unreleased

### Added

- Repository documentation, structure, and licensing.
- Development FreeCAD source models with STEP and STL exports for the Classic monobody case (KZ-00003), keyboard bezel (KZ-00004), top hatch (KZ-00005), and badge (KZ-00006).
- Badge lettering built from the glyph data of [Zeddy](https://github.com/KILOZED/zeddy-font) v1.0.
- History and status of the Classic parts in the README: designers, original CAD, checks, and test printing.
- Issue forms for print reports, problem reports, and suggestions.
- Contributing guidelines for the mechanical designs.
- Renders of the Classic parts in the README, and `tools/render-thumbnails.py`, which generates them from the STL files.
- Bill of materials of the Classic mechanical assembly (KZ-00002), validated against the part registry on every push and pull request.

### Changed

- The enhanced product is spelled KILOZED-E, with a hyphen.
- README: the ZXpand cannot be fitted directly to KILOZED, and a bus extender card that connects it outside the case will be published as open-source hardware.
- README and contributing guidelines link to the pinned [Ideas for KILOZED-E](https://github.com/KILOZED/mechanical/issues/8) issue.
- README: How to Help is its own section near the top, with steps, photos, and an email address for people without a GitHub account. The README and contributing guidelines state the design scope: KILOZED keeps its current design, new features are collected for KILOZED-E, and the ZXpand cannot be fitted to KILOZED.
- Suggestion form asks which product the suggestion is for and has a photos field.
- FreeCAD models adopted as the authoritative mechanical source format. Proprietary CAD files are not published.
