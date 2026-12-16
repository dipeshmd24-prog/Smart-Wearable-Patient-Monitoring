from lib import *
from risk_data import R,level,COL
import sys
footer_txt="Week 5: Regulatory Compliance and Risk Assessment | Smart Wearable Patient Monitor | Page "
# custom footer text
def footer5():
    f=d.sections[0].footer; p=f.paragraphs[0]; p.alignment=1
    r=p.add_run(footer_txt); r.font.size=Pt(8); r.font.color.rgb=RGBColor(0x77,0x77,0x77)
    r2=p.add_run(); r2.font.size=Pt(8)
    for typ,txt in(("begin",None),(None," PAGE "),("end",None)):
        if typ: e=OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"),typ); r2._r.append(e)
        else: e=OxmlElement("w:instrText"); e.set(qn("xml:space"),"preserve"); e.text=txt; r2._r.append(e)
footer5()
FG="/home/claude/w5/figs/"
nb={k:sum(1 for r in R if level(r[5]*r[6])==k) for k in COL}; na={k:sum(1 for r in R if level(r[8]*r[9])==k) for k in COL}
# ---------------- cover
for _ in range(3): d.add_paragraph()
p=d.add_paragraph(); r=p.add_run("Week 5: Regulatory Compliance and Risk Assessment Analysis"); r.bold=True; r.font.size=Pt(25); r.font.color.rgb=NAVY
p=d.add_paragraph(); r=p.add_run("Smart Wearable Multi-Parameter Patient Monitoring Device (ECG + PPG/SpO₂, ESP32 controller)"); r.font.size=Pt(13)
d.add_paragraph()
TAB([["Prepared by","Dipesh Mazumder"],["Programme","Bachelor of Biomedical Engineering, Aarupadai Veedu Institute of Technology"],["Internship","YuvaIntern, Biomedical Engineering Trainee (01 December 2026 to 12 January 2027)"],["Task","Week 5: Regulatory Compliance and Risk Assessment Analysis"],["Region of analysis","India (CDSCO, Medical Devices Rules, 2017), with comparison to the USA (FDA) and the European Union (MDR)"],["Document status","Version 1.0, 16 December 2026"],["Builds on","Week 1 concept, Week 2 CAD prototype, Week 3 simulated data analysis, Week 4 troubleshooting and maintenance plan"]],[40,134],hdr=False,size=10,bold_first=True)
BOX("Scope note",["This is a student analysis of a **proposed design**, not a submission to any regulator and not legal advice. Regulatory information was read from public sources (CDSCO, the Medical Devices Rules 2017, the US eCFR and the EU MDR text) in December 2026. Regulations and guidance change, so every statement must be checked against the current official text before a real filing. Probabilities in the risk analysis are engineering judgements informed by the **simulated** Week 3 data, not field measurements."])
BREAK()
H1("Contents")
TAB([["Section","Title"],["1","Executive summary"],["2","Device, intended use and essential performance"],["3","Regulatory framework in India and how the device is classified"],["4","Comparison with FDA (USA) and EU MDR requirements"],["5","Applicable standards and compliance matrix"],["6","Compliance gap analysis against the current design"],["7","Risk management process (ISO 14971 approach) and evaluation criteria"],["8","Risk identification, risk matrix before mitigation"],["9","Mitigation strategies, design modifications and process improvements"],["10","Residual risk, risk matrix after mitigation and benefit-risk"],["11","Verification and validation plan"],["12","Post-market surveillance and vigilance"],["13","Regulatory roadmap"],["14","Conclusion, limitations and references"],["Annex A to D","Risk register, traceability matrix, technical documentation checklist, label checklist"]],[28,146])
# ---------------- 1
H1("1. Executive summary")
P("This report assesses whether the wearable monitor designed in Weeks 1 to 4 could be placed on the market, what rules apply, what could go wrong and how the design and the quality system must change to make it acceptably safe.")
BL([f"**Classification.** Under the Medical Devices Rules, 2017 (MDR 2017), CDSCO lists the pulse oximeter, the arrhythmia detector and alarm and the patient physiologic monitoring system as **Class C**, and the electrocardiograph and the cardiac monitor as Class B. A device that combines ECG, SpO₂ and alerts for patient monitoring is therefore proposed as **Class C**, licensed by the Central Licensing Authority (CDSCO) on Form MD-7 (application) and MD-9 (licence), after a QMS inspection. The class follows the intended use statement, so the statement in Section 2 is itself a regulatory decision.",
f"**Risk analysis.** {len(R)} hazards were identified and scored by severity (S) and probability (P). Before mitigation: {nb['Very high']} very high, {nb['High']} high, {nb['Medium']} medium and {nb['Low']} low. The largest risks are firmware hangs, late alerts, SpO₂ over-reading at low saturation, battery thermal events and misuse of the device as a diagnostic tool.",
f"**Mitigation.** Fifteen design modifications (DM-01 to DM-15) and eight process improvements (PI-01 to PI-08) reduce the risks. After mitigation: {na['Very high']} very high, {na['High']} high, {na['Medium']} medium and {na['Low']} low. No risk remains in the high or very high bands, and the remaining medium risks are the ones that depend on clinical performance studies not yet done.",
"**Compliance position.** The design is a good concept prototype but is **not ready for regulatory submission**. Gaps include a design history and risk file, IEC 60601-1 and EMC testing, software lifecycle documents, clinical performance data, usability evidence and an ISO 13485 based quality system. Section 13 gives a phased roadmap.",
"**Conclusion.** The residual risk is acceptable only if the controls are implemented and the verification and validation in Section 11 confirm them. Until then the device stays a research prototype and must not be used on patients."])
# ---------------- 2
H1("2. Device, intended use and essential performance")
H2("2.1 Device description")
P("The device is a wrist-worn unit (50 × 40 × 18 mm, Week 2 CAD) with two back ECG electrodes and a front finger electrode, an AD8232-type ECG front end, a MAX30102 optical sensor for pulse and SpO₂, an ESP32 controller with Bluetooth LE, a 0.96 in OLED display, status LED, buzzer, one button and a 500 mAh Li-Po cell charged through USB-C. Week 3 simulated testing showed 4 h continuous run time, about 6.8 K case warming in continuous mode, PPG error rising with motion and an alert latency tail in firmware v1.0. Week 4 defined troubleshooting and maintenance.")
H2("2.2 Proposed intended use statement")
BOX("Proposed intended use (for classification and labelling)",["The device is intended to be worn on the wrist by adult patients, or placed by trained healthcare staff, for **spot-check and short-term monitoring of heart rate, single-lead ECG trace and arterial oxygen saturation (SpO₂)** in general wards and home-care settings, and to give a local audible, visual and haptic alert when a measured value crosses a set limit.","**Not intended for:** diagnosis of arrhythmia or any other condition, use in intensive or critical care, neonates, use during MRI, defibrillation or electrosurgery, or as the only means of monitoring a patient at risk of sudden deterioration. Clinical decisions must be based on a clinical assessment and approved clinical equipment."],"E8F0FA")
P("**Why this matters.** Regulators classify by intended use and by the claims on the label and in marketing. If the device claimed only general fitness tracking it might fall outside medical device rules, but the Week 1 concept is patient monitoring with alerts, so medical device regulation applies. If an arrhythmia detection claim were added, the evidence needed and the risk class would rise, so that claim is deliberately excluded.")
H2("2.3 Essential performance")
P("Under IEC 60601-1, essential performance is the performance needed to avoid unacceptable risk. For this device it is proposed as: (1) heart rate accuracy within ±5 bpm at rest and walking; (2) SpO₂ accuracy (Arms) of 3 % or better in the 70 to 100 % range, with no under-recognition of low saturation; (3) generation of the local alert within 5 s of a limit being crossed; (4) a clear indication when a value cannot be measured reliably; and (5) a clear indication when monitoring has stopped or the battery is low.")
