# Nonplanar Voron Trident R2 250

Working files for a Voron Trident R2 250 converted for nonplanar printing. The CAD itself lives in Onshape; this repository keeps what Onshape does not hold:

- **Generator scripts** (Python / CadQuery) that produced the STEP files imported into Onshape, one hidden working folder per design step (`.daylight`, `.feed43`, `.work-yharness`, …).
- **Print projects** (`.3mf`) for Bambu Studio, including the plates in `trident r2 chris/`.
- **Notes, guides and reports** in `outputs/` and the working folders.
- **Simulation results and re-run kit**: OpenFOAM case settings (`system/`, `0/`, `constant/` without the mesh) and the input geometry for each airflow study, plus the result zips and CSVs. Meshes and solved fields are left out; the generators rebuild them.

## Rebuilding

Python environment (Python 3.12):

```
uv venv --python 3.12 .venv && uv pip install -r cad-python-packages.txt
```

The airflow cases were solved with OpenFOAM v1912 (`simpleFoam`).

Two result archives are split into 95 MB parts because of GitHub's file size limit. Rejoin them with:

```
cat "outputs/DownDraftFlow/Simulation.zip.part-"* > outputs/DownDraftFlow/Simulation.zip
cat "outputs/R2 250/V8 - Airflow fields and solver inputs.zip.part-"* > "outputs/R2 250/V8 - Airflow fields and solver inputs.zip"
```
