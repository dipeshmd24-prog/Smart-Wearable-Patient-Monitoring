# Smart Wearable Multi-Parameter Patient Monitor: CAD Prototype (Week 2)
Parametric CadQuery model of a wrist-worn ECG / PPG pulse / SpO2 monitor, with interference checks and linear static FEA.

## Folders
- cad/    model.py, STEP assembly and shells, per-part STL
- sim/    fea.py, checks.py, render.py, fea_results.json
- images/ CAD views and result plots
- report/ Word report and its generator

## Run
    pip install -r requirements.txt
    python cad/model.py      # build, validate, clash check, export
    python sim/checks.py     # button sweep, clearances, power/thermal estimates
    python sim/fea.py        # FEA (about 10 min)
    python sim/render.py     # screenshots

Gmsh on Linux may need libglu1-mesa. Component shapes are simplified envelopes; no physical prototype has been tested.
