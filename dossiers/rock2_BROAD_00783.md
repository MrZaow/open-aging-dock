# Tier 1 Primary Audit: Brequinar (`BROAD_00783`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Fit Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective/anti-aging repurposing).
- **Rationale:** Brequinar (`CHEMBL38434`, CAS `96187-53-0`) is a never-approved Phase 2 investigational antineoplastic/immunosuppressive drug whose primary mechanism is picomolar-to-low-nanomolar inhibition of human mitochondrial dihydroorotate dehydrogenase (**DHODH**, `CHEMBL1966`; `Ki = 12 nM`, `IC50 = 3–12 nM`), inducing systemic *de novo* pyrimidine starvation. It has **zero experimental bioactivity evidence against ROCK2** (`CHEMBL2973`, UniProt `O75116`), exhibits **nonlinear saturable elimination** causing accumulation on daily dosing (`PMID:2369734`), and carries severe human dose-limiting toxicities—including **myelosuppression (thrombocytopenia, leukopenia, granulocytopenia), severe desquamative dermatitis, mucositis, GI toxicity, transaminase elevations, and mitochondrial/renal tubular stress** (`PMID:2743343`, `PMID:30663496`, `PMID:39900124`).

---

## 2. Compound Identity, CAS & Commercial Availability
- **Name / ID:** Brequinar (DuP-785, NSC-368390) | `BROAD_00783` | `CHEMBL38434` (Max Phase: `2.0`) | PubChem CID `57030`
- **Verified CAS Number:** `96187-53-0`
- **Canonical SMILES:** `CC1=C(C2=C(C=CC(=C2)F)N=C1C3=CC=C(C=C3)C4=CC=CC=C4F)C(=O)O`
- **Physicochemical Properties:** MW `375.4` Da, `XLogP = 5.6`, `RotatableBondCount = 3`, `QED = 0.4883`
- **Commercial / OTC Availability:** **Not FDA/EMA-approved and not available OTC or as a marketed prescription drug.** Available strictly as a research chemical / investigational agent. Clinical development was repeatedly halted or terminated (`NCT03760666` AML Phase 1/2 terminated; `NCT05166876` COVID-19 + dipyridamole Phase 2 terminated; `NCT04425252` & `NCT04575038` COVID-19 Phase 1/2 completed without regulatory approval).

---

## 3. Target Novelty & Structural Docking Assessment
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **PubMed / Literature Novelty:** Pre-fetched `pubmed_novelty` returned `0` hits; targeted EuropePMC searches (`brequinar` + `ROCK2`) found no biochemical, cellular, or *in vivo* studies demonstrating ROCK2 inhibition by brequinar, nor any ROCK2-mediated anti-aging/longevity validation.
- **In Silico Pose (Unvalidated):** `consensus_kcal = -10.047 kcal/mol` (`conf1 = -10.228`, `conf2 = -9.866`), `max_tanimoto = 0.2338` (structurally dissimilar to known ROCK2 ligands), `11` contacts (`3` polar) involving `ILE98_A, ARG100_A, GLY101_A, ALA102_A, ALA119_A, LYS121_A, GLU170_A, ASP218_A, LEU221_A, ASP232_A`. No MD refinement has been performed (`md_verdict = null`). As a lipophilic 4-quinolinecarboxylic acid (`XLogP = 5.6`), brequinar lacks a canonical kinase hinge-binding pharmacophore.

---

## 4. ChEMBL Pharmacology & Off-Target Liability
- **ChEMBL ROCK2 (`CHEMBL2973`) Activity:** **0 recorded assays** for `CHEMBL38434`.
- **On-Target Liability (`CHEMBL1966`, human mitochondrial DHODH):**
  - `Ki = 12.0 nM` (`CHEMBL1128771`)
  - `IC50 = 3.0 nM` (`CHEMBL1155383`), `6.0–10.0 nM` (`CHEMBL2331175`), `8.0 nM` (`CHEMBL1147753`), `12.0 nM` (`CHEMBL2385048`)
  - Broad-spectrum antiviral/cytostatic activity via pyrimidine depletion (`EC50 = 300 nM` VSV, `460 nM` Influenza A in `CHEMBL2385048`; human cell antiproliferative `IC50 = 3900 nM` in `CHEMBL1130610`).
