# Tier 1 Primary Audit: PAZINACLONE (CHEMBL2107504) on ROCK2 (CHEMBL2973)

## Executive Summary & Regimen Classification
- **Verdict / Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for chronic daily or intermittent pulse aging/ROCK2 repurposing).
- **Primary Rationale:** Although pazinaclone shows 100% literature novelty against **ROCK2** (`UniProt:O75116`, `CHEMBL2973`) with strong consensus docking (`-10.113 kcal/mol`), it is a **discontinued Phase 2/3 cyclopyrrolone anxiolytic** with sub-nanomolar potency at central **GABA_A benzodiazepine sites** (`IC50 ~ 0.38 nM` vs `[3H]diazepam`), dose-limiting human sedation and psychomotor/memory impairment at `2–8 mg` (`PMID:8619007`, `PMID:11224325`), cross-dependence liability (`PMID:8938820`), extensive first-pass metabolism, and **zero experimental ROCK2 validation** (missing the canonical `MET172` hinge H-bond).

---

## 1. Identity, CAS & Commercial Availability
- **Compound:** Pazinaclone (`DN-2327`, `A 77000`, `CHEMBL2107504`, PubChem `CID:59743`).
- **CAS Numbers:** `103255-66-9` (racemate); `147724-30-9` ((R)-enantiomer).
- **Physicochemical Profile:** Formula `C25H25ClN4O4`, `MW = 480.95 Da` (`ChEMBL`; PubChem `478.9 Da`), `ALogP = 3.11` (`XLogP = 2.8`), `PSA = 84.86 Å²`, `HBD = 0`, `HBA = 6`, `RotBonds = 3`, `QED = 0.6275`. *(Note: the task input SMILES `O=C(CC1C2C=CC=CC2C(=O)N1...)` depicts a non-aromatic C2–C7 ring junction relative to canonical isoindolin-1-one `C4=CC=CC=C4` in PubChem `CID:59743`; verify stereochemistry and protonation before any further modeling.)*
- **Regulatory & Commercial/OTC Status:** **Not approved** (FDA/EMA/PMDA) and **not available OTC**; clinical development was discontinued ~2000 (`PMID:15926867`, `0` trials on ClinicalTrials.gov). Supplied exclusively as a research chemical / analytical standard (e.g., Sigma-Aldrich, TargetMol, Cymit Química).

---

## 2. Novelty & Structural Plausibility Against ROCK2
- **Literature & Assay Novelty:** `0` ChEMBL bioactivity records (`chembl_total_nM_records = 0`), `0` ChEMBL mechanism/indication links for `CHEMBL2107504`, and `0` PubMed hits linking pazinaclone to `ROCK2` or aging/senescence (`max_tanimoto = 0.1633`).
- **Docking Analysis (`UniProt:O75116`):** Consensus score `-10.113 kcal/mol` (`conf1 = -10.209`, `conf2 = -10.017`), `13` contacts (`3` polar). Contacts map to the ROCK2 **P-loop** (`ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`), hydrophobic subpocket (`LEU123_A`), and **DFG/activation loop** (`ASP218_A`, `LEU221_A`, `ALA231_A`, `ASP232_A`).
- **Critical Structural Caveat:** Canonical ATP-competitive ROCK2 inhibitors anchor via hydrogen bonding to the kinase **hinge** (`MET172` / `GLU170` in `UniProt:O75116`). `MET172` is **absent** from the reported contacts, pazinaclone has `0` H-bond donors (`HBD = 0`), and MD validation is missing (`md_verdict = null`).

---

## 3. Pharmacology, Human PK & Unbound Exposure vs. Affinity
- **Known Targets:** High-affinity **GABA_A receptor benzodiazepine-site partial agonist** (`IC50 ~ 0.38 nM` displacing `[3H]diazepam` in rat cortex; active `(S)`-enantiomer and active metabolite `M-II`; `PMID:12959315`). Also suppresses forskolin-stimulated cAMP via **GABA_B receptor** association in rat brain (`PMID:7911433`, `PMID:9482272`).
- **Absorption & First-Pass Metabolism:** Undergoes extensive stereoselective hepatic first-pass metabolism (`PMID:7902240`, `PMID:7742808`). Oral bioavailability (`%F`) is `<1%` in rats, `10%` in monkeys, and `34%` total radioactivity in dogs—where parent oral `%F` is only **`6.0%` for `(S)`-pazinaclone and `1.2%` for `(R)`-pazinaclone** (`PMID:7902240`). In humans, `0%` unchanged parent is recovered in urine; elimination proceeds via dioxolane hydrolysis (`M-I`), reduction to active `M-II` (excreted as glucuronides), and piperidine hydroxylation (`PMID:12959315`, `PMID:7913625`).
- **Human Plasma Cmax/Exposure (`PMID:12959315`):** At oral **4 mg and 8 mg single and twice-daily (bid)** doses in healthy subjects, kinetics are linear with `t1/2 ~ 10.5 h`. At **8 mg bid** steady state:
  - `(S)`-pazinaclone total `AUC = 127 ng·mL⁻¹·h`, unbound `AUC_u = 5.71 ng·mL⁻¹·h` (`fu ~ 4.5%`).
  - `(R)`-pazinaclone total `AUC = 69 ng·mL⁻¹·h`, unbound `AUC_u = 5.73 ng·mL⁻¹·h` (`fu ~ 8.3%`).
  - Across a 12 h interval, active `(S)`-pazinaclone average unbound concentration is **`C_avg,u ~ 0.48 ng/mL` (~1.0 nM)** (total `C_avg ~ 22 nM`), with peak unbound `Cmax,u` estimated at `~2–3 nM`.
- **Target Coverage Mismatch:** Unbound human plasma exposure at `8 mg bid` (`~1–3 nM`) saturates high-affinity CNS `GABA_A` sites (`IC50 ~ 0.38 nM`) while any unverified off-target ROCK2 activity would face a massive safety/selectivity barrier in the CNS.

---

## 4. Clinical Safety & Disqualification for Aging Repurposing
- **Human CNS & Psychomotor Toxicity:** Double-blind volunteer trials demonstrate dose-dependent sedation and cognitive/psychomotor impairment at single `2–8 mg` doses (`PMID:8619007`, `PMID:11224325`). Even `2 mg` significantly increased visual vigilance errors (`1.5–3.5 h`), and `3 mg` impaired letter cancellation and Sternberg memory-scanning reaction times (`PMID:8619007`); `2–8 mg` produced sedation and performance deficits comparable to or exceeding `0.25–1.0 mg` alprazolam (`PMID:11224325`).
- **Dependence & Enantioselective Toxicity:** Generalizes with diazepam (`ED50 = 0.30 mg/kg`) and pentobarbital (`PMID:7831420`) and exhibits cross-physical dependence with barbital in rats (`PMID:8938820`). Four-week toxicokinetics (`PMID:8821511`) show `(R)`-enantiomer-driven toxicity (dog non-toxic dose `4 mg/kg/d` for R vs `10 mg/kg/d` for S; rat `500 mg/kg/d` for R vs `>=3000 mg/kg/d` for S).
- **Conclusion:** **Disqualified (`REJECTED_CLINICAL_SAFETY`)**. Discontinued investigational `GABA_A` sedative-anxiolytic posing severe fall, cognitive impairment, sedation, and dependence risks in older adults, with high first-pass loss and no experimental ROCK2 activity.