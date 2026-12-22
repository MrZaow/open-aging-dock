# Tier 1 Primary Audit: Migoprotafib (`CHEMBL5314471`) vs. ROCK2 (`CHEMBL2973`)

## Executive Verdict & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing).
- **Rationale:** Migoprotafib (`GDC-1971` / `RLY-1971`) is an unapproved, investigational oncology allosteric SHP2 (`PTPN11`) inhibitor (`max_phase = 2.0`, Neoplasms). No experimental ROCK2 (`UniProt:O75116`) inhibition or aging literature exists, whereas human Phase I data (`PMID:39632729`, `PMID:41781328`) document substantial MAPK-pathway toxicities—including 27% drug-related Grade ≥3 AEs, 60% AE-related dose interruptions at the 60 mg QD RP2D, retinopathy, Grade 4 CPK elevation, Grade 3 AKI, cytopenias, and AST elevation—explicitly precluding dosing healthy subjects at therapeutic levels (`PMID:41781328`).

---

## 1. Chemical Identity & Commercial Availability
- **Compound Name / Synonyms:** Migoprotafib (`CHEMBL5314471`, `PubChem CID:139512018`; codes `GDC-1971`, `RLY-1971`, `RG-6433`, `RO-7517834`, `RTX-1084260`).
- **CAS Number:** `2377352-49-1` (verified via PubChem).
- **Physicochemical Profile:** MW `454.5 g/mol`, `XLogP = 2.4`, rotatable bonds `2`, `QED = 0.4753`.
- **Commercial / OTC Availability:** **Not approved and not available OTC.** It is an investigational clinical-stage oncology drug (`NCT04252339`, `NCT05487235`, `NCT05954871`, `NCT04449874`) supplied commercially only as a research-grade reagent.

---

## 2. Target Novelty & Computational Docking Assessment
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, `UniProt:O75116`).
- **PubMed / Literature Novelty:** **0 relevant publications** link migoprotafib (`GDC-1971` / `RLY-1971`) to `ROCK2` inhibition or aging/senescence therapeutics (EuropePMC search returned no mechanistic ROCK2/aging studies; `ROCK` in `PMC11876956` appeared only in author disclosures).
- **Docking & Novelty Metrics:** Strong predicted binding (`consensus_kcal = -10.28 kcal/mol`; `conf1 = -10.803 kcal/mol`; `conf2 = -9.758 kcal/mol`) with `10` contacts and `3` polar interactions (`ALA102_A`, `ALA119_A`, `ARG100_A`, `ASP218_A`, `ASP232_A`, `GLY101_A`, `ILE98_A`, `LEU221_A`, `LYS121_A`, `PHE103_A`) and high structural novelty (`max_tanimoto = 0.186`).
- **MD Validation:** Not yet performed (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`).

---

## 3. ChEMBL Pharmacology & Off-Target Liability
- **Known Mechanism:** Potent, selective, oral allosteric inhibitor of **SHP2 (`PTPN11`)** that stabilizes the auto-inhibited closed conformation and blocks RAS-MAPK (`pERK`) signaling (`PMID:37774359`, `PMID:39632729`, `PMID:43056245`).
- **ChEMBL Bioactivity:** `CHEMBL5314471` has 1 uncurated activity record (`CHEMBL612545`, `Unchecked`, `IC50 < 50.0 nM`, `CHEMBL5728304`) and `max_phase = 2.0` for `Neoplasms`. No experimental `IC50` or `Ki` for `ROCK2` (`CHEMBL2973`) is reported in ChEMBL or PubMed.
- **On-Target (SHP2) Liability:** Any systemic exposure intended to engage ROCK2 will potently inhibit SHP2 (`IC50 < 50 nM`), suppressing physiological RAS-MAPK signaling required for tissue homeostasis, hematopoiesis, cardiac function, and retinal integrity.

---

## 4. Human Oral PK & Exposure vs. Predicted Affinity
- **Bioavailability (`%F`) & Formulation (`PMID:41781328`):** Absolute oral `%F` and human plasma protein binding (`fu`) are not disclosed in published Phase I reports. However, tablet and capsule formulations (`60 mg`) are bioequivalent (`GMR`: `AUC0-inf = 101%`, `Cmax = 103%`). A high-fat meal reduces `Cmax` (`GMR = 42.4% [90% CI: 30.6–58.9]`) with minimal change in `AUC0-inf` (`GMR = 92.2%`).
- **Measured Human `Cmax` & `t1/2` at RP2D (`60 mg QD`, `PMID:41781328`):**
  - **Capsule (`N = 20`):** Geometric mean `Cmax = 559 ng/mL` (`~1.23 uM` total, MW `454.5`), `tmax = 1.08 h`, `t1/2 = 36.2 h`, `AUC0-inf = 8250 h*ng/mL`.
  - **Tablet, fasted (`N = 17`):** Geometric mean `Cmax = 695 ng/mL` (`~1.53 uM` total), `tmax = 1.08 h`, `t1/2 = 29.9 h`, `AUC0-inf = 7950 h*ng/mL` (fed `Cmax = 295 ng/mL`, `~0.65 uM`).
- **PK-PD Interpretation:** Total plasma `Cmax` (`0.65–1.53 uM`) exceeds the nanomolar range (`IC50 < 50 nM` for SHP2 and hypothetical nanomolar ROCK2 affinity from `-10.28 kcal/mol`), but unbound `Cmax` (`fu`) and true ROCK2 `IC50`/`Ki` are unknown. Furthermore, the long elimination `t1/2` (`~30–36 h`) prevents rapid clearance even under intermittent schedules.

---

## 5. Clinical Safety & Toxicology (`PMID:39632729`, `PMID:41781328`)
- **FIH Phase Ia Study (`NCT04252339`, `N = 56`, `10–150 mg QD`, median exposure 43 days, `PMID:39632729`):**
  - **MTD / RP2D:** `MTD = 100 mg QD`; `RP2D = 60 mg QD`.
  - **DLTs:** At `150 mg QD` (`3` patients): Grade 4 diarrhea (`n = 1`), Grade 3 hypoxia (`n = 1`), and concurrent Grade 2 retinopathy / Grade 4 CPK increase / Grade 3 acute kidney injury (`n = 1`); at `75 mg QD`: Grade 3 somnolence (`n = 1`).
  - **AE Burden:** `100%` (`56/56`) had TEAEs; `91%` (`51/56`) had drug-related TEAEs; **`53.6%` (`30/56`) had Grade ≥3 AEs**, and **`27%` (`15/56`) had drug-related Grade ≥3 AEs**. AE-related discontinuation occurred in `13%` (`7/56`).
  - **Frequent AEs (`≥20%`):** Diarrhea (`57%`), peripheral edema (`46%`), dyspnea (`30%`), anemia (`27%`), constipation (`25%`), fatigue (`23%`), AST increased (`21%`, hepatic transaminase signal), and platelet count decreased (`21%`).
  - **RP2D (`60 mg QD`) Tolerability (`PMID:41781328`):** Among `N = 25` FIH patients at `60 mg QD`, **`60%` (`15/25`) required AE-related dose interruptions**, most commonly for Grade ≥3 diarrhea, fatigue, and thrombocytopenia.
  - **Monitored Organ Risks:** Protocol-mandated echocardiography (cardiomyopathy), ophthalmic exams (retinopathy/retinal vein occlusion), and CPK monitoring due to MAPK-inhibition toxicity (`PMID:39632729`), and `PMID:41781328` explicitly notes that healthy volunteers could not safely receive the `60 mg` clinical dose.

**Conclusion:** Rejected for clinical safety (`REJECTED_CLINICAL_SAFETY`).