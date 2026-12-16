from b2 import *
def shade_cell(tbl,i,j,fill):
    shade(tbl.rows[i].cells[j],fill)
# ---------------- 7
H1("7. Risk management process (ISO 14971 approach) and evaluation criteria")
P("ISO 14971 describes a life-cycle process: plan, identify hazards and hazardous situations, estimate and evaluate risk, control it, evaluate the overall residual risk and then collect production and post-production information. This report follows that order. Risk is the combination of the **probability of occurrence of harm** and the **severity** of that harm.")
STEPS(["**Plan:** scope, responsibilities, criteria, review points (this section).","**Identify:** hazards from the device description, the Week 1 to 4 documents, the Week 3 data and the FMEA ranking (Section 8).","**Estimate and evaluate:** score S and P, locate in the matrix, compare with the acceptance criteria.","**Control:** choose measures in the order of the hierarchy: safe design first, protective measures second, information for safety last (Section 9).","**Verify** that each control is implemented and effective, and check that no new hazard is created (Section 11).","**Evaluate residual risk** of each hazard and overall, including benefit-risk (Section 10).","**Production and post-production:** monitor field data and feed it back (Section 12)."])
H2("7.1 Severity scale")
TAB([["Level","Name","Description of harm"],["1","Negligible","Inconvenience or temporary discomfort, no treatment"],["2","Minor","Reversible injury or irritation, first-aid level treatment"],["3","Serious","Injury or delay requiring medical intervention, no lasting impairment"],["4","Critical","Life-threatening or lasting impairment"],["5","Catastrophic","Death"]],[14,28,132])
H2("7.2 Probability scale")
P("ISO 14971 allows qualitative or semi-quantitative scales. The indicative frequencies below are proposed for a fleet use pattern and would be refined with field data.")
TAB([["Level","Name","Indicative frequency of the harmful event (per device-year)"],["1","Improbable","Less than 1 in 100,000"],["2","Remote","1 in 100,000 to 1 in 10,000"],["3","Occasional","1 in 10,000 to 1 in 1,000"],["4","Probable","1 in 1,000 to 1 in 100"],["5","Frequent","More than 1 in 100"]],[14,28,132])
H2("7.3 Risk acceptability criteria")
t=d.add_table(rows=5,cols=3); t.style="Table Grid"
rows=[("Risk score (S × P)","Level","Decision rule"),("1 to 4","Low","Acceptable. Keep under review."),("5 to 9","Medium","Acceptable only if reduced as far as practicable (ALARP) and the benefit outweighs the risk. Justify in the file."),("10 to 14","High","Not acceptable. Risk controls are required; re-evaluate afterwards."),("15 to 25","Very high","Unacceptable. Redesign. No release.")]
for i,(a,b,c) in enumerate(rows):
    for j,v in enumerate((a,b,c)):
        cell=t.cell(i,j); p=cell.paragraphs[0]; rich(p,v,9); p.paragraph_format.space_after=Pt(1)
        if i==0:
            shade(cell,"DCE6F2"); [setattr(r,"bold",True) for r in p.runs]
        elif j==1: shade(cell,COL[v])
for j,w in enumerate((30,24,120)):
    for c in t.columns[j].cells: c.width=Mm(w)
