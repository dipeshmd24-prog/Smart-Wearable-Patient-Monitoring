from b1 import *
# ---------------- 3
H1("3. Regulatory framework in India and how the device is classified")
H2("3.1 Legal framework")
BL(["**Drugs and Cosmetics Act, 1940** and the **Medical Devices Rules, 2017 (MDR 2017)**, in force since 1 January 2018, regulate the manufacture, import, sale and clinical investigation of medical devices in India. Manufacturing licensing for all risk classes is now mandatory; the last phase, for Class C and D devices not previously notified, began on 1 October 2023.","**CDSCO** (Central Drugs Standard Control Organisation), headed by the Drugs Controller General of India (DCGI), is the Central Licensing Authority. State Licensing Authorities handle Class A and B manufacturing licences; Class C and D manufacturing licences and test licences are issued centrally (CDSCO FAQ on medical devices).","MDR 2017 is organised in Rules and Schedules. Those most relevant here are the First Schedule (risk classification parameters), the Fourth Schedule (documents for licence applications, including the Device Master File and Plant Master File), the Fifth Schedule (quality management system), the Sixth Schedule (major and minor changes) and the Seventh Schedule (clinical investigation and performance evaluation).","Other Indian requirements that touch a connected wearable are the **Digital Personal Data Protection Act, 2023** and the DPDP Rules notified on 13 November 2025 (compliance mandatory after an 18-month transition, until 13 May 2027), CDSCO guidance on medical device software (a draft revision dated 21 October 2025 separates software as a medical device from software in a medical device), and, to be confirmed with the relevant agencies, the radio type approval of the Bluetooth module (WPC) and any BIS requirements for the lithium cell and charger."])
H2("3.2 Risk classification")
P("MDR 2017 divides devices into Class A (low risk), B (low-moderate), C (moderate-high) and D (high). CDSCO publishes lists that assign a class to named device types. The entries below were read from CDSCO's classification notices and are the closest matches for the functions of this device.")
TAB([["CDSCO device type","Intended use (summary)","Class","Relevance to this device"],
["Pulse oximeter","Transcutaneous measurement and display of haemoglobin oxygen saturation (SpO₂)","C","SpO₂ function"],
["Electrocardiograph","Processing of ECG signals from electrodes","B","ECG trace function"],
["Cardiac monitor (including cardiotachometer and rate alarm)","Measures heart rate from an ECG signal, with rate alarm","B","Heart rate and rate alert"],
["Arrhythmia detector and alarm","Signal or alarm when an arrhythmia is detected","C","Applies only if an arrhythmia claim is made (excluded)"],
["Patient physiologic monitoring system","Assembly for continuous assessment of several vital parameters","C","Multi-parameter monitoring concept"],
["Electrocardiograph electrode","ECG electrode","B","Accessory part if supplied separately"]],[50,66,12,46],size=8.5)
P("**Classification decision.** A multi-parameter wearable that measures SpO₂, heart rate and ECG and raises alerts maps to the highest class among its functions, so the proposal is **Class C**. If the manufacturer is unsure, CDSCO offers an online risk classification module for devices not on its list (functional since 27 November 2025). The class should be confirmed with CDSCO before any investment in a licence file.")
H2("3.3 Pathway to a manufacturing licence (Class C)")
TAB([["Step","Requirement","Form or reference","Status for this project"],
["1","Quality management system established and documented","Fifth Schedule of MDR 2017 (aligned with ISO 13485 principles)","Not started"],
["2","Device Master File (design, risk file, verification, labels, IFU) and Plant Master File (site, equipment, processes)","Fourth Schedule documents","Partly: Weeks 1 to 4 supply design, CAD and test ideas"],
["3","Test licence to build and test prototypes","Forms MD-12 (application) and MD-13 (licence), Rule 31; valid 3 years","Needed before any outside testing"],
["4","Performance evidence: bench tests, standards testing, clinical performance data","Standards testing at NABL accredited labs; clinical data as requested by CDSCO","Not started"],
["5","Application for manufacturing licence for sale or distribution","Form MD-7 (Class C), Rule 21; Class D uses MD-8","After steps 1 to 4"],
["6","Inspection of the manufacturing site by CDSCO","Rule 23","After step 5"],
["7","Grant of licence","Form MD-9 (Class C and D), Rule 25; perpetual with a retention fee every five years","After successful inspection"],
["8","Labelling, unique device identification and sale","Rule 44 (labels), Rule 46 (UDI); sale and distribution registration by State Licensing Authority","Prepare during design"]],[12,70,56,36],size=8.5)
P("**Clinical investigation.** MDR 2017 requires prior permission for a clinical investigation (Form MD-22, permission on Form MD-23) for an **investigational device**, meaning one with no predicate or a new intended use. Licensed pulse oximeters, ECG devices and patient monitors exist, so this device would normally follow the predicate route and need clinical performance evidence rather than a full clinical investigation. CDSCO can still ask for data, and any human testing of the prototype needs ethics committee approval and informed consent in accordance with ICMR guidelines.")
P("**Changes after licensing.** The Sixth Schedule divides changes into major (prior approval) and minor (notification). Firmware changes that alter alarm logic or measurement algorithms should be treated as potentially major.")
# ---------------- 4
H1("4. Comparison with FDA (USA) and EU MDR requirements")
P("A product designed for export, or for a global supplier, is built to meet the strictest relevant regulation. The table compares the three regions for this device. Items marked * come from the author's background knowledge and were not re-read from the primary text; they must be confirmed.")
TAB([["Topic","India (CDSCO, MDR 2017)","USA (FDA)","EU (MDR 2017/745)"],
["Basis","Drugs and Cosmetics Act 1940; MDR 2017","Federal Food, Drug and Cosmetic Act; 21 CFR Parts 800 to 898","Regulation (EU) 2017/745"],
["Likely class","Class C (pulse oximeter, patient monitoring system)","Class II: oximeter under 21 CFR 870.2700 (verified); electrocardiograph 870.2340 and cardiac monitor 870.2300*","Class IIb*: Rule 10 raises monitoring of vital parameters whose variation could be an immediate danger to IIb; Rule 11 covers software that monitors physiological processes"],
["Route to market","Manufacturing licence from CDSCO (MD-7, MD-9)","Premarket notification 510(k) with a predicate; establishment registration and device listing*","Conformity assessment by a notified body, CE marking"],
["Quality system","Fifth Schedule QMS, site inspection","Quality Management System Regulation (21 CFR 820), aligned with ISO 13485, effective 2 February 2026*","ISO 13485 certification audited by the notified body"],
["Clinical evidence","Performance data; clinical investigation only if investigational","Performance testing, accuracy data across skin tones expected for oximeters*","Clinical evaluation per Annex XIV and clinical investigation if equivalence not shown"],
["Software and cyber","CDSCO software guidance; DPDP rules for personal data","Cybersecurity requirements for 'cyber devices' (section 524B)*","Annex I requirements for software and IT security"],
["Labelling and UDI","Rule 44 labels, Rule 46 UDI","21 CFR 801, UDI rule 21 CFR 830*","Annex I Chapter III, UDI and EUDAMED registration"],
["Post-market","Licence holder duties, materiovigilance (MvPI), recall","Medical device reporting (21 CFR 803)*","Post-market surveillance, PSUR, vigilance reporting, Person Responsible for Regulatory Compliance"]],[22,50,50,52],size=8)
P("**Implication.** The risk management file, QMS and design documentation built under ISO 13485, ISO 14971, IEC 60601-1 and IEC 62304 are accepted in all three regions, so the engineering work in this report supports any later submission. The clinical performance evidence for SpO₂ across skin tones is the item most likely to need extra investment, because regulators have publicly raised accuracy concerns about pulse oximetry.")
# ---------------- 5
H1("5. Applicable standards and compliance matrix")
P("Standards are the practical way to show that safety and performance requirements are met. The table lists those that apply and how far the Week 1 to 4 work has gone. Status levels: **None** no work yet, **Design input** considered in design, **Partial** partly evidenced, **Planned** a test or document is planned.")
TAB([["Standard","Topic","Why it applies","Status"],
["ISO 13485","Quality management system for medical devices","Basis of MDR 2017 Fifth Schedule, FDA QMSR and EU QMS","None (planned, PI-01)"],
["ISO 14971","Risk management for medical devices","Core method of this report","Partial (this report)"],
["IEC 60601-1","Basic safety and essential performance of medical electrical equipment","Electrical, mechanical, thermal and battery safety","Design input (Weeks 2 and 4 tests)"],
["IEC 60601-1-2","Electromagnetic disturbances","Wireless wearable near phones and hospital equipment","Planned (DM-11)"],
["IEC 60601-1-8","General requirements for alarm systems","Alert priority, sound, signal quality","Design input (DM-06)"],
["IEC 60601-1-11","Home healthcare environment","Wearable used outside hospital","Planned"],
["IEC 60601-2-27 and 60601-2-47","ECG monitoring and ambulatory ECG","ECG performance and alarm requirements","Partial (Week 4 test T4)"],
["ISO 80601-2-61","Pulse oximeter equipment","SpO₂ accuracy, alarms and labelling","Partial (Week 3 Arms analysis, simulated)"],
["IEC 62304","Medical device software life cycle","Firmware and alert logic","None (DM-08)"],
["IEC 62366-1","Usability engineering","Wear, finger contact, alert recognition","None (planned)"],
["IEC 81001-5-1","Health software security life cycle","Bluetooth link, firmware update","None (DM-08)"],
["IEC 62133-2","Lithium cells and batteries safety","500 mAh Li-Po","Design input (DM-01)"],
["ISO 10993-1, -5, -10","Biological evaluation, cytotoxicity, sensitisation","Skin contact for hours to days","None (planned)"],
["IEC 62471","Photobiological safety of lamps","Red and IR LEDs","Planned"],
["IEC 60529","Ingress protection (IP code)","Sweat, splash, cleaning","Design input (IPX4 target)"],
["ISO 15223-1 and ISO 20417","Symbols and information supplied by the manufacturer","Labels, IFU","None (Annex D)"],
["IEC 62353","Recurrent testing and testing after repair","Service and maintenance","Partial (Week 4 plan)"],
["ISO 17664-1","Processing of reusable devices","Cleaning between patients","None (planned)"]],[34,50,56,34],size=8)
P("Standards testing of electrical safety, EMC and wireless is done by accredited laboratories. Results are recorded in the Device Master File.")
# ---------------- 6
H1("6. Compliance gap analysis against the current design")
TAB([["Requirement area","Current status (Weeks 1 to 4)","Gap","Action"],
["Quality system","Project folders and version control, no QMS","No ISO 13485 procedures, no design controls","PI-01 documented design and development plan, document control, records"],
["Intended use and claims","Concept description only","No controlled intended use or claims","Adopt Section 2.2, review all labels and marketing"],
["Risk management","This report, FMEA in Week 3","No full risk file, no production and post-production plan","PI-02 maintain the risk file through the life cycle"],
["Electrical safety","Case design, test limits in Week 4","No leakage, dielectric or creepage verification","Design to IEC 60601-1, test at accredited lab"],
["Battery safety","500 mAh Li-Po, no protection design yet","No protection circuit or abuse test evidence","DM-01, certified cell, transport testing"],
["EMC and radio","ESP32 module with BLE","No EMC test, radio approval not confirmed","DM-11, IEC 60601-1-2 testing, confirm WPC status"],
["Software","Prototype firmware v1.0 and v1.1","No IEC 62304 plan, SOUP list or traceability","DM-08, define software safety class, tests and SBOM"],
["Alarms","Buzzer, LED and display","No alarm priority scheme, latency tail in v1.0","DM-06, verify alarm timing and sound"],
["Performance","Simulated accuracy data","No human performance study, no hypoxia or skin-tone study","Clinical performance study with ethics approval"],
["Usability","Informal view only","No use-related risk analysis or validation","IEC 62366-1 file and summative test"],
["Biocompatibility","Electrode and ABS materials chosen","No ISO 10993 evaluation","Material declarations and tests"],
["Labelling and IFU","None","No label, IFU or UDI plan","Annex D, Rule 44 and 46 compliance"],
["Cybersecurity and privacy","BLE link, no security design","No threat model, no DPDP assessment","DM-08, DM-15, privacy impact assessment"],
["Manufacturing","Prototype assembly only","No process validation, supplier controls or inspection plan","PI-03, PI-04"],
["Service and maintenance","Week 4 guide","Not yet part of a controlled system","PI-05 integrate into QMS"],
["Post-market","None","No complaint handling or vigilance process","Section 12, PI-06"]],[30,46,48,50],size=8)
