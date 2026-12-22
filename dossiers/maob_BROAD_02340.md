# OpenAgingLab Tier 1 Primary Audit: JNJ-38877618 (`BROAD_02340`) vs. Monoamine Oxidase B (MAO-B)

## 1. Executive Verdict & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/MAO-B repurposing).
- **Rationale:** **JNJ-38877618** (**OMO-1**, **DO-1**, `CHEMBL5095255`, CAS `943540-74-7`) is an investigational, orally bioavailable, highly potent **c-MET receptor tyrosine kinase inhibitor** ($K_d \approx 1.2\text{--}1.4\text{ nM}$) and **OCT-2 renal transporter inhibitor** developed for oncology (`NCT03138083`). While docking to **MAO-B** (`CHEMBL2039`, UniProt `P27338`) shows a strong consensus score (`-11.748 kcal/mol`) and structural novelty (`max_tanimoto = 0.2656`), **zero experimental MAO-B activity data** ($IC_{50}$ or $K_i$) exist, and human Phase I oncology data (`PMID:37260332`) reveal a prohibitive toxicity and off-target burden for non-oncology aging indications: **25% (4/16) toxicity-driven discontinuations even at 100–250 mg BID**, **50% (4/8) at 350–400 mg BID**, **11 drug-related SAEs in 7/24 patients**, universal **OCT-2–mediated creatinine elevation**, and **100% saturating systemic c-MET kinase blockade** at micromolar clinical exposure ($C_{\max} \approx 3.67\ \mu\text{M}$).

---

## 2. Compound Identity, CAS & Commercial Availability
| Field | Verified Value |
| :--- | :--- |
| **Candidate Name / Synonyms** | JNJ-38877618, OMO-1, DO-1 |
| **CAS Number** | `943540-74-7` (verified via PubChem CID `57654476`) |
| **ChEMBL / UniProt IDs** | Compound: `CHEMBL5095255` · Target: `CHEMBL2039` / UniProt `P27338` (`AOFB_HUMAN`) |
| **InChIKey** | `KOAWAWHSMVKCON-UHFFFAOYSA-N` |
| **Physicochemical Properties** | MW `374.3` g/mol, XLogP `2.7`, Rotatable Bonds `3`, QED `0.4794` |
| **Commercial / OTC Status** | **Not FDA-approved / Not OTC.** Investigational Phase 1/2 oncology agent; available solely as a laboratory research chemical (e.g., MedChemExpress, Selleckchem). |

---

## 3. Target Novelty & Docking Assessment (MAO-B)
- **PubMed Novelty:** **Novel / Unvalidated.** PubMed queries combining `JNJ-38877618` or `OMO-1` with `MAO-B` / `MAOB` / `monoamine oxidase` return **0 articles**. No biochemical $IC_{50}$ or $K_i$ against human MAO-B (`CHEMBL2039`) has been reported in literature (note: ChEMBL REST API returned HTTP 500 during automated bioactivity query, and PubMed/search data confirm primary pharmacology is strictly c-MET / OCT-2).
- **In Silico Docking (`BROAD_02340`):** Consensus `-11.748 kcal/mol` (`conf1 = -12.327`, `conf2 = -11.17 kcal/mol`), `10` contacts (`3` polar) engaging the catalytic flavin cofactor `FAD600_A` and cavity residues `CYS172_A`, `TYR326_A`, `ILE199_A`, `ILE198_A`, `GLN206_A`, `PHE168_A`, `PHE343_A`, `LEU171_A`, and `ILE316_A`.

---

