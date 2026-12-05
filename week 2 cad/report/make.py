from docx import Document
from docx.shared import Pt,Inches,RGBColor,Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d=Document(); s=d.sections[0]
s.page_width,s.page_height=Mm(210),Mm(297)
for a in ("left_margin","right_margin","top_margin","bottom_margin"): setattr(s,a,Mm(16))
st=d.styles["Normal"]; st.font.name="Calibri"; st.font.size=Pt(10); st.paragraph_format.space_after=Pt(4); st.paragraph_format.line_spacing=1.05
for n,z in (("Heading 1",13),("Title",16)):
    h=d.styles[n]; h.font.name="Calibri"; h.font.size=Pt(z); h.font.color.rgb=RGBColor(0x1F,0x3A,0x5F); h.paragraph_format.space_before=Pt(6); h.paragraph_format.space_after=Pt(3)
H=lambda t:d.add_heading(t,1)
P=d.add_paragraph
def table(rows,w):
    t=d.add_table(rows=len(rows),cols=len(rows[0])); t.style="Light Grid Accent 1"; t.autofit=False
    for g,x in zip(t._tbl.tblGrid.findall(qn("w:gridCol")),w): g.set(qn("w:w"),str(int(x*56.7)))
    for i,r in enumerate(rows):
        for j,v in enumerate(r):
            c=t.cell(i,j); c.width=Mm(w[j]); c.text=str(v)
            p=c.paragraphs[0]; p.paragraph_format.space_after=0; p.runs[0].font.size=Pt(8)
def fig(f,w,cap):
    d.add_picture("images/"+f,width=Mm(w)); d.paragraphs[-1].alignment=1; d.paragraphs[-1].paragraph_format.space_after=0
    p=P(); p.alignment=1; r=p.add_run(cap); r.italic=True; r.font.size=Pt(8)
d.add_heading("Week 2: CAD Prototype of a Smart Wearable Multi-Parameter Patient Monitor",0)
P("Name: Dipesh Mazumder     Internship: YuvaIntern, Biomedical Engineering Trainee\nB.E. Biomedical Engineering, Aarupadai Veedu Institute of Technology, 2026–2027")
H("1. Objective and Design Basis")
P("This task turns the Week 1 concept into a dimensioned digital prototype and tests whether it can be assembled and withstand handling loads. Week 1 defined ECG and optical PPG (pulse rate, optional SpO₂) sensing, an ESP32-class controller, an OLED display, LED/buzzer alerts, protected rechargeable power and optional wireless data. Refinements made for CAD: a single-lead ECG using two back electrodes and one front electrode touched by a finger of the opposite hand (so ECG is an on-demand reading), an AD8232-type front end, a status LED below the display as in the Week 1 layout, USB-C charging, one button and a 22 mm strap. These parts are design selections, not validated choices.")
H("2. CAD Method")
P("The model was built in CadQuery 2 (Python, OpenCASCADE solid kernel). Every part is a solid generated from parameters, so a dimension can be changed and the assembly rebuilt. The sequence was: (1) rounded 50 × 40 mm base and lid shells split at the PCB top face (z = 10 mm); (2) four screw bosses, strap lugs, sensor and electrode openings and port cut-outs; (3) simplified envelope models of the electronics; (4) assembly, interference checking and export to STEP. Components are represented by nominal bounding shapes and should be confirmed against supplier datasheets before fabrication.")
fig("fig_views.png",118,"Figure 1. Assembled device (left) and skin-contact face showing two ECG electrodes and optical window (right).")
P("Overall case size is 50 × 40 × 18 mm; including lugs and protrusions the envelope is about 50.6 × 50 × 18.7 mm.")
fig("03_exploded.png",48,"Figure 2. Exploded view. Numbers refer to Table 1.")
d.add_page_break()
H("3. Key Parts and Their Function")
P("Table 1. Annotated parts list.")
table([["No.","Part (nominal size, mm)","Contribution to function"],
["1","Base shell, 2 mm wall, 1.5 mm floor","Holds the stack; strap lugs, bosses and openings"],
["2, 3","Back ECG electrodes, Ø7","Wrist contact; protrude 0.5 mm"],
["4","MAX30102 optical sensor, 5.6 × 3.3 × 1.55","PPG pulse and SpO₂ estimate (red/IR)"],
["5","Sensor PCB, 28 × 14 × 1","Locates sensor and back electrodes"],
["6","Li-Po 503035, 35 × 30 × 5.3, about 500 mAh","Power source (protected cell)"],
["7","Main PCB, 45.6 × 35.6 × 1.2","Mounts electronics; clamped by four screws"],
["8","ESP32-WROOM-32E, 25.5 × 18 × 3.1","Processing, quality checks, alerts, wireless"],
["9, 10","USB-C socket and charger IC","Cell charging and programming"],
["11","Buzzer, Ø7 × 3.5","Audible alert through three lid holes"],
["12, 13","Tact switch and side cap","User input and alert acknowledgement"],
["14","AD8232 ECG front end, 4 × 4 × 0.8","Amplifies and filters ECG; lead-off detection"],
["15","Status LED light pipe, Ø2.5","Visual alert and device status"],
["16–18","OLED header, board and 0.96 in glass","Readings, units and signal status"],
["19","Lid, 1.5 mm top","Display window, protection, screw anchorage"],
["20","Front ECG electrode, Ø6","Finger contact for the opposite hand"]],[14,70,90])
H("4. Design Choices and Assembly")
for t,x in [("Stacked layout: ","sensors, cell, main board and display are layered, keeping the footprint small at the cost of height."),
("Skin interface: ","the optical sensor and back electrodes sit on a separate lower board, so the cell does not separate them from the skin. The optical sensor is recessed 0.15 mm; a clear window and opaque surround are recommended to limit leakage light."),
("Fastening: ","four M2 × 12 screws enter from the back, pass through base boss and PCB, and cut into 1.7 mm lid pilots, giving about 3.6 mm engagement. Repeated servicing would justify brass inserts."),
("Patient safety: ","electrodes connect to the body, so ECG should run on battery only and be disabled while USB is connected; input protection resistors and leakage current assessment (IEC 60601-1) are required."),
("Material and process: ","ABS is assumed for prototyping. Skin-contact material for a real device needs biocompatibility evaluation (ISO 10993)."),
("Assembly order: ","electrodes and sensor board into base, cell, main PCB, display, lid with front electrode, screws, strap pins. Electrode leads are not yet modelled.")]:
    p=d.add_paragraph(style="List Bullet"); p.add_run(t).bold=True; p.add_run(x)