for g,w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")),(30,24,120)): g.set(qn("w:w"),str(int(w*56.7)))
d.add_paragraph()
P("Severity 4 and 5 hazards are never accepted in the medium band without an explicit benefit-risk justification, and every individual risk is reviewed again when the overall residual risk is judged.")
# ---------------- 8
H1("8. Risk identification and risk matrix before mitigation")
H2("8.1 Sources of hazards")
BL(["**Design and function** (Weeks 1 and 2): battery, electrodes, optical sensor, wireless, display, alerts, case and strap.","**Simulated performance data** (Week 3): PPG error during motion, SpO₂ bias at low saturation and in the skin-tone comparison, alert latency tail, firmware hangs, heating, lead-off nuisance alarms, corrosion and lug cracks.","**Service experience** (Week 4): window film, electrode corrosion, overdue maintenance, calibration drift.","**Use environment:** ward, home, cleaning, charging, shared use, noise, motion, sweat.","**Lessons from similar devices:** wearable monitors are known for battery incidents, optical accuracy limits on different skin types, alarm fatigue and cybersecurity exposure."])
P(f"**Result.** {len(R)} hazards were recorded in ten groups: energy (6), biological (2), performance (6), alarm (2), software (3), power (1), cyber (2), use (3), mechanical (2) and process (2). Each is written as a hazard, a hazardous situation and a harm, with S and P estimated using the scales in Section 7. The full register is in Annex A.")
H2("8.2 Risk matrix before mitigation")
FIG(FG+"m_before.png",165,"Figure 1. Initial risk matrix. Cell numbers are S × P; labels show hazard IDs.")
TAB([["Level","Hazards (initial)"]]+[[k,", ".join(r[0] for r in R if level(r[5]*r[6])==k) or "None"] for k in ("Very high","High","Medium","Low")],[28,146],size=9)
H2("8.3 Reading the matrix")
BL(["**H17 firmware hang (16, very high).** Week 3 simulated testing found 8 of 12 failures were firmware hangs. Loss of monitoring that nobody notices is the worst combination of likely and severe.","**Nine high risks (12):** battery thermal event, skin heating, PPG error in motion, SpO₂ over-reading at low saturation, skin-tone bias, late alerts, battery depletion, wrong wear or contact, and the device being treated as diagnostic.","**Accuracy hazards (H09 to H11)** are central because the device shows numbers that people act on. They cannot be removed by design alone and need clinical evidence and clear labelling.","**Alert hazards (H13 to H16)** matter because a monitor that does not alert in time or is ignored gives false reassurance."])
# ---------------- 9
H1("9. Mitigation strategies, design modifications and process improvements")
H2("9.1 Risk control hierarchy")
P("ISO 14971 requires controls in this order of preference: (1) **inherently safe design**, (2) **protective measures in the device or in manufacturing**, (3) **information for safety** such as labels, warnings and training. Training and labels alone are not accepted as the main control for a severe hazard when a design measure exists.")
H2("9.2 Design modifications")
TAB([["ID","Design modification","Hazards addressed","Regulatory link"],
["DM-01","Battery protection: protection IC for over-charge, over-discharge and short, PTC fuse, cell NTC thermistor with cut-off at 45 °C; cell certified to IEC 62133-2 and UN 38.3","H01","IEC 62133-2, IEC 60601-1"],
["DM-02","Patient-circuit interlock: ECG front end and electrodes isolated and disabled when USB voltage is detected; series protection resistors; charger specification","H02, H06","IEC 60601-1"],
["DM-03","Thermal management: duty-cycled PPG LEDs and OLED dimming, case temperature sensor, throttle at 41 °C, shut-down at 43 °C","H03","IEC 60601-1"],
["DM-04","Motion-adaptive PPG processing using the accelerometer, signal quality index, display of '--' when quality is low, ECG confirmation of rate","H09, H23","ISO 80601-2-61"],
["DM-05","SpO₂ recalibration over 70 to 100 %, balanced skin-tone panel (Fitzpatrick I to VI), conservative alarm margin, motion gating","H10, H11","ISO 80601-2-61"],
["DM-06","Alarm architecture: high-priority alert task independent of BLE, buzzer plus haptic motor plus LED plus display, alarm priority levels, start-up self test, lead-off confirmation delay","H13, H15, H16","IEC 60601-1-8"],
["DM-07","Supervisor: hardware watchdog, independent heartbeat indicator, 'monitoring stopped' alert, crash log","H17","IEC 62304, IEC 60601-1-8"],
["DM-08","Secure software life cycle: IEC 62304 plan, SOUP list, requirements-to-test traceability, static analysis, regression tests, signed firmware, secure boot, rollback, BLE LE Secure Connections, SBOM","H18, H19, H21","IEC 62304, IEC 81001-5-1"],
["DM-09","Fuel gauge with low-battery alarms at 20 % and 10 %, run-time marking, power-saving default","H20","IEC 60601-1-8"],
["DM-10","Enclosure and materials: IPX4 target with gasket, fillets at lug roots, 316L stainless or gold-plated electrodes, hypoallergenic strap, cleanable surfaces","H07, H08, H26, H27","ISO 10993, IEC 60529"],
["DM-11","EMC and ESD design: TVS diodes on electrodes and USB, filtering, layout rules, firmware plausibility checks","H05","IEC 60601-1-2"],
["DM-12","User interface and labelling: intended use and contraindications, wear guidance on screen, larger fonts, warnings against diagnostic use","H06, H12, H23 to H25","IEC 62366-1, ISO 20417"],
["DM-13","Service features: replaceable seal, self test menu, calibration check procedure (Week 4)","H27, H28","IEC 62353"],
["DM-14","Supplier controls: approved vendor list for sensor, cell and PCB, incoming inspection, lot traceability","H29","ISO 13485"],
["DM-15","Privacy by design: no patient identifiers on the device, encrypted storage, erase before service, device ID on screen, consent flow in the companion app","H14, H22","DPDP Act, Rules 2025"]],[14,92,28,40],size=8)
H2("9.3 Process improvements")
TAB([["ID","Process improvement","Purpose"],
["PI-01","Establish an ISO 13485 based QMS with design and development plan, design reviews, document control","Basis for licence, Fifth Schedule"],
["PI-02","Maintain a risk management file with traceability from hazard to control to verification, reviewed at each design change","Continuous ISO 14971 compliance"],
["PI-03","Supplier qualification, incoming inspection and component traceability","H29, battery and sensor quality"],
["PI-04","Manufacturing process validation, end-of-line test (current, ECG, SpO₂, alert) and lot release criteria; control charts with run rules (Week 3 lesson)","Consistent product, catches lot drift"],
["PI-05","Bring the Week 4 maintenance plan into the QMS: controlled procedures, calibrated instruments, service records","H27, H28"],
["PI-06","Complaint handling, adverse event reporting, CAPA and field correction procedures","Post-market control"],
["PI-07","Training and competence records for assemblers, service staff and users","Safe handling, correct use"],
["PI-08","Change control for hardware, firmware and labelling with regulatory impact assessment (major or minor under the Sixth Schedule)","Keeps the licence valid"]],[14,106,54],size=8.5)
H2("9.4 How the changes reduce risk and improve compliance")
BL(["**Removing the cause (design):** DM-02 removes the shock pathway completely instead of relying on a warning. DM-07 and DM-06 make the loss of monitoring and the alert path self-announcing.","**Detecting and limiting (protective measures):** DM-01 and DM-03 stop the battery and the skin from reaching dangerous temperatures; DM-04 prevents a doubtful number from being shown as if it were reliable.","**Informing (last resort):** DM-12 and the IFU explain limits of use. They support, but never replace, the design measures.","**Showing compliance:** each modification gives a clause of a standard to test against, producing the evidence that MDR 2017, the FDA and EU MDR all expect in a technical file.","**Keeping compliance:** PI-01 to PI-08 turn one-time design effort into a managed system, so that changes, supplier variation and field problems are controlled after launch."])
# ---------------- 10
H1("10. Residual risk, risk matrix after mitigation and benefit-risk")
FIG(FG+"m_after.png",165,"Figure 2. Residual risk matrix after the controls in Section 9 are implemented and verified.")
FIG(FG+"bars.png",165,"Figure 3. Number of hazards by level before and after mitigation (left) and the ten highest initial risks (right).")
P(f"After mitigation there are {na['Low']} low and {na['Medium']} medium risks, and none high or very high. The highest residual scores (8) are H10 and H11 (SpO₂ accuracy), H15 (alert latency), H17 (firmware reliability) and H24 (device treated as diagnostic). These hazards have severity 4, so they cannot be reduced to the low band by probability reduction alone without strong evidence.")
H2("10.1 Medium residual risks and their justification")
TAB([["Hazard","Residual","Why the risk cannot be reduced further now","Condition for acceptance"],
["H10, H11 SpO₂ bias","S4 × P2 = 8","Accuracy limits are physical properties of reflective PPG; the true bias is only known from a human study","Hypoxia study across skin tones with Arms within 3 % in all groups; limits stated in IFU"],
["H15 Late alert","S4 × P2 = 8","Software and RTOS timing must be shown on real hardware","99 % of at least 1000 test alerts within 5 s"],
["H17 Firmware hang","S4 × P2 = 8","Field exposure will differ from bench","No hang in 5000 h soak, watchdog recovery verified, field monitoring"],
["H24 Treated as diagnostic","S4 × P2 = 8","Human behaviour is not fully controllable","Usability test shows users understand limits; labels and training in place"],
["Other medium risks (S3 × P2 = 6)","H03, H08, H09, H20, H23, H27, H28, H29","Residual probability is low but not negligible in a fleet","Verified controls, audits and field data trending"]],[34,26,62,52],size=8)
H2("10.2 Overall residual risk and benefit-risk")
P("**Benefits.** A low-cost wearable that gives frequent heart rate, SpO₂ and ECG spot checks with local alerts can help detect deterioration earlier in busy general wards and in home-care settings where continuous bedside monitors are unavailable. It also reduces manual measurement burden and provides trend data.")
P("**Overall evaluation.** With all controls in place, each individual residual risk is in the low or medium band, no severe hazard has an unmitigated pathway and the remaining risks come from accuracy limits that are disclosed and bounded. The benefit is judged to outweigh the residual risk **provided** the intended use stays limited as in Section 2.2 and the V&V evidence in Section 11 confirms every claim. If the hypoxia study, latency test or soak test fail, the device must not be released and the affected risks must be re-evaluated.")
# ---------------- 11
H1("11. Verification and validation plan")
P("Verification shows that the design outputs meet the design inputs; validation shows that the device meets the user needs in the real use setting. Annex B links every hazard to its verification activity.")
TAB([["Activity","Content","Pass criterion","Hazards"],
["Electrical safety and leakage","IEC 60601-1 tests incl. interlock check with USB connected, dielectric, creepage","No leakage or insulation failure; ECG off while charging","H02, H06"],
["Battery and thermal","Abuse tests, charge and discharge, thermal soak, surface temperature in continuous mode","No thermal event; temperature rise within limit (6 K target, 43 °C cap)","H01, H03"],
["EMC, ESD, radio","IEC 60601-1-2 immunity and emissions, BLE coexistence","No unacceptable change in readings or alerts","H05"],
["Software verification","Unit, integration and system tests from IEC 62304 requirements; static analysis; fault injection","All safety requirements traced and passed","H17 to H19"],
["Soak and reliability","5000 h power-saving mode with periodic alerts","No hang or reset","H17"],
["Alarm performance","Timing, audibility, priority, lead-off confirmation delay","99 % of 1000 alerts within 5 s; sound at specified level","H13, H15, H16"],
["ECG performance","Simulator tests, noise and lead-off, IEC 60601-2-47 methods","Rate within ±2 bpm, clean trace","H12, H13"],
["Clinical performance study","Human volunteers, hypoxia study per ISO 80601-2-61, balanced skin tones, rest and activities","SpO₂ Arms 3 % or better in each group; HR within ±5 bpm at rest and walking","H09 to H11"],
["Usability (formative and summative)","Representative users, wear, finger contact, alert recognition, cleaning","No critical use errors; users understand limits","H23 to H25"],
["Biocompatibility","Cytotoxicity, sensitisation, irritation per ISO 10993","Pass","H07"],
["Cleaning validation","Disinfectant compatibility and efficacy of the cleaning protocol","No damage, no residue, no loss of function","H08"],
["Ingress and mechanical","IPX4 spray test, 20 N tug test, drop test","No water entry, no damage","H26, H27"],
["Cybersecurity","Threat model, penetration test, update tests","No critical vulnerability open","H19, H21"],
["Privacy","Privacy impact assessment under the DPDP framework","Controls documented and tested","H14, H22"],
["Supplier and process","Supplier audits, process validation, end-of-line tests","Specification met in 3 consecutive lots","H28, H29"]],[34,64,50,26],size=8)
P("Human studies need ethics committee approval, informed consent, registration of the study where required and adherence to ICMR guidelines and Good Clinical Practice. None of the data in Weeks 1 to 4 comes from human subjects.")
# ---------------- 12
H1("12. Post-market surveillance and vigilance")
BL(["**Complaint handling.** Every complaint is logged, classified (safety, performance, usability) and investigated. Each is checked against the risk file to see if a risk estimate was wrong.","**Adverse events and recall.** Serious adverse events and device-related incidents are reported as required by MDR 2017, including through the **Materiovigilance Programme of India (MvPI)**, and the licence holder is responsible for recall and field corrective actions (Rule 26 duties of manufacturers).","**Trend monitoring.** The statistical tools from Week 3 are applied to field data: control charts for production lots, Kaplan-Meier survival for failures, alert latency percentiles and accuracy audits against reference devices.","**Preventive maintenance data.** The Week 4 service records feed the reliability data: MTBF, repeat fault rate, PM compliance and common failure modes.","**CAPA.** Corrective and preventive actions follow root-cause analysis, change control and effectiveness checks.","**Risk file review.** At least annually and after every serious event, software release or labelling change, the risk file is reviewed and the risk matrix is updated.","**Periodic safety reporting.** Post-market reports are prepared at the intervals required by the regulator and by the markets served."])
# ---------------- 13
H1("13. Regulatory roadmap")
P("The durations are indicative and depend on team size and funding; they are planning assumptions, not regulatory timelines.")
TAB([["Phase","Activities","Deliverables","Indicative duration"],
["0. Strategy","Fix intended use, confirm class with CDSCO, choose markets, form project team","Intended use statement, regulatory strategy","1 month"],
["1. QMS and planning","ISO 13485 based QMS, design and development plan, risk management plan, supplier list","QMS manual, DHF structure, risk plan","3 months"],
["2. Design and risk controls","Implement DM-01 to DM-15, software plan and architecture, usability and alarm design","Design outputs, traceability, updated risk file","6 months"],
["3. Test licence and prototype testing","Apply for test licence MD-12/MD-13, build prototypes, bench, thermal, EMC and safety tests","Test reports","4 months"],
["4. Clinical performance and usability","Ethics approval, hypoxia and accuracy study, summative usability test","Clinical performance report, usability report","6 months"],
["5. Documentation and licence","Compile Device Master File and Plant Master File, apply on MD-7, CDSCO inspection, address queries","Manufacturing licence MD-9","6 to 9 months"],
["6. Launch and surveillance","Label and UDI, training, post-market surveillance, MvPI reporting, periodic review","PMS plan in operation","Ongoing"]],[34,64,48,28],size=8.5)
# ---------------- 14
H1("14. Conclusion, limitations and references")
P("The proposed wearable monitor falls in a regulated, moderate-to-high risk class in India, and the same engineering evidence will be needed for FDA and EU submissions. The risk analysis found one very high and nine high initial risks, mostly connected with reliability of the firmware, alerts, battery and measurement accuracy. The fifteen design modifications and eight process improvements in Section 9 bring all risks into the low and medium bands, and Section 11 specifies the evidence that is still needed. The design is **not yet compliant**: it needs a quality system, standards testing, software lifecycle records, clinical performance data and labelling before any application.")
P("**Limitations.** This is a student desk study. Class assignments were read from CDSCO classification lists and could differ for the final intended use. Items marked with an asterisk for the USA and the EU come from background knowledge and were not verified from primary text. Risk probabilities are judgements based on simulated data. Cost, timeline and study size are indicative. No legal or regulatory advice is given.")
H2("References")
BL(["Ministry of Health and Family Welfare. Medical Devices Rules, 2017 (G.S.R. 78(E)). Government of India.","CDSCO. Medical Devices and Diagnostics FAQs (MDFAQ24). cdsco.gov.in.","CDSCO. Classification of medical devices (anaesthesiology and cardiovascular notices, consolidated list). cdsco.gov.in.","CDSCO. Guidance document on Medical Device Software under MDR 2017 and draft guidance dated 21 October 2025. cdsco.gov.in.","Nishith Desai Associates. Regulatory wrap 2025: medical devices industry in India (summary of CDSCO circulars, DPDP Rules 2025, draft MDR amendments dated 15 December 2025).","Indian Pharmacopoeia Commission. Materiovigilance Programme of India (MvPI). ipc.gov.in.","US FDA. 21 CFR 870.2700, Oximeter; 21 CFR Part 870 Subpart C, Cardiovascular monitoring devices. eCFR.","Regulation (EU) 2017/745 on medical devices, Annex VIII classification rules (Rules 10 and 11). BSI classification summary.","ISO 14971:2019 Application of risk management to medical devices.","ISO 13485:2016 Quality management systems for medical devices.","IEC 60601-1, IEC 60601-1-2, IEC 60601-1-8, IEC 60601-1-11, IEC 60601-2-27, IEC 60601-2-47; ISO 80601-2-61.","IEC 62304, IEC 62366-1, IEC 81001-5-1, IEC 62133-2, IEC 62471, IEC 60529, ISO 10993-1, IEC 62353.","Digital Personal Data Protection Act, 2023 and Digital Personal Data Protection Rules, 2025.","ICMR. National Ethical Guidelines for Biomedical and Health Research Involving Human Participants.","Dipesh Mazumder. Week 1 to Week 4 reports of this internship."],size=9.5)
# ---------------- Annex A (landscape)
landscape()
H1("Annex A: Risk register")
P("S = severity, P = probability, Score = S × P. Levels: Low 1 to 4, Medium 5 to 9, High 10 to 14, Very high 15 to 25. Residual columns show S and P after the controls are implemented and verified.",9)
hdr=["ID","Hazard","Hazardous situation","Possible harm","S","P","Risk","Risk controls","S","P","Residual"]
wd=[11,34,54,28,7,7,17,70,7,7,17]
t=d.add_table(rows=len(R)+1,cols=len(hdr)); t.style="Table Grid"; t.autofit=False
for g,w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")),wd): g.set(qn("w:w"),str(int(w*56.7)))
def fill(row,vals,head=False,levels=None):
    trPr=row._tr.get_or_add_trPr(); trPr.append(OxmlElement("w:cantSplit"))
    if head: trPr.append(OxmlElement("w:tblHeader"))
    for j,v in enumerate(vals):
        c=row.cells[j]; c.width=Mm(wd[j]); p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(0); p.paragraph_format.line_spacing=1.0
        rich(p,str(v),7.5)
        if head: shade(c,"DCE6F2"); [setattr(r,"bold",True) for r in p.runs]
        elif levels and j in levels: shade(c,COL[levels[j]])
