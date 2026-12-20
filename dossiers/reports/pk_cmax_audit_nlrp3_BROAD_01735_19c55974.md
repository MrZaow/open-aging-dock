<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01735 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Vactosertib (`CHEMBL3260567`, `EW-7197`, `TEW-7197`; MW `399.43 g/mol`, `max_phase = 2.0`, `oral = False`, `black_box_warning = 0`, `withdrawn_flag = False`) is an investigational oral **TGFBR1/ALK5 (`IC50 = 3.7–10 nM`, `Ki = 6.3 nM`) and ACVR1B/ALK4 (`IC50 = 10 nM`) inhibitor** (`hERG IC50 = 31,040 nM`; OpenFDA 404). Phase 1/2 oncology trials administer **200 mg BID MTD** (`NCT03143985`; `PMID:39191755` / `PMC11350185`) or **200–300 mg BID** (`NCT03724851`; `PMID:42481476` / `PMC13503731`) strictly on an **intermittent 5-days-on / 2-days-off pulse schedule**. Quantitative human oral `%F` is unpublished in retrieved sources.

### Plasma Cmax & Unbound Fraction vs Target Exposure
In `NCT03724851` (`PMC13503731`, `200–300 mg BID`), oral absorption was rapid (`Tmax = 0.8–3.7 h`), achieving Day 1 **`Cmax = 1,801.4–3,906.7 ng/mL`** (**`4.51–9.78 uM` total**) with a very short terminal **`t1/2 = 2.0–3.3 h`** and less-than-dose-proportional exposure by Day 5 (`C1D5`). Quantitative human `%` plasma protein binding (`fu`) is not tabulated in retrieved publications, preventing exact `Cmax,u` calculation. High micromolar total peaks are transient and rapidly wash out over the `2.0–3.3 h` half-life and 2-day off-cycle; ChEMBL shows **zero direct NLRP3 bioactivity** (`-9.828 kcal/mol` docking, `STABLE_BINDER`, `2.251 A` RMSD), with NLRP3 effects restricted to indirect TGF-beta/Smad signaling.

### BBB Penetration & Tissue Distribution
With `PSA = 83.79 A^2` (`HBD = 2`, `ALogP = 4.24`), no human CSF or brain PK data are published in retrieved EuropePMC, PubMed, or PMC records.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **21 trials** (**2 fibrotic/marrow queries**, 0 aging). In `NCT03724851` + pembrolizumab (`n = 120`; `PMC13503731`), `88.3%` had TEAEs (`37.5%` Grade >=3, `10.8%` AE discontinuations, `1` fatal TRAE). In `NCT03143985` + pomalidomide (`n = 20`; `PMC11350185`), `1` patient (`5%`) had a **Grade 4 hepatotoxicity DLT**, alongside Grade 4 neutropenia (`20%`), elevated lipase (`5%`), and bilirubin (`5%`); `+imatinib` (`PMID:38363333`) yielded Grade 3–4 neutropenia (`22.2%`) and anemia (`18.5%`). Continuous daily dosing is avoided via the mandatory `5/2` holiday.

### Final PK Verdict
**`PK_PULSE_ONLY`**: High `4.51–9.78 uM` total `Cmax` is strictly transient due to a short **`t1/2 = 2.0–3.3 h`** and mandatory **5-on/2-off intermittent dosing**, compounded by unpublished `%F`/`fu`/`BBB`, zero direct NLRP3 bioactivity, and Grade 4 hepatic/hematologic caveats that preclude continuous chronic aging use.