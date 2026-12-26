## Executive Summary & Verdict

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Classification:** `INTERMITTENT_PULSE_ONLY` (unsuitable for `CHRONIC_DAILY_CANDIDATE`)  
**Target:** Nicotinamide N-methyltransferase (NNMT; `CHEMBL2346486`, `UniProt:P40261`, EC `2.1.1.1`)  
**Candidate:** Nitroxoline (`CHEMBL1454910`, PubChem `CID:19910`, `CAS 4008-48-4`, MW `190.16 g/mol`, XLogP `2.1`, QED `0.5495`, `max_phase = 4.0`)

Nitroxoline is a clinically launched oral urinary antiseptic with **strictly novel** computational binding to NNMT, favorable MD stability (`1.427 Å`), and a known human clinical history. However, it cannot be promoted without experimental validation because: (1) **zero biochemical NNMT inhibition data** exist; (2) oral nitroxoline undergoes **rapid, extensive hepatic phase II glucuronidation/sulfation**, leaving systemic unconjugated parent exposure poorly defined and short-lived; and (3) it potently inhibits **human MetAP2** (`CHEMBL3922`, `IC50 = 55.0 nM`) and acts as a divalent metal chelator (`Zn2+`/`Cu2+`) with antibiotic stewardship liabilities under chronic dosing.

---

## 1. Novelty & Computational Binding Assessment

- **Literature & Database Novelty:** PubMed queries for nitroxoline + NNMT/methyltransferase returned **0 hits**, ChEMBL records **0 bioactivities** for `CHEMBL1454910` against `CHEMBL2346486`, and pre-fetched ClinicalTrials.gov evidence shows **0 trials**. Tanimoto similarity to known NNMT inhibitors is low (`max_tanimoto = 0.1667`).
- **Structure-Based Profile:** Consensus docking score is `-8.623 kcal/mol` (`-8.358` and `-8.887 kcal/mol` across conformers; heuristic $\Delta G$-derived $K_d \approx 478\text{ nM}$ at $298\text{ K}$), forming `13` contacts (`2` polar) with cofactor `SAH301_A` and pocket residues (`LEU164_A`, `ASP167_A`, `ALA168_A`, `ASP197_A`, `ALA198_A`, `SER201_A`, `SER213_A`, `ALA247_A`, `ASN249_A`). MD simulation classifies it as `STABLE_BINDER` (`RMSD = 1.427 Å`, `E_int = -19.74 kcal/mol`).

---

## 2. ChEMBL Pharmacology & Off-Target Liabilities

- **Primary Clinical Indication:** Approved oral antibacterial/urinary antiseptic (`max_phase = 4.0`, marketed in Europe; commercial/prescription availability confirmed under `CAS 4008-48-4`, `PMID:37650911`, `PMID:40719777`, `PMID:42423527`).
- **Potent Host Off-Target (MetAP2):** ChEMBL documents `IC50 = 55.0 nM` against human Methionine aminopeptidase 2 (`CHEMBL3922`) and `IC50 = 15,000 nM` against MetAP1 (`CHEMBL2474`, `PMID:24376907`). Nitroxoline and O-protected derivatives inhibit MetAP2, activate ATF4 via mTORC1, suppress endothelial angiogenesis, and exhibit antiproliferative cytotoxicity in tumor/endothelial cells (`~1.9–10 µM`, `PMID:41912098`, `PMID:40581150`).
- **Additional ChEMBL Bioactivities (`CHEMBL1454910`):**
  - Tyrosyl-DNA phosphodiesterase 1 (`CHEMBL1075138`): `Potency = 398.1 nM`
  - Prelamin-A/C (`CHEMBL1293235`): `Potency = 891.3 nM`
  - HSP90-alpha (`CHEMBL3880`): `AC50 = 996.0 nM`
  - Histone-lysine N-methyltransferase EHMT2 (`CHEMBL6032`): `Potency = 1,000.0 nM`
  - Cathepsin B (`CHEMBL4072`): weak inhibition (`Ki = 39.5–271.8 µM`)
  - MAO-A (`CHEMBL1951`): `AC50 = 30.0 µM`
- **Mechanism Caveat:** As a 5-nitro-8-hydroxyquinoline metallophore (`PMID:40581150`, `PMID:42423527`), broad metal chelation (`Zn2+`, `Cu2+`, `Mg2+`) raises risk of non-specific metalloenzyme interference and false-positive screening hits.

---

## 3. Human Pharmacokinetics & Exposure vs. Predicted Affinity

- **Standard Clinical Dose:** `250 mg` orally three times daily (`750 mg/day` for 7 days in acute uncomplicated UTI) or `200 mg` TID (`PMID:37650911`, `PMID:40719777`).
- **Oral Absorption & First-Pass Metabolism:** Rapid GI absorption (`>80%` absorbed, $T_{\max} \approx 1.5\text{–}2.5\text{ h}$), but **extensive hepatic phase II first-pass conjugation** converts the vast majority into **nitroxoline glucuronide** and **nitroxoline sulfate** followed by rapid renal clearance (~99% of urinary excretion is conjugated; ~1% is unconjugated parent).
- **Cmax vs. Affinity Gap:** Legacy total plasma $C_{\max}$ values (`3.0–5.6 mg/L`, i.e., `~15.8–29.4 µM` total drug + metabolites) overestimate free active parent exposure. Because unconjugated unbound plasma/tissue $C_{\max}$ in liver/adipose is low and transient, achieving sustained systemic free concentrations near NNMT's putative sub-micromolar range without exceeding the **`55.0 nM` MetAP2 `IC50`** is unestablished.

---

## 4. Clinical Safety & Regimen Classification

- **Safety Profile:** `black_box_warning = 0` in ChEMBL. Short-course UTI therapy is well tolerated (<5% adverse events, mostly mild GI upset or rash; ~1.3% discontinuation) with minimal gut microbiome disruption (`PMID:37650911`, `PMID:40719777`).
- **Why `INTERMITTENT_PULSE_ONLY` (Not `CHRONIC_DAILY_CANDIDATE`):**
  1. **Antimicrobial stewardship / AMR:** Chronic daily antibacterial dosing risks selecting resistant flora (`PMID:42423527`).
  2. **Anti-angiogenic & Metal-Chelation Toxicity:** Sustained `MetAP2` inhibition (`55 nM`) and systemic `Zn2+`/`Cu2+` chelation carry chronic vascular, proliferative, and trace-element depletion risks (`PMID:40581150`, `PMID:41912098`).
  3. **Structural Alert:** 5-nitroquinoline moiety warrants confirmation of chronic non-genotoxicity outside short UTI courses.

---

## 5. Required Gating Experiments

1. **Biochemical NNMT (`UniProt:P40261`) `IC50` / `Ki` assay** with and without physiological `Zn2+`/`Cu2+` supplementation (to rule out chelation artifacts) and counter-screen vs. `MetAP2` (`CHEMBL3922`).
2. **Validated LC-MS/MS human/rodent PK** quantifying **unconjugated unbound parent** nitroxoline $C_{\max}$, $t_{1/2}$, and plasma protein binding vs. glucuronide/sulfate conjugates.
3. **Cellular NNMT target engagement** (1-methylnicotinamide reduction and NAD+/SAM preservation) at sub-cytotoxic, MetAP2-sparing concentrations.