fill(t.rows[0],hdr,True)
for i,r in enumerate(R,1):
    s0=r[5]*r[6]; s1=r[8]*r[9]
    fill(t.rows[i],[r[0],f"**{r[2]}**",r[3],r[4],r[5],r[6],f"{s0} {level(s0)}",r[7],r[8],r[9],f"{s1} {level(s1)}"],levels={6:level(s0),10:level(s1)})
# ---------------- Annex B
d.add_paragraph()
H1("Annex B: Traceability matrix (hazard, standard, verification)")
wd2=[11,52,60,62,60]
t=d.add_table(rows=len(R)+1,cols=5); t.style="Table Grid"; t.autofit=False
for g,w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")),wd2): g.set(qn("w:w"),str(int(w*56.7)))
def fill2(row,vals,head=False):
    trPr=row._tr.get_or_add_trPr(); trPr.append(OxmlElement("w:cantSplit"))
    if head: trPr.append(OxmlElement("w:tblHeader"))
    for j,v in enumerate(vals):
        c=row.cells[j]; c.width=Mm(wd2[j]); p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(0); rich(p,str(v),7.5)
        if head: shade(c,"DCE6F2"); [setattr(r,"bold",True) for r in p.runs]
fill2(t.rows[0],["ID","Hazard","Governing standard or rule","Verification or validation","Evidence stored in"],True)
for i,r in enumerate(R,1):
    ev="Test report" if any(k in r[11] for k in("test","Test","study","T2","T6","T8","T9","T11")) else "Review or audit record"
    fill2(t.rows[i],[r[0],r[2],r[10],r[11],ev])
