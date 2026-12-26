# OpenAgingLab Tier 1 Primary Audit — Falecalcitriol (`BROAD_01747`) vs. 15-PGDH (`CHEMBL1293255`)

## Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable as either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)*
- **Summary Rationale:** Falecalcitriol (26,26,26,27,27,27-hexafluoro-1α,25-dihydroxyvitamin D₃; `CHEMBL2106158`, CAS `83805-11-2`) is a metabolically stabilized, ultra-potent Vitamin D Receptor (VDR) agonist launched solely in Japan (2001) at **0.15–0.9 µg/day** oral doses. It fails clinical repurposing as a direct 15-PGDH inhibitor on **four independent criteria**: (1) **fatal PK/PD disconnect** (human unbound steady-state `Cmax,ss,u = 43.7–305.7 fM` vs. docking-implied `Kd = 47.4 nM`, a **155,000×–1,086,000× shortfall**); (2) **dose-limiting hypercalcemia** (**5.1%** clinical incidence already at `0.15–0.3 µg/day`, precluding escalation toward target-engaging exposures that would require ~46–326 mg/day); (3) **mechanistic antagonism** (potent VDR agonists transcriptionally *up-regulate* `HPGD`/15-PGDH and suppress COX-2 in classic systems, lowering PGE₂—the opposite of aging-target inhibition); and (4) **high-lipophilicity docking-artifact risk** (`ALogP 6.79`, zero catalytic `TYR151`/`SER138` contacts).

---

## 1. Compound & Target Identity (Cross-Checked)

| Attribute | Candidate: Falecalcitriol | Aging Target: Human 15-PGDH |
| :--- | :--- | :--- |
| **Identifiers** | `BROAD_01747` · `CHEMBL2106158` · PubChem CID `5282190` · CAS `83805-11-2` · InChIKey `XPYGGHVSFMUHLH-UUSULHAXSA-N` | `CHEMBL1293255` · UniProt `P15428` (`PGDH_HUMAN`, 266 aa) · Gene `HPGD` |
| **Synonyms / Brands** | ST-630, RO 23-4194, F6-1,25(OH)₂D₃, Fulstan (Sumitomo Pharma/Kissei), Hornel (Taisho) | NAD⁺-dependent 15-hydroxyprostaglandin dehydrogenase type 1 |
| **Formula / MW / Class** | `C27H38F6O3` · `524.59 g/mol` · Hexafluorinated secosteroid VDR agonist | Short-chain dehydrogenase/reductase (SDR); PDB `2GDZ` (1.65 Å, NAD⁺), `8CWL` (2.9 Å) |
| **Physicochem / Drug-likeness** | `ALogP 6.79` · `TPSA 60.69 Å²` · HBD 3 / HBA 3 · RTB 6 · **Ro5 violations: 2** · QED `0.3355` (ChEMBL `0.34`) | ChEMBL contains **783 `IC50` records** (top series 8–12 nM) |
| **Regulatory Status** | **Launched (Japan PMDA only, Apr 4, 2001)** — *Note DB discrepancy: ChEMBL lists `max_phase: 2.0`, `0` mechanism rows.* Not FDA/EMA approved. | Benchmark aging/sarcopenia target: inhibition elevates PGE₂ and rejuvenates aged muscle (`PMID:33303683`) |
| **Novelty vs. Benchmark** | `max_tanimoto = 0.13` vs. known 15-PGDH inhibitors | Reference inhibitor **SW033291** (`CHEMBL4061483`; MW `412.61`, `ALogP 6.18`, `TPSA 61.97 Å²`): `Ki = 0.1 nM` (pChEMBL 10.00), `IC50 = 0.76–2.53 nM` (outlier 56.6 nM) |

*Note on SMILES:* Task SMILES matches canonical `CHEMBL2106158` identically.

---

## 2. Novelty, Literature & ChEMBL Pharmacology Audit

