# Project instructions

## Code review

- Write at most 50 lines of code per review batch, counted across all files and edits. Count each added or rewritten line, including comments and blank lines.
- If a task needs more than 50 lines, split it into smaller, coherent batches. Stop at a natural review point before exceeding the limit.
- After each batch, summarize the changes, list the files and line count, and report any checks performed. Wait for the user's explicit approval before writing more code. Starting a new file, tool call, or turn does not reset the limit.

## Project goals and learning approach

- First build a reusable Python application in VS Code that uses PyQGIS as its spatial processing engine. Keep the core independent of datasets, providers, field names and regions.
- Explain each operation's inputs and outputs using small in-memory geometries with known results. Allow callers to supply their own inputs.
- Defer dataset selection and vegetation analysis. Keep SLATS as an optional future example.

## Architecture

- Use Python and standalone PyQGIS for local spatial analysis, GeoPackages for persistence and QGIS Desktop for visual inspection. Keep processing runnable without the GUI.
- Isolate provider-specific API calls in clients. Queensland's public ArcGIS REST endpoint supplies SLATS data. Keep processing independent of ArcGIS software and licensing.
- Prefer focused classes with clear responsibilities. Keep data retrieval, storage, geometric operations, vegetation analysis and rendering separate. Introduce classes as needed.
- Keep configuration environment-driven. QgisClient loads QgisConfig from clients/qgis/qgis_config.py at runtime. Keep each engine’s .env beside its configuration module and out of Git. Set QGIS_PREFIX_PATH explicitly in clients/qgis/.env.
- Consider Docker, PostGIS, FastAPI, web maps and satellite imagery clients as future options when needed. Keep the current workflow local.

## Pipeline handoff

- Automated tests are deferred at the user’s request.

- Check the current files before resuming and update this handoff as work progresses. Continue to honour pending review checkpoints across conversations.
- download_slats.py uses SlatsClient to retrieve layer 257 (2023–24 change) near Emerald. The first run saved 2,183 features in five GeoJSON pages under data/raw/slats/change_2023_2024/.
- The existing GeoPackages under data/raw/slats/ were created separately. Open projects/emerald_slats.qgz for the corrected woody and non-woody styling.
- QgisConfig uses Pydantic Settings. The bundled Pydantic and core versions conflict. Install project dependencies with `/Applications/QGIS.app/Contents/MacOS/python -m pip install --target .deps -r requirements.txt`.
- Run `PYTHONPATH="$PWD/.deps" QT_QPA_PLATFORM=offscreen /Applications/QGIS.app/Contents/MacOS/python spatial_app.py` from the project root. Expect 100.0. Runtime verification is pending dependency installation.
- This workspace currently contains the geometry example. The SLATS files described here are absent.
- Some downloaded features fall outside the requested bounds. Check intersections and clip to the study area before calculating regional areas.

## Práctica de español

Cuando el usuario escriba en español, corrige brevemente los errores que encuentres y luego responde al contenido de su mensaje.