portrait()
H1("Annex C: Technical documentation checklist (Device Master File)")
P("Based on the structure of the Fourth Schedule and common technical file practice. Items must be matched against the current CDSCO list before filing.")
TAB([["Section","Content","Source or status"],
["1. Device description","Intended use, indications, contraindications, user, environment, variants, accessories","Section 2, Week 1 and 2 reports"],
["2. Classification and regulatory strategy","Class rationale, predicate devices, standards list","Sections 3 to 5"],
["3. Design and development file","Plan, input and output, reviews, change history, CAD and BOM","Week 2 CAD, to be controlled under QMS"],
["4. Risk management file","Plan, register, matrices, benefit-risk, review","This report, Annex A"],
["5. Verification and validation","Electrical, EMC, software, alarm, accuracy, usability, biocompatibility, cleaning, ingress reports","Section 11, to be produced"],
["6. Software documentation","Software plan, requirements, architecture, SOUP, tests, anomalies, SBOM","DM-08, to be produced"],
["7. Clinical performance evidence","Protocol, ethics approval, report, literature review","To be produced"],
["8. Manufacturing information","Process flow, validation, supplier list, inspection plan, end-of-line test","PI-03, PI-04"],
["9. Labelling and IFU","Label, IFU, symbols, packaging","Annex D"],
["10. Post-market plan","Complaint handling, vigilance, PMS plan, CAPA","Section 12"],
["11. Service documentation","Troubleshooting guide, maintenance plan, calibration, spare parts","Week 4 report"],
["12. Plant Master File","Site, personnel, equipment, quality system","PI-01"]],[44,86,44],size=8.5)
H1("Annex D: Label and information checklist")
P("Label content must follow Rule 44 of MDR 2017 and the standards listed below. The list shows the information the design intends to provide and must be verified against the actual rule text.")
TAB([["Item","Content for this device"],
["Identification","Device name, model, serial or lot number, manufacturer name and address, licence number, UDI when applicable"],
["Intended use","Short statement from Section 2.2 and 'Not for diagnosis'"],
["Safety symbols","Refer to instructions, applied part (type to be declared), do not use during MRI or defibrillation, battery disposal, IP code"],
["Electrical data","Rated charging input (5 V DC), battery type and capacity, wireless frequency band"],
["Performance statement","Measurement ranges and accuracy, with the statement that SpO₂ and heart rate may be less accurate during motion, cold hands or low perfusion"],
["Use information","How to wear, finger contact for ECG, cleaning and disinfection, charging, storage temperature, battery replacement by service only"],
["Warnings","Do not charge while worn; do not use if the case or battery is damaged; keep away from fire; not a substitute for clinical assessment; accuracy may vary with skin tone"],
["Service information","Maintenance schedule, calibration check, contact for service (Week 4 guide)"],
["End of life","Return or recycle lithium battery and electronics through an authorised recycler"]],[40,134],size=8.5)
d.save("/home/claude/w5/Week5_Regulatory_Compliance_Risk_Assessment.docx"); print("saved")