## 4. Primary Pharmacology, Human PK & Exposure vs. Affinity
- **Primary Target Potency (Major Off-Target for MAO-B):** Potent selective c-MET inhibitor ($K_d \approx 1.2\text{--}1.4\text{ nM}$), achieving near-complete inhibition of tumor phosphorylated MET in paired patient biopsies at `200 mg BID` (`PMID:37260332`), and stromal immune/vascular modulation in mouse 4T1 TNBC models (`PMID:33731699`). Also potently inhibits **OCT-2** (organic cation transporter 2).
- **Human Oral Pharmacokinetics (`PMID:37260332`, `NCT03138083`):**
  - **Oral Bioavailability (`%F`) & Unbound Fraction ($f_u$):** Orally bioavailable with dose-proportional plasma exposure and no accumulation upon repeat dosing; exact absolute human `%F` and plasma $f_u$ are **not reported** in `PMID:37260332`.
  - **Clinical Exposure at RP2D (`250 mg BID`):** Total plasma $C_{\max} = 1372\text{ ng/mL}$ (**$\approx 3.67\ \mu\text{M}$** at MW `374.3`), $\text{AUC}_{0\text{--}8\text{h}} = 5684\text{ h}\cdot\text{ng/mL}$, $t_{1/2} = 2.5\text{--}3\text{ h}$, median $T_{\max} = 5\text{--}7.8\text{ h}$ (reflecting BID dosing 4–5 h apart).
  - **PK/PD Mismatch:** Even assuming high plasma protein binding (e.g., 95–99%, unverified), unbound $C_{\max}$ (~37–180 nM) would exceed c-MET $K_d$ (`1.2–1.4 nM`) by >25–100-fold, causing full systemic c-MET kinase and OCT-2 inhibition whenever plasma levels approach putative sub-micromolar MAO-B affinity. Moreover, the short $t_{1/2}$ (`2.5–3 h`) makes intermittent pulse dosing pharmacodynamically ineffective for reversible MAO-B modulation.

---

## 5. Clinical Trials & Safety / Toxicity Profile
- **Clinical History:**
  - `NCT01964872` (Janssen Cilag, Phase 1 healthy male SAD/MAD, $n=84$, `COMPLETED`): No overt renal injury reported in healthy subjects (`PMID:37260332` discussion).
  - `NCT03138083` (Octimet Oncology, Phase 1/2 in advanced solid tumors, $n=40$, `TERMINATED` for strategic reasons; published in `PMID:37260332`).
- **Human Adverse Events & Discontinuations (`PMID:37260332`):**
  - **Toxicity Discontinuations:** **8 patients** discontinued due to OMO-1–related toxicity—**4/16 (25%)** across lower doses (`100–250 mg BID`) and **4/8 (50%)** at `350–400 mg BID` (deemed intolerable for long-term dosing).
  - **Serious & Common AEs:** **11 drug-related SAEs in 7/24** escalation patients (including nausea SAEs in 3 patients, vomiting SAEs in 2 patients). Most frequent drug-related TEAEs overall ($\ge 20\%$): nausea (`46%`; `57%` at 250 mg BID), fatigue (`42%`), vomiting (`38%`; `43%` at 250 mg BID), increased blood creatinine (`38%`; up to `75%` at 200 mg and `100%` at 400 mg BID), and headache (`21%`).
  - **Organ/Metabolic Signals:** Grade 2 hypersensitivity (retching/tremor), Grade 3 flu-like symptoms, Grade 2 hyperbilirubinemia, and $>1.5\times$ serum Cystatin C elevation in EGFR-TKI combination (`PMID:37260332`). Although monotherapy creatinine rises (+6.6% to +121.5% above baseline) reflect on-target renal OCT-2 blockade rather than overt tubular necrosis (Cystatin C/KIM-1 unchanged in monotherapy), OCT-2 inhibition introduces significant renal drug-drug interaction risks (e.g., metformin, cationic drugs). Additionally, `NCT03138083` restricts potent **aldehyde oxidase (AO)** inhibitors due to AO-mediated metabolism (a pathway that caused clinical nephrotoxicity failure of its predecessor JNJ-38877605).

---

## 6. Conclusion
`REJECTED_CLINICAL_SAFETY`. JNJ-38877618 (`CHEMBL5095255`) is an unapproved oncology c-MET ($K_d \approx 1.2\text{--}1.4\text{ nM}$) and OCT-2 inhibitor with no validated MAO-B ($IC_{50}/K_i$) activity, high rates of GI/systemic toxicity discontinuations (25% at 100–250 mg BID), SAEs, and unavoidable c-MET/OCT-2 off-target pharmacology at clinical exposure ($C_{\max} \approx 3.67\ \mu\text{M}$). Safe, approved MAO-B inhibitors render this oncology kinase scaffold non-viable for aging repurposing.