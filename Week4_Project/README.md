# Week 4: Troubleshooting Guide and Maintenance Plan
Smart Wearable Multi-Parameter Patient Monitoring Device (ECG + PPG/SpO2, ESP32).

- `Week4_Troubleshooting_Maintenance_Guide.docx` / `.pdf`: the full guide (flowcharts, 7 repair SOPs, tests, PM schedule, hazards, case study)
- `flowcharts/`: diagnostic flowchart sources (.mmd, .dot) and images (.png); `mm2dot.py` converts .mmd to Graphviz
- `build_scripts/`: Python (python-docx) scripts that build the document

Rebuild: `dot -Tpng -Gdpi=170 flowcharts/f0_master.dot -o f0_master.png` (and the others), then `python build_scripts/part3.py`.
Note: the device is a student design and the case study values are hypothetical.
