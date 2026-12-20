<!-- task_key=pk_cmax_audit:cd38_BROAD_00748 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
BMS-754807 (`CHEMBL575448`; MW `461.51 g/mol`, `max_phase = 2.0`, `oral = False`, `black_box_warning = 0`, `withdrawn_flag = False`) is an investigational ATP-competitive **IGF1R (`IC50 = 2.0 nM`) / insulin receptor / multi-kinase inhibitor** (`AKT1 IC50 = 22 nM`, plus MET/TRKA/TRKB/AURKA/B; `PMID:25748921`, `hERG IC50 > 10,000 nM`) with **no FDA label** (OpenFDA 404). Oral clinical dosing reached **50–200 mg QD** in Phase 1/2 (`NCT00788333`) and **100 mg PO once daily** in Phase 2 (`NCT01225172`). Human oral `%F` is unpublished in retrieved EuropePMC, PubMed, and CT.gov sources.

### Plasma Cmax & Unbound Fraction vs Target Exposure
No quantitative human `Cmax` (`ng/mL`/`nM`), `t1/2`, or `%` PPB (`fu`) values were reported in retrieved PubMed, EuropePMC, or ClinicalTrials.gov records (despite completed PK studies `NCT00569036` and `NCT00898716`). ChEMBL records **zero CD38 activity** (`-10.601 kcal/mol` docking, `STABLE_BINDER`, `1.669 A` RMSD), leaving systemic free exposure relative to unvalidated CD38 undetermined.

### BBB Penetration & Tissue Distribution
High polar surface area (`PSA = 116.13 A^2`, `HBD = 3`, `ALogP = 3.61`) restricts CNS entry: **`[18F]BMS-754807`** rodent microPET demonstrated **poor BBB penetration** (`PMID:28094184`), and systemic dosing in DIPG mice yielded brain tumor levels well below its `0.13 uM` in vitro `IC50` without survival benefit (`PMID:25748921`).

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **7 trials** (**0 aging trials**). Phase 2 **`NCT01225172`** (`N = 77`) was **terminated** ("business objectives"); in the `100 mg QD + letrozole` arm (`n = 52`), posted safety results recorded **5 deaths, 11 SAEs, and 11 AE discontinuations (`21.2%`)**, prominently featuring **impaired glucose tolerance and hyperglycemia** from insulin-receptor inhibition (prompting dedicated metformin interaction study `NCT01525823`). Combination with trametinib was likewise abandoned due to preclinical intolerability (`PMID:36322002`).

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: Clinical **metabolic/hyperglycemic toxicity (`IR` blockade), `21%` AE discontinuations (`NCT01225172` terminated), poor BBB penetration (`PMID:28094184`)**, unpublished human `Cmax`/`%F`/`fu`, and zero CD38 bioactivity preclude repurposing.