1. **Direct Inhibition Novelty (PubMed / EuropePMC / ChEMBL):**
   - **EuropePMC** (`"falecalcitriol" AND ("15-PGDH" OR "HPGD" OR "prostaglandin dehydrogenase")`): **0 hits**.
   - **PubMed** pre-fetched novelty query: **0 hits**.
   - **ChEMBL** (`CHEMBL2106158` vs. `CHEMBL1293255`): **0 bioactivity records**. Likewise, parent hormone calcitriol (`CHEMBL846`, max phase 4.0) has **0 records** vs. `CHEMBL1293255`.
   - Total curated ChEMBL bioactivity records for falecalcitriol: **6**, all negative broad-panel screens (SARS-CoV-2 Caco-2 `-0.51%` & Vero-E6 `-0.07%` at 10 µM; SARS-CoV-2 3CL-Pro `0.26%` at 20 µM; human HDAC6 `-31.59%` commercial / `4.32%` custom peptide).
   - **ClinicalTrials.gov** (`NCT05680818`, Phase 3 CALIBRATE, `ACTIVE_NOT_RECRUITING`): evaluates investigational calcilytic *encaleret* vs. Standard of Care in ADH1; falecalcitriol appears only as a permitted background active vitamin D option, not as an experimental aging/15-PGDH therapy.
   - *Conclusion on novelty:* Direct biochemical 15-PGDH inhibition by falecalcitriol is **unreported**, but absence of hits reflects mechanistic irrelevance rather than overlooked promise.

2. **Target-Pathway Contradiction (Opposite Pharmacological Direction):**
   - **Desired Aging Mechanism:** Genetic or small-molecule **inhibition** of 15-PGDH elevates local physiological PGE₂ in aged skeletal muscle, improving mitochondrial function, autophagy, muscle mass, and strength while reducing TGF-β and ubiquitin-proteasome catabolism (Palla et al., *Science* 2021, `PMID:33303683`).
   - **Known VDR Agonist Biology:** Active vitamin D₃ (calcitriol, VDR `CHEMBL1977` `IC50 = 1.13 nM`, `EC50 = 8.12 nM`) transcriptionally suppresses inflammatory prostaglandin signaling via a coordinated triad: (i) **up-regulating 15-PGDH (`HPGD`)**, (ii) repressing COX-2, and (iii) down-regulating PG receptors, thereby **lowering PGE₂** in human prostate cancer/epithelial cells (Moreno et al., *Cancer Res* 2005, `PMID:16140963`; review: Krishnan & Feldman, *Endocr Relat Cancer* 2010, `PMID:19926709`). Note tissue dependence: in benign breast MCF-10F cells, calcitriol *reduced* both COX-2 and 15-PGDH (`PMID:22213327`, 2012), underscoring that VDR-driven `HPGD` control is genomic and context-specific rather than direct enzyme blockade.
   - Because falecalcitriol drives sustained, high-potency VDR transactivation via CYP24-generated bioactive `F6-1,23S,25(OH)₃D₃` (`PMID:10426559`, 1999; `PMID:9708607`, 1998; `PMID:34360956`, 2021), its in vivo action on prostaglandin tone is dominated by genomic VDR signaling—fundamentally **conflicting with or confounding** a 15-PGDH-inhibitor aging phenotype.

3. **Structural Docking Audit:**
   - Consensus score `-9.992 kcal/mol` (`conf1 = -10.37`, `conf2 = -9.614 kcal/mol`), `17` total / `4` polar contacts.
   - Contact list: `LEU139, ALA140, MET143, GLN148, ILE190, LEU191, ILE194, ILE210` (hydrophobic pocket) plus `ASN95, GLY184`.
   - **Active-site caveat:** Per UniProt `P15428`, the catalytic proton acceptor is **`TYR151`** (NAD⁺/substrate binding positions: `12, 36, 63, 91, 138, 148, 151, 186`). Only **`GLN148`** overlaps; catalytic **`TYR151`** and **`SER138`** (crucial H-bond anchors for SW033291) are **absent**. With `ALogP 6.79` and a bulky bis-CF₃ isopropyl tail, the −9.99 kcal/mol score carries high **lipophilic/desolvation scoring-bias risk** rather than validated catalytic engagement.

---

## 3. Quantitative Human Pharmacokinetics & Unbound Exposure Math

Data verified from PMDA/KEGG Japanese package insert and Interview Form (Fulstan / Hornel `0.15` & `0.3 µg` oral tablets) plus rat `[³H]`-ADME (`PMID:10426559`).