- **Implication:** Any systemic exposure high enough to test hypothetical ROCK2 off-target binding (predicted tens-of-nanomolar affinity at best, unvalidated) will **completely saturate human DHODH (`3–12 nM`)**, depleting plasma uridine and arresting proliferating host cells (`PMID:30663496`).

---

## 5. Human Pharmacokinetics, Oral Bioavailability & Exposure Margin
- **Route & Oral Bioavailability (`%F`):** Most quantitative human PK data derive from IV Phase I oncology trials (`PMID:2743343`, `PMID:2369734`, `PMID:2306795`). Oral dosing (`0.5–4 mg/kg` in transplant patients and oral outpatient dosing in COVID-19 trials `NCT04425252`/`NCT04575038`) achieves systemic absorption, but absolute human oral `%F` is not standardized on a drug label and displays substantial interpatient variability.
- **Human PK Parameters (`PMID:2743343`, `PMID:2369734`):**
  - Harmonic mean terminal `t1/2 = 8.1 ± 3.6 h` in oncology patients (`13–18 h` reported in transplant cohorts).
  - Low `Vss = 9.0 ± 2.9 L/m2` and low total body clearance `19.2 ± 7.7 mL/min/m2` (renal excretion is a minor route).
  - **Nonlinear Michaelis-Menten Kinetics:** `Vmax = 45 (ug/mL)/h`, `Km = 123 ug` on Day 1, falling to `Vmax = 30 (ug/mL)/h` by Day 5—causing drug accumulation and higher-than-predicted `Cmax`/AUC upon consecutive daily dosing (`PMID:2369734`).
- **Plasma Protein Binding & Unbound `Cmax`:** Highly bound (`>98%` to albumin; unbound fraction `fu < 0.02`). At oncology IV doses (`36–300 mg/m2/day x 5` or `1,200–2,250 mg/m2` q3w), total plasma `Cmax` reaches the `ug/mL` range (`1 ug/mL = 2.66 uM` total -> `~53 nM` unbound at `fu = 0.02`), which already **exceeds hDHODH `IC50` (`3–12 nM`)** and correlates directly with leukopenia and mucositis (`PMID:2369734`). Thus, there is **no safe therapeutic window** for ROCK2 engagement without severe DHODH-driven toxicity.

---

## 6. Clinical Safety Assessment
Brequinar fails Tier 1 clinical safety screening for aging/longevity repurposing due to a narrow therapeutic index and severe mechanism-based toxicities:
1. **Dose-Limiting Myelosuppression (`PMID:2743343`, `PMID:2369734`, `PMID:30663496`):** Grade 3/4 **thrombocytopenia** (platelets `<25 x 10^3/uL`), **leukopenia**, **granulocytopenia**, and anemia driven by prolonged WBC DHODH inhibition and plasma uridine depletion.
2. **Severe Mucocutaneous & GI Toxicity (`PMID:2743343`, `PMID:2369734`, `PMID:2306795`):** Dose-limiting **severe desquamative maculopapular dermatitis / diffuse skin rash** and **moderate-to-severe mucositis/stomatitis**, accompanied by nausea, vomiting, anorexia, diarrhea, and intestinal mucosal atrophy.
3. **Hepatotoxicity & Mitochondrial/Renal Toxicity (`PMID:2743343`, `PMID:39900124`):** Reversible serum transaminase elevations in Phase I patients; in human `RPTEC/TERT1` renal proximal tubular cells, 5-day repeat exposure at `0.3 uM` induced Nrf2, p53, UPR, and inflammatory stress responses, with impaired mitochondrial respiration at 24 h (`PMID:39900124`).
4. **Developmental/Reproductive Hazard:** Potent *de novo* pyrimidine synthesis inhibition via DHODH carries inherent teratogenic/embryotoxic risk, precluding chronic non-oncology preventive use.