fig("04_section.png",84,"Figure 3. Section through the mid-plane showing the internal stack.")
H("5. Virtual Testing and Results")
P("Interference and clearance. Boolean intersection of all part pairs in the first layout found two clashes: ESP32 module against the tact switch (11.4 mm³) and display header against the buzzer (25.3 mm³). The module was shifted 1.5 mm, the header moved to the opposite display edge and the charger IC relocated. After aligning with Week 1 (adding electrodes, ECG front end and LED), all 190 pairs of the final model show zero clashes. Key gaps: display glass to lid 0.30 mm; cell to each PCB 0.40 mm; module to switch 0.20 mm; LED pipe to display board 0.25 mm.")
P("Button movement. The cap was stepped inward from 0 to 0.30 mm. It did not intersect either shell at any step; only its intended contact with the switch plunger increased. This is a geometric sweep, not a force or dynamic simulation.")
P("Structural analysis. Linear static finite element analysis used 10-node tetrahedra (scikit-fem, Gmsh mesh) with generic ABS: E = 2200 MPa, ν = 0.35, yield strength about 40 MPa. Load case A: 30 N spread over the lid top, lower rim and boss ends fixed. Load case B: 50 N pull on the two lug holes of one side, base screw bores fixed. Three mesh sizes (1.5, 1.1, 0.85 mm) were solved; results below are for the finest.")
table([["Case","Elements","Max. deflection (mm)","99th percentile / peak von Mises (MPa)","Safety factor on peak"],
["A: lid, 1.0 mm top","54,810","0.205","2.2 / 4.9","about 8"],
["A: lid, 1.5 mm top (chosen)","61,392","0.074","1.3 / 2.1","about 19"],
["B: strap lugs","69,960","0.110","3.1 / 7.7","about 5"]],[48,22,32,46,26])
fig("fig_fea.png",130,"Figure 4. Lid displacement under 30 N (left) and base stress under 50 N strap pull (right).")
P("Between the two finest meshes, maximum deflection changed by under 2 %. Peak stress kept rising at sharp edges (a local singularity), so the peak values and safety factors are indicative; adding fillets at the lug roots is advised. The 1.5 mm lid deflects 0.074 mm, well inside the 0.30 mm display gap. The 1.0 mm lid also stayed within that value but deflected about 2.7 times more, so 1.5 mm was retained for margin.")
H("6. Power and Thermal Estimates")
P("These are hand-calculation estimates using assumed average currents, 500 mAh capacity and 85 % usable energy. Self-heating assumes all power leaves the exposed 5,240 mm² surface with h = 10 W/m²K.")
table([["Mode (ESP32 / PPG / OLED / ECG / other, mA)","Total","Run time","Power","Temp. rise"],
["Continuous: 80 / 7 / 15 / 0.2 / 3","105.2 mA","4.0 h","0.39 W","about 7.4 K"],
["Power-saving: 35 / 7 / 1.5 / 0.2 / 3","46.7 mA","9.1 h","0.17 W","about 3.3 K"]],[88,22,20,18,26])
P("Engineering insight: the controller and radio dominate consumption, while the ECG front end adds very little. Duty-cycling roughly doubles run time and limits skin-side warming.")
P("Traceability to Week 1: FR-01 ECG (electrodes, front end); FR-02 and FR-03 PPG and SpO₂ (optical sensor; accuracy unverified); FR-04 signal quality (lead-off detection, firmware still to be written); FR-05 and FR-06 display and alerts (OLED, LED, buzzer); FR-07 power behaviour (button, charger; firmware pending); FR-08 optional wireless (ESP32).")
H("7. Limitations and Next Steps")
P("The analysis excludes drop impact, fatigue, screw preload, print anisotropy and water ingress; no physical prototype has been tested. Before fabrication: (1) give the ESP32 antenna a proper keep-out, since it currently lies over the PCB and near the cell and switch; (2) add a retaining flange to the button cap; (3) add gaskets, sealed electrode seats and an optical window; test dry-electrode ECG signal quality; (4) complete the PCB layout and wiring paths; (5) reduce height, for example with a thinner display; (6) 3D print the shells to check fit.")
H("8. Conclusion")
P("The concept was translated into a 20-part assembly with no geometric interference. Simulation indicates adequate stiffness and strength for the assumed handling loads, while the power and thermal estimates identify battery life, antenna placement and electrode contact as the main design risks for the next iteration.")
H("CAD File Index")
P("VitalMonitor_Assembly.step (full assembly), Base_Shell.step, Lid.step, per-part STL files, model.py (parametric source), fea.py, checks.py and render.py.")
d.save("report/Week2_CAD_Report.docx")
