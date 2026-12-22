# Primary Scientific Audit: Lifirafenib (`BROAD_02517`) for Soluble Epoxide Hydrolase (`EPHX2`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging regimens)

---

## 1. Candidate & Target Summary
- **Molecule:** Lifirafenib (BGB-283; `CHEMBL4209157`; maleate salt `CHEMBL4298146`; PubChem `CID:89670174`)
- **CAS & Availability:** `1446090-79-4` (free base) / `1446090-77-2` (salt); MW `478.4` g/mol; XLogP `3.7`; QED `0.4175`; 3 rotatable bonds. Investigational Phase 1/2 oncology drug—**not** FDA/EMA-approved, **no** OTC availability (research chemical vendors only).
- **Aging Target:** Soluble epoxide hydrolase (sEH / `EPHX2`, `CHEMBL2409`, `UniProt:P34913`).
- **In Silico Docking:** Consensus score `-13.144 kcal/mol` (`conf1`: `-12.809 kcal/mol`; `conf2`: `-13.479 kcal/mol`), `14` total contacts (`8` polar), engaging `ASP335_A` (the catalytic nucleophile of human sEH, `UniProt:P34913`), `GLN384_A`, `GLY523_A`, `LEU408_A`, `LYS495_A`, `MET339_A`, `MET419_A`, `PHE267_A`, `PHE497_A`, and `SER412_A`. MD validation has not been performed (`md_verdict: null`).

---

## 2. Literature Novelty & ChEMBL Pharmacology
- **PubMed Novelty:** `0` prior publications link lifirafenib (`BGB-283`) to `EPHX2` or sEH inhibition (`pubmed_novelty: []`), and structural similarity to known `CHEMBL2409` ligands is low (`max_tanimoto = 0.1957`).
- **Known Primary Pharmacology & Off-Targets:** Lifirafenib is a potent, reversible ATP-competitive **pan-RAF family kinase (`A-RAF`, `B-RAF`, `C-RAF`, `BRAF V600E`) and `EGFR` inhibitor** (`PMID:26208524`, `PMID:32182156`):
  - `CHEMBL5145` (B-RAF): biochemical `IC50` = `23.0 nM` (`BRAF V600E`) and `53.0 nM` (`CHEMBL4209157` record).
  - Wild-type `EGFR`: `IC50` ≈ `29 nM`; `EGFR T790M/L858R`: `IC50` ≈ `495 nM` (preclinical profiling).
  - `CHEMBL395` (HepG2 cytotoxicity/anti-proliferative assay): `IC50 relative` = `500.0 nM` (`0.5 µM`).
- **Target Conflict:** No experimental `EPHX2` `IC50`/`Ki` exists for lifirafenib. Even if weak/moderate sEH binding occurs, any clinically achieved plasma exposure will potently inhibit wild-type RAF kinases and EGFR in healthy tissues.

---

## 3. Human Pharmacokinetics, Oral Bioavailability & Exposure Gap
- **Clinical Dosing (`PMID:32182156` / `PMC7325368`):** Phase 1 solid-tumor MTD was `40 mg/day` orally; Recommended Phase 2 Dose (RP2D) was `30 mg/day` in 21-day cycles.
- **Human PK (`PMC7325368`):** Rapid oral absorption (`Tmax` median `3 h`); prolonged terminal half-life (`t1/2 = 15–59 h` in 3 evaluable patients, truncated at 72 h); substantial multi-day accumulation (`3.3–6.1×` for `Cmax` and `3.6–7.6×` for `AUC0-9`/`AUC0-24`).
- **PK Data Gaps:** Quantitative human absolute oral bioavailability (`%F`), plasma protein binding (`fu`), and absolute unbound `Cmax` (`nM`) are not reported in the main text of `PMC7325368`. Nevertheless, systemic exposures at `30–40 mg/day` clearly engage RAF/EGFR (`~23–53 nM` biochemical potency) and induce severe dose-limiting systemic toxicities, leaving zero therapeutic window for safe sEH repurposing.

---

## 4. Clinical Safety & Regulatory Assessment
In the first-in-human Phase 1 study (`PMID:32182156` / `PMC7325368`, n=35 escalation; n=96 expansion):
- **Dose-Limiting Toxicities (DLTs):** Reversible **Grade 4 thrombocytopenia** (`n = 5/31` DLT-evaluable patients, peripheral platelet destruction requiring prednisolone or transfusion) and **Grade 3 ALT elevation** (`n = 1/31`, hepatotoxicity/DILI signal).
- **Severe & Serious Adverse Events:** Grade ≥ 3 TEAEs occurred in **74.3%** (`26/35`) of escalation patients and **70.8%** (`68/96`) of expansion patients; **serious TEAEs** occurred in **58.3%** (`56/96`) of expansion patients.
- **Key Grade ≥ 3 & Mechanism-Based Toxicities:** Grade ≥ 3 **hypertension** (`n = 23; 17.6%` overall—directly counteracting the vasoprotective goal of `EPHX2` inhibition), Grade ≥ 3 **fatigue** (`n = 13; 9.9%`), Grade ≥ 3 thrombocytopenia (`14.3%` in escalation), and EGFR-mediated acneiform dermatitis (`42.9%` any grade in escalation).
- **Discontinuations & Trial Status:** `19.8%` (`19/96`) discontinued due to TEAEs and `52%` required dose adjustments in expansion; `70%` at `40 mg/day` required dose interruptions/reductions. Combination Phase 1b trial `NCT03905148` (with mirdametinib) is **TERMINATED** (interim insufficient efficacy).

---

## 5. Conclusion & Regimen Fit
Although lifirafenib shows strong in silico docking to `EPHX2` (`-13.144 kcal/mol`) and novelty (`max_tanimoto = 0.1957`), it is an investigational cytotoxic/targeted oncology pan-RAF and EGFR inhibitor (`IC50 = 23–53 nM` vs `BRAF`, `500 nM` in `HepG2`) with unacceptable human clinical toxicity (`70.8%–74.3%` Grade ≥ 3 TEAEs, `58.3%` serious TEAEs, Grade 4 thrombocytopenia, Grade 3 transaminitis, and `17.6%` Grade ≥ 3 hypertension). Classified as **`REJECTED_CLINICAL_SAFETY`**—do not advance to MD or experimental testing.