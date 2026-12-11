from part2 import *
H1("6. Calibration, verification and acceptance testing")
P("After every repair, and during every scheduled maintenance visit, the device must pass the tests below. The limits are **proposed acceptance criteria for this design**, taken from the Week 1 to Week 3 requirements (HR within 5 bpm, SpO₂ error within 3 points, alerts within 5 s, case temperature rise below 6 K) and from good practice. Standards for recurrent testing and testing after repair, such as IEC 62353, should be consulted when the device is formalised.")
TAB([["Test","What is checked","Method and equipment","Acceptance criterion"],
["T1","Visual and mechanical","Inspect case, window, electrodes, strap, screws, gasket. 20 N tug on each strap. Damp-cloth ingress check after a repair.","No cracks, gaps, corrosion or loose parts. Strap holds 20 N."],
["T2","Battery and charging","Charge from USB, record voltage and case temperature. Discharge test at 100 mA to 3.3 V.","Full charge 4.20 V ± 0.05 V, capacity at least 80 % of 500 mAh (400 mAh) in service, no case temperature above 40 °C."],
["T3","Current consumption","Bench supply or series meter in each mode.","Continuous 105 ± 15 mA, power-saving 47 ± 10 mA, sleep 9 mA or less (baseline from Week 3 simulated units)."],
["T4","ECG accuracy and lead-off","ECG simulator at 60 and 120 bpm, 1 mV. Remove and restore finger contact.","Heart rate within ±2 bpm, clean trace, lead-off alarm within 3 s of loss and clears on restore."],
["T5","HR and SpO₂ against reference","Healthy volunteer at rest, simultaneous reference oximeter, 10 paired readings after 2 min settling.","HR within ±5 bpm, SpO₂ within ±3 points (normal saturation 95 to 100 %)."],
["T6","Alert paths and latency","Trigger a test alarm 20 times: buzzer, LED, display. Time with a stopwatch or logged timestamps.","All three outputs work, 20 of 20 alerts within 5 s."],
["T7","Display and button","Run the pixel and menu test. Press the button 20 times.","No dead block of pixels, button registers every press."],
["T8","Electrical safety","Insulation and patient leakage checks per the applicable edition of the standard; verify ECG is disabled while USB is connected; check that charger output matches rating.","Leakage within the limits for the declared applied part type; ECG off while charging."],
["T9","Thermal","Run continuous mode 60 min on a wrist model or on a bench; read surface temperature.","Rise 6 K or less; no hot spot."],
["T10","Firmware integrity","Read version and checksum from the service menu.","Matches released version and checksum."],
["T11","Soak test","24 h in power-saving mode with periodic alert triggers and logging.","No reset, no hang, no log errors."]],[12,34,70,58],size=8)
H2("6.1 Calibration routines")
BL(["**ECG channel.** Gain and lead-off thresholds are checked with the simulator at 1 mV, 60 and 120 bpm (T4). Adjust the firmware gain constant only if the error is above ±2 bpm and the hardware is healthy.","**PPG HR and SpO₂.** Compare with a reference oximeter at rest (T5). A simulator can check the electronics but cannot prove clinical SpO₂ accuracy; the true SpO₂ calibration needs a controlled desaturation study and belongs to the manufacturer, so a persistent bias above 3 points means the sensor board is replaced and the unit is sent for recalibration.","**Reference instruments.** The multimeter, simulator and reference oximeter are themselves calibrated every 12 months with traceable certificates, and the date is recorded in the service log.","**Firmware calibration constants** are stored with the device ID. Any change is recorded with the reason, date and technician."])
H2("6.2 Pass, fail and release rules")
P("A device is released only if all tests pass. If one test fails, the technician returns to the master flowchart once. A second failure is escalated to the manufacturer or the unit is retired. Every test result, instrument ID and technician name is recorded in Annex A.")
# ---------- 7
H1("7. Preventive maintenance strategy")
P("Preventive maintenance catches wear before it causes failure. The plan is based on the failure modes in Section 3 and on common sense for a skin-worn device: clean contact surfaces, replace the parts that wear out, test the safety functions on a regular schedule, and keep records.")
H2("7.1 Cleaning and disinfection protocol")
TAB([["Part","Method","Do not"],
["Case and strap (non-porous)","Wipe with 70 % isopropyl alcohol or a hospital-approved low-level disinfectant wipe between patients. Leave wet for the contact time on the label, then let it dry.","Immerse, spray directly, or use bleach on the window or electrodes."],
["Optical window","Gently wipe in one direction with a lint-free swab and 70 % isopropyl, then dry. Check for streaks.","Use acetone, abrasives, rough cloths or sharp tools."],
["Electrodes","Wipe with an alcohol wipe, dry fully. For visible deposits use a lightly moistened swab and then alcohol.","Scrape, polish with abrasive, or leave moisture on the surface."],
["USB-C port and button","Wipe around with a barely damp swab. Clear dust with a soft brush. Allow to dry for 5 minutes before charging.","Charge while wet, spray liquids into the port, or poke with metal."],
["Buzzer holes and light pipe","Brush gently with a soft brush. Wipe the surface.","Blow compressed air at close range, which can damage the buzzer diaphragm."],
["Fabric or textile straps","Replace between patients where cleaning is not possible, or use disposable covers.","Re-use contaminated fabric."]],[40,84,50])
P("**Frequency.** A wipe-down after every patient or at the end of every shift, a detailed clean of the window and electrodes weekly, and a complete clean during every quarterly maintenance. Gloves are worn and hands are washed after cleaning.")
H2("7.2 Maintenance schedule")
TAB([["Interval","Task","By","Reference"],
["Before each use","Visual check: case, strap, window, electrodes; battery level above 30 %; self test passes","User or nurse","Annex C"],
["After each patient","Disinfect exterior and electrodes, dry, check for damage","User","7.1"],
["Weekly","Detailed clean of window and electrodes; strap tug check; charge cycle check; remove debris from the USB port","Technician or trained user","7.1, Annex B"],
["Monthly","Run the service self test (sensor ID, display, buzzer, LED); verify the alert latency on 5 events; check firmware version; ECG lead-off check","Technician","T6, T10"],
["Quarterly (3 months)","Open case, check screws, gasket, connectors, battery condition and swelling; capacity check; electrode resistance; update firmware; comparison with reference oximeter; ECG simulator test","Biomedical engineer","T1 to T7, T10"],
["Every 6 months","Electrical safety checks, thermal test, soak test, review of the service log for repeat faults","Biomedical engineer","T8, T9, T11"],
["Annual","Full verification of all tests, calibration of instruments, strap replacement, review of risk file and spare stock","Biomedical engineer","Section 6"],
["Every 3 months in storage","Charge a stored unit to about 50 % and check for swelling","Store keeper","7.5"],
["After any drop, liquid exposure or fault report","Unscheduled inspection and full acceptance test","Biomedical engineer","Master flowchart"]],[34,92,28,20],size=8.5)
H2("7.3 Component replacement guidelines")
TAB([["Component","Replace when","Typical life or trigger (proposed)","Reason"],
["Li-Po battery","Capacity below 80 % (400 mAh), visible swelling, brownouts or after 18 to 24 months in service","About 300 to 500 charge cycles","Capacity fade, safety"],
["ECG electrodes","Corrosion, pitting, contact resistance 1 Ω or more, or every 12 months","12 months","Signal quality, skin safety"],
["Strap","Cracks, stretching, stains that cannot be removed, or every 6 to 12 months","6 to 12 months","Contact pressure, hygiene"],
["Optical window or base shell","Scratched, hazy or cracked","On condition","PPG accuracy"],
["Gasket and seal","Each time the case is opened, or if flattened or torn","On every opening","Ingress protection"],
["Case screws M2 × 12","Stripped, corroded or after three openings","On condition","Clamping force"],
["Buzzer, LED, display","Failure of the output or weak sound","On condition (display typically 3 years)","Alert integrity"],
["Sensor board and MAX30102","Part ID failure, low IR signal after cleaning, persistent SpO₂ bias","On condition","Accuracy"],
["Main board","Rail short, no boot after reflash, AD8232 failure","On condition","Not repairable at this level"],
["Firmware","Each released version, at quarterly checks","Per release","Safety and latency fixes"]],[34,62,44,34],size=8.5)
H2("7.4 Spare parts, tools and stock levels")
P("For a fleet of 20 devices the following minimum stock is suggested. Stock is reviewed every quarter and after every major repair period.")
TAB([["Spare","Minimum stock","Remark"],["Li-Po 503035 cells (protected)","4","Check date code, store at about 50 % charge"],["Electrode set (2 back, 1 front, seals)","6 sets","Same material as installed"],["Straps and strap pins","10","Keep spare sizes"],["Base shell with window","3","Includes gasket"],["Gaskets and M2 × 12 screws","20","Replace on every opening"],["Sensor boards","2","Matched firmware calibration"],["Main boards (flashed)","2","With approved firmware"],["Displays, buzzers, LED and light pipes","3 each","Common alert parts"],["USB-C cables and 5 V chargers","6","Known-good for testing"]],[70,32,72])
H2("7.5 Storage, transport and disposal")
BL(["Store devices at 15 to 25 °C and low humidity, at around 50 % charge, never in a hot vehicle. Check for swelling every three months.","Transport lithium cells and devices in padded containers, with the power off. Shipping damaged cells needs special handling and carrier approval.","At end of life remove patient data and settings, then deliver the battery to an approved lithium battery recycler and the electronics to e-waste collection. Do not place in general waste."])
H2("7.6 Records, key indicators and training")
P("Each device has an asset record with ID, serial numbers, firmware version, installation date, all maintenance and repairs, and part replacements. The record supports audits and trend analysis. Suggested indicators, reviewed every quarter, are:")
TAB([["Indicator","Definition","Target (proposed)"],["PM compliance","Completed scheduled maintenance divided by planned","95 % or higher"],["First-time fix rate","Faults fixed with one pass through the flowchart","80 % or higher"],["Mean time to repair (MTTR)","Average time from report to return to service","Under 2 hours for on-site repairs"],["Repeat failure rate","Same fault on the same unit within 90 days","Under 5 %"],["Availability","Time in service divided by total time","95 % or higher"],["Alert test pass rate","Alerts within 5 s in monthly checks","100 %"]],[40,86,48])
P("Technicians are trained in lithium cell safety, ESD handling, infection control, the flowcharts and the use of the test equipment, and their competence is recorded. Users are trained in strap fit, skin preparation for ECG, charging and cleaning.")
# ---------- 8
H1("8. Safety hazards and how the plan addresses them")
TAB([["Hazard","How it arises","Possible harm","Controls in this plan"],
["Battery fire, venting or thermal runaway","Aged, deep-discharged, punctured or overcharged cell","Burns, fire, toxic fumes","Section 2 rules, SOP-1 quarantine, SOP-2 voltage checks, capacity test T2, quarterly swelling check, storage at 50 % charge"],
["Electric shock or leakage current via electrodes","Fault in charging path, damaged insulation, moisture","Patient or user shock","ECG disabled while USB is connected, test T8, no charging in use, inspection of seals"],
["Wrong clinical reading (HR, SpO₂)","Dirty window, drifted calibration, corroded electrodes, motion","Missed or delayed treatment, unnecessary alarm","Flowcharts B and C, T4 and T5 against references, cleaning schedule, calibration of instruments, motion advice to users"],
["Missed or late alert","Silent buzzer, blocked holes, firmware v1.0 latency, flat battery","Delay in response to deterioration","Flowchart D, T6, monthly alert test, firmware updates, battery level check before use"],
["Unexpected shutdown or hang","Firmware bug, brownout, flash corruption","Loss of monitoring","Flowchart E, SOP-6, T11 soak test, battery replacement rule, watchdog recommendation"],
["Skin irritation or burn","Corroded electrodes, overheating, hard edges, allergy to materials","Skin damage","Electrode replacement (SOP-4), thermal test T9, biocompatibility review (ISO 10993), strap replacement"],
["Cross-infection","Shared device without disinfection","Hospital-acquired infection","Section 7.1 protocol, disposable covers, strap replacement"],
["ESD damage during service","Handling without protection","Hidden damage and early failure","ESD kit, bags, mat, strap check, handling rules"],
["Chemical exposure and fire from solvents","Isopropyl alcohol vapour and flammability","Irritation, fire","Small quantities, ventilation, no ignition sources, glove use"],
["Failed firmware update","Power loss or wrong image","Unusable device","Charge first, checksum check, download mode recovery in SOP-6"],
["Data privacy","Patient information in logs or memory","Privacy breach","Erase logs and pairing before service or disposal, controlled access to service menu"],
["Mechanical failure","Lug fracture, cracked case, loose strap","Device falls, loss of contact, sharp edge","SOP-7, 20 N tug test, no adhesive repair on lugs, fillet recommendation from Week 2"]],[34,40,32,68],size=8)
P("**Risk control principle.** Where possible the hazard is removed by design (for example disabling ECG while charging), then reduced by protection (alarms, test limits) and last by information and training. Residual risks, such as the limited accuracy of reflective PPG during exercise, are communicated to users. Maintenance cannot substitute for design safety, but it keeps the safety features working over the life of the device.")
# ---------- 9
H1("9. Case scenario: applying the guide to a hypothetical fault")
BOX("Hypothetical case. All values are invented for illustration.",["Device VM-017 has been in use for 14 months on a general ward. The ward reports: (1) 'HR shows -- every few minutes and the lead-off alarm sounds on ECG spot checks'; (2) 'SpO₂ always reads 91 to 92 % while the ward's reference oximeter shows 96 to 97 % on the same patient'. The last preventive maintenance was nine months ago (the plan requires quarterly)."],"E8F0FA")
H2("9.1 Step-by-step diagnosis")
TAB([["Step","Action (flowchart reference)","Observation","Decision"],
["1","Quarantine check (master flowchart)","No swelling, no heat, no odour. Case gap uniform.","Continue, no SOP-1."],
["2","Visual check and log","Window hazy with a thin film (hand-cream residue); back electrode 2 has green deposits; firmware v1.0; lid gasket flattened.","Two faults suspected: PPG path and ECG contact."],
["3","Power check (Flowchart A)","Powers on. Battery 3.92 V at rest.","Not a power fault. Capacity test deferred to Step 8."],
["4","PPG: Flowchart B, part ID","Part ID read returns 0x15.","Sensor and I²C alive, suspect optical path."],
["5","PPG: raw IR level on a finger","18,000 counts, below the firmware minimum of 30,000.","Window film is reducing the signal."],
["6","SOP-3: clean window with isopropyl","IR level rises to 52,000 counts. SpO₂ error against reference changes from -5.0 to -0.8 points at rest. HR within 2 bpm.","PPG repaired. Window film was the cause."],
["7","ECG: Flowchart C, contact resistance","Electrode 2: 14 Ω (limit below 1 Ω). Electrodes 1 and front: 0.5 Ω and 0.6 Ω.","Corroded electrode confirmed."],
["8","SOP-4: replace electrode 2 and seal; SOP-7 gasket","Resistance after repair 0.4 Ω. Simulator at 60 and 120 bpm reads 60 and 120. Lead-off alarm in 2 s on loss of contact.","ECG repaired."],
["9","Capacity test (T2)","410 mAh, which is 82 % of rated.","Within limit but close. Plan battery replacement at the next quarterly visit."],
["10","SOP-6: update firmware v1.0 to v1.1","Checksum matches. Latency over 20 test alerts: 20 of 20 within 5 s (median 2.3 s).","Alert latency risk reduced."],
["11","Acceptance tests T1 to T11, soak test","All pass. 24 h soak with no resets.","Release to service."]],[10,50,76,38],size=8.5)
FIG("case_fig.png",150,"Figure 7. Hypothetical measurements before and after the repair.")
H2("9.2 Root cause and corrective actions")
BL(["**Root cause:** no regular cleaning of the window and electrodes combined with overdue maintenance. Hand-cream and sweat left a film on the window and corroded electrode 2.","**Corrective actions:** weekly cleaning of window and electrodes added to the ward checklist (Annex B); maintenance interval reset to quarterly and the overdue visit recorded as a non-conformance; electrode set moved to the replacement list at 12 months.","**Preventive actions:** brief training for ward staff on cleaning and skin preparation, a note that hand cream should not be used before wearing, and a check of all 20 units for firmware v1.0 and the electrode condition.","**Time and cost (hypothetical):** diagnosis 40 minutes, repair 45 minutes, tests 35 minutes, total about 2 hours; parts: one electrode, one gasket, none other."])
H2("9.3 Lessons")
P("The case shows why measuring before replacing parts saves cost: both faults were in cheap items (a dirty window and one electrode), and a main-board replacement would not have helped. It also shows that reading the service log and visual inspection found most of the answer, and that a comparison against a reference oximeter is needed to detect the bias that a simple self-test would miss.")
# ---------- 10
H1("10. Conclusion, limitations and references")
P("This guide gives a complete method to diagnose and repair the wearable monitor: a master triage flowchart and five detailed flowcharts, seven repair procedures, eleven acceptance tests, a maintenance schedule with cleaning and replacement rules, a hazard analysis and a worked case. The plan concentrates on the failures that are most important for patient safety (inaccurate readings, missing alerts, battery safety) and on the faults that are most frequent in the simulated reliability data (firmware hangs and electrode wear).")
P("**Limitations.** The device is a student design with simulated characterisation data. Component values, test limits, replacement intervals and the spare list are proposed, and must be validated with real hardware, manufacturer datasheets and the applicable standards before use. No clinical accuracy or regulatory compliance is claimed. The case scenario is invented. Repairs at component level, Li-Po cell repair and clinical calibration of SpO₂ are beyond the scope.")
H2("References")
BL(["World Health Organization. Medical equipment maintenance programme overview. WHO Medical device technical series, 2011.","IEC 60601-1. Medical electrical equipment: general requirements for basic safety and essential performance.","IEC 62353. Medical electrical equipment: recurrent test and test after repair of medical electrical equipment.","IEC 60601-2-47. Particular requirements for ambulatory electrocardiographic systems.","ISO 80601-2-61. Particular requirements for basic safety and essential performance of pulse oximeter equipment.","IEC 62133-2. Safety requirements for portable sealed secondary lithium cells and batteries.","ISO 14971. Medical devices: application of risk management to medical devices.","ISO 10993-1. Biological evaluation of medical devices.","IEC 62304. Medical device software: software life cycle processes.","IEC 61340-5-1. Protection of electronic devices from electrostatic phenomena.","Maxim Integrated. MAX30102 high-sensitivity pulse oximeter and heart-rate sensor datasheet.","Analog Devices. AD8232 single-lead heart rate monitor front end datasheet.","Espressif Systems. ESP32-WROOM-32E datasheet and esptool documentation.","Dipesh Mazumder. Week 1 concept report, Week 2 CAD prototype report and Week 3 data analysis report (this internship)."],size=9.5)
# ---------- Annexes
BREAK()
H1("Annex A: Service record form")
TAB([["Field","Entry"],["Device ID / serial number",""],["Date and technician",""],["Reported fault and reporter",""],["Firmware version before / after",""],["Visual findings (case, window, electrodes, strap, gasket)",""],["Battery voltage at rest / capacity (mAh)",""],["Flowchart and SOP used",""],["Measurements (part ID, IR level, contact resistance, rail voltages)",""],["Parts replaced (with lot or serial number)",""],["Tests T1 to T11 (pass or fail, values)",""],["Reference instrument IDs and calibration dates",""],["Root cause",""],["Corrective and preventive action",""],["Time to repair / out-of-service hours",""],["Released to service? Signature and date",""]],[70,104],size=9)
H1("Annex B: Maintenance checklist")
TAB([["Task","Weekly","Monthly","Quarterly","6-monthly","Annual","Done / initials"],
["Clean window and electrodes","X","X","X","X","X",""],["Strap tug test and visual check","X","X","X","X","X",""],["Service self test (sensor ID, display, buzzer, LED)","","X","X","X","X",""],["Alert latency on 5 events","","X","X","X","X",""],["Firmware version check","","X","X","X","X",""],["Open case: screws, gasket, connectors, battery","","","X","X","X",""],["Battery capacity test","","","X","X","X",""],["Electrode contact resistance","","","X","X","X",""],["ECG simulator test and reference oximeter comparison","","","X","X","X",""],["Electrical safety, thermal and soak tests","","","","X","X",""],["Replace strap and electrodes, review battery age","","","","","X",""],["Calibrate test instruments, review log and risk file","","","","","X",""]],[66,14,14,16,16,14,34],size=8.5)
H1("Annex C: Quick reference card")
BOX("STOP conditions: remove from use immediately",["Battery swollen, hot, leaking or smelling of burning. Case cracked at lugs. Liquid inside the case. Any shock or tingling from the device. Do not charge, do not open. Follow SOP-1."],"F8CECC")
TAB([["Fault","First checks (in this order)"],["Dead device","Cable and charger, battery voltage, 3.3 V rail"],["Wrong or missing HR or SpO₂","Strap fit, clean window, part ID 0x15, IR level, compare with reference"],["ECG alarm or flat trace","Electrodes, contact resistance (below 1 Ω), moist skin test, simulator"],["No or late alert","Test tone, holes, LED, I²C 0x3C, firmware version 1.1 or newer"],["Resets and hangs","Boot log reason, battery under load, update firmware, 24 h soak test"],["Always","Disinfect, ESD strap, one change at a time, retest, record"]],[50,124])
d.save("/home/claude/w4/Week4_Troubleshooting_Maintenance_Guide.docx")
print("saved")