| PK Parameter | Value (Verified) | Source / Context |
| :--- | :--- | :--- |
| **Approved Oral Doses (JP)** | `0.3 µg` QD (dialysis SHPT); `0.3–0.9 µg` QD (hypoparathyroidism, rickets/osteomalacia) | PMDA/KEGG label |
| **Oral Bioavailability (`%F`)** | **Not publicly reported** in humans | Quantitative data gap; lipid-soluble oral absorption sufficient for sub-µg efficacy |
| **Single-Dose `Cmax` / `Tmax`** | **`4.98 pg/mL` (`9.49 pM`)** / `4.0 h` | Healthy adults (`n = 6`), `0.3 µg` PO |
| **Single-Dose `AUC0-∞` / `t1/2`** | **`248.5 pg·h/mL`** (`Cav,ss = 19.7 pM`) / **`52.7 h`** | Healthy adults (`n = 6`), `0.3 µg` PO |
| **Steady-State `Cmax,ss` (14 d QD)** | **2.3× SD = `11.45 pg/mL` (`21.8 pM`)**; SS by Day 11 | Healthy adults (`n = 6`), `0.3 µg` QD × 14 d *(lower than 1-comp `Rac = 3.69`, consistent with CYP24 auto-induction)* |
| **Hemodialysis PK (`0.3 µg` SD)** | `Cmax = 3.84 pg/mL` (`7.32 pM`), `Tmax = 5.2 h`, `t1/2 = 61.1 h`, `AUC = 237.1 pg·h/mL` | Not cleared by hemodialysis |
| **Serum Protein Binding (`fu`)** | **98.6%** (`1 ng/mL`, `fu = 0.014`) to **99.8%** (`10 ng/mL`, `fu = 0.002`) | In vitro human serum (DBP/albumin); at ~10–22 pg/mL physiological levels, DBP binding favors `fu ≤ 0.002` |
| **Metabolism / First-Pass** | CYP24 (24-hydroxylase, rapidly auto-induced in gut within 4 h) converts drug to bioactive, degradation-resistant **`F6-1,23S,25(OH)₃D₃`** | Rat in vivo/in vitro (`PMID:10426559`) |
| **Excretion** | Predominantly **biliary/fecal**; urinary **3–5%** | `[³H]`-labeled rat, dog, mouse |
| **BBB / CNS Penetration** | **Not measured clinically**; `TPSA 60.69 Å²` is permissive, but `MW 524.6` & `≥99.8%` DBP binding sharply restrict free CNS exposure | Inference flagged |

### Explicit Free-Concentration vs. Potency Calculations (`MW = 524.59 g/mol`)
- **Unit check:** `4.98 pg/mL = 4.98 × 10⁻⁹ g/L ÷ 524.59 g/mol = 9.493 × 10⁻¹² M = 9.49 pM` (total).
- **Docking-implied affinity** at 298.15 K (`ΔG = −9.992 kcal/mol`): `Kd,pred = exp(−9.992 / (0.0019872 × 298.15)) = 47.4 nM`.

| Exposure Scenario | Total `Cmax` | Unbound `Cmax,u` (`fu = 0.002`) | Unbound `Cmax,u` (`fu = 0.014`) | Fold Gap vs. `Kd,pred = 47.4 nM` | Fractional Occupancy at `47.4 nM` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `0.3 µg` SD (healthy) | `9.49 pM` | `19.0 fM` (`1.90e-5 nM`) | `132.9 fM` (`1.33e-4 nM`) | `2.5 × 10⁶×` / `3.6 × 10⁵×` | `4.0e-5%` / `2.8e-4%` |
| **`0.3 µg` QD SS (Day 14)** | **`21.8 pM`** | **`43.7 fM` (`4.37e-5 nM`)** | **`305.7 fM` (`3.06e-4 nM`)** | **`1.09 × 10⁶×` / `1.55 × 10⁵×`** | **`9.2e-5%` / `6.5e-4%`** |
| `0.9 µg` QD SS (max label, 3×) | `65.5 pM` | `131.0 fM` (`1.31e-4 nM`) | `917.0 fM` (`9.17e-4 nM`) | `3.62 × 10⁵×` / `5.17 × 10⁴×` | `2.8e-4%` / `1.9e-3%` |
| *Sensitivity:* total `0.3 µg` SS | `21.8 pM` | — *(ignores binding)* | — | `2,171×` | `0.046%` |

- **Benchmark comparison (`0.3 µg` QD SS, `fu = 0.002`):** vs. SW033291 `Ki = 0.1 nM` → **2,290× shortfall** (`0.044%` occupancy); vs. SW033291 `IC50 = 2.2 nM` → **50,380× shortfall** (`0.0020%` occupancy); vs. a weak `10 µM` off-target hit → `2.3 × 10⁸×` shortfall.
- **Required linear oral dose for `Cmax,ss,u = 47.4 nM`:** **`~325.6 mg/day`** (`fu = 0.002`) or **`~46.5 mg/day`** (`fu = 0.014`) — i.e., **51,700× to 361,800× above the maximum approved `0.9 µg/day` human dose**. No formulation tweak (phytosome/liposomal/sublingual) can bridge a 5–6 order-of-magnitude dose ceiling enforced by on-target VDR calcemic toxicity.

