---
description: Project-specific source-of-truth paths and workspace conventions for custom_split_keyboard
---

# Custom Split Keyboard — Workspace Guidelines

## Repository Source of Truth
- **Active Documentation**: Edit Markdown in `docs/` (Zensical, configured by `zensical.toml`, deployed via `.github/workflows/deploy.yml`). Treat `docs_latex/` as archived legacy sources (except tracked reference PDFs under `docs_latex/research_documents/`).
- **Mechanical CAD**: Active CAD is maintained externally in Onshape; binary 3D/SolidWorks files and `OTS/` are gitignored.
- **Physical Layout & Keymap**: `ECAD/Ergogen/keyboard_layout.yaml` (geometry) paired with `ECAD/Ergogen/keymap_metadata.yaml` (layers, power zones, homing).

## Local Tooling
- **Matplotlib in Sandbox**: Prefix `uv run python` commands that import `matplotlib` with `MPLCONFIGDIR=/tmp/mpl` to avoid read-only config directory warnings and cache rebuilds.