---

## 4. Clinical Safety & Toxicology Matrix

| Safety Domain | Finding / Severity | Evidence Basis |
| :--- | :--- | :--- |
| **On-Target / Dose-Limiting Toxicity** | **SEVERE — Hypercalcemia `5.1%`** in domestic trials at `0.15–0.3 µg/day` (pruritus, irritability; risk of ectopic/vascular calcification & adynamic bone disease). Requires ≥ biweekly serum Ca checks. | PMDA/KEGG label; `PMID:17368185`; `PMID:40299638` |
| **Renal / Mineral Toxicity** | **Renal & ureteral calculi `0.2%` each**; hyperphosphatemia & soft-tissue calcification risk | PMDA/KEGG label; `PMID:9708607` (crossover PTH suppression trial, *n*=25) |
| **Hepatotoxicity / DILI** | **Hepatic dysfunction `0.2%`** (AST/ALT/γ-GTP elevation) and **jaundice** (frequency unknown) listed as serious ADRs | PMDA/KEGG label |
| **hERG / QT / Cardiovascular** | No direct hERG/QT signal reported; **indirect arrhythmia risk** via hypercalcemia (especially with digitalis glycosides) and vascular calcification | Class pharmacology & label warnings |
| **Carcinogenicity / Genotoxicity** | **104-wk F344 rat bioassay (`5–20 ng/kg/d` PO):** elevated **benign adrenal medullary pheochromocytoma** in high-dose females (**`6/55` vs. `2/55` control**). No confirmed human carcinogen signal. | PMDA/KEGG Interview Form |
| **Reproductive / Endocrine** | Rat studies: **decreased corpus luteum count**, placental transfer, **delayed fetal ossification** (maternal hypercalcemia/VDR). Human benefit-risk restriction in pregnancy. | PMDA/KEGG label & Interview Form |
| **DDI / CYP Liabilities** | **CYP24 auto-induction** (`PMID:10426559`); class **CYP3A4** sensitivity; **thiazides** (hypercalcemia), **digitalis** (toxicity/arrhythmia), **Mg-antacids** (hypermagnesemia in CKD) | Label & `PMID:10426559` |
| **Cytotoxicity** | Not directly cytotoxic at 10 µM in Caco-2/Vero-E6 broad screens | `CHEMBL2106158` |

---

## 5. Lab, Generic & Commercial Access

- **Rx / Regulatory:** **Prescription-only in Japan** (`Fulstan` / `Hornel`, `0.15` & `0.3 µg` tablets; **no generics** listed in Japan as of 2026). **NOT OTC**; **NOT approved by FDA or EMA**.
- **NHI Pricing (Japan):** Fulstan `¥124.3` (`0.15 µg`) / `¥185.1` (`0.3 µg`) per tablet; Hornel `¥169.4` (`0.15 µg`) / `¥246.6` (`0.3 µg`) per tablet.
- **Research Reagents (`CAS 83805-11-2`):** Commercially available for in vitro probe use via Sigma-Aldrich/Merck and MedChemExpress (`HY-32342`); store protected from light/heat at low temperature under inert gas.

---

## 6. Final Recommendation & De-Risking Note

**Do NOT advance falecalcitriol** into cellular aging assays, animal sarcopenia studies, or clinical repurposing for 15-PGDH inhibition. The combination of picomolar systemic exposure (`44–306 fM` unbound), a 5.1% baseline hypercalcemia rate forbidding dose escalation, 104-week rat adrenal findings, hepatic dysfunction ADRs, and **opposite VDR-mediated transcriptional regulation of `HPGD`** decisively warrants **`REJECTED_CLINICAL_SAFETY`**. *(Purely academic follow-up, if ever desired: only a cell-free recombinant human 15-PGDH enzymatic assay at 1–10 µM would definitively confirm whether the `-9.992 kcal/mol` pose is a hydrophobic artifact; it would not rescue the drug as a clinical candidate.)*

**Key Verified Citations:** `PMID:33303683` · `PMID:16140963` · `PMID:19926709` · `PMID:22213327` · `PMID:10426559` · `PMID:9708607` · `PMID:17368185` · `PMID:40299638` · `PMID:34360956` · `PMID:15577105` · `NCT05680818` · `CHEMBL2106158` · `CHEMBL1293255` · `CHEMBL4061483` · `CHEMBL846` · `CHEMBL1977` · UniProt `P15428` · PDB `2GDZ` / `8CWL` · PubChem CID `5282190` · CAS `83805-11-2`.