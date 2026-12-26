<!-- task_key=pk_cmax_audit:hsd11b1_OTCC_5283906 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: 3-Oxolithocholic Acid (`hsd11b1_OTCC_5283906`)

## 1. Compound Identity & Regulatory Status
- **Name / Synonyms**: 3-Oxolithocholic acid / Dehydrolithocholic acid / 3-oxoLCA (`OTCC_5283906`)
- **Identifiers**: PubChem CID `5283906` | CAS `1553-56-6` | ChEMBL `CHEMBL410893` | InChIKey `KIQFUORWRVZTHT-OPTMKGCMSA-N`
- **SMILES**: `C[C@H](CCC(=O)O)[C@H]1CC[C@H]2[C@@H]3CC[C@@H]4CC(=O)CC[C@]4(C)[C@H]3CC[C@]12C`
- **Physicochemical Profile**: Formula `C24H38O3`; MW `374.6` g/mol (`374.57` in ChEMBL); XLogP `5.8` (ALogP `5.72`, 1 Ro5 violation); TPSA `54.4 Å²`; HBD `1`; HBA `3`; Rotatable Bonds `4`.
- **Target & Computational Prior**: `11-beta-hydroxysteroid dehydrogenase 1 (11β-HSD1)` (`hsd11b1`); consensus docking `-10.699 kcal/mol` (`STABLE_BINDER`); labeled phase `OTC/Nutra`.
- **Regulatory / OTC Status**: **No FDA or EMA label exists.** Despite the `OTC/Nutra` tag, 3-oxolithocholic acid is an **endogenous gut microbiota-derived secondary bile acid** (and hepatic CYP3A4 oxidation metabolite of lithocholic acid), not an approved pharmaceutical or standardized human OTC supplement.

---

## 2. Human Dosing, Oral Bioavailability (%F), Plasma Cmax, and BBB Penetration

| PK Parameter | Observed Human Evidence | Notes / Source |
| :--- | :--- | :--- |
| **Typical Human Oral / OTC Dose** | **Not established** (no approved or standardized human regimen) | Zero human interventional dosing studies identified (`clinical_trials_count = 0`). |
| **Oral Bioavailability (`%F`)** | **Unknown / Uncharacterized in humans** | Hydrophobic monohydroxy/oxo bile acids undergo avid hepatic first-pass extraction, conjugation, and sulfation; no human SAD/MAD `%F` data exist. |
| **Protein Binding (`fu`)** | **Not quantified for 3-oxoLCA** (expected very low `fu` given `XLogP 5.8`) | LCA-class bile acids bind extensively to serum albumin/lipoproteins. |
| **Human Peak Plasma `Cmax` (Total & Unbound)** | **Exogenous `Cmax`: Not established.** Endogenous serum/plasma: **trace / low-nanomolar total** (unbound expected **sub-nanomolar**) | LC-MS/MS human bile acid profiling detects endogenous 3-oxoLCA/dehydrolithocholic acid only at trace/low-nM baseline levels (`PMID:41373683`, metabolomic literature). |
| **Half-Life (`t1/2`)** | **Not established in humans** | No exogenous human PK time-course data. |
| **BBB / CSF Penetration** | **Human BBB penetration unknown**; detected in rat CSF after ischemia | Although `TPSA 54.4 Å²` and `MW 374.6` favor passive permeability, in rat cerebral ischemia-reperfusion (`PMID:37477767`), elevated CSF/neuronal 3-oxoLCA via ASBT promoted neuronal death. |

---

## 3. Target Potency (`11β-HSD1`) vs. Human Exposure & ClinicalTrials.gov Check

- **Experimental `11β-HSD1` Potency**: **No experimental IC50/Ki data** exist for 3-oxolithocholic acid against human 11β-HSD1 in ChEMBL (`CHEMBL410893`) or PubMed. Mechanistically, human 11β-HSD1 reduces the C7-regioisomer **7-oxolithocholic acid (7-oxoLCA)** to CDCA/UDCA (`PMID:21453287`), and 7-oxoLCA/CDCA competitively inhibit glucocorticoid interconversion (`PMID:21453287`), making `GUDCA/G7oxoLCA` a validated human blood biomarker of pharmacological 11β-HSD1 inhibition (`PMID:37740611`). However, C3-oxidized 3-oxoLCA lacks confirmed potent (low-nM) 11β-HSD1 inhibition.
- **Unbound `Cmax` vs. Potency Gap**: Because exogenous oral PK is unvalidated and endogenous circulating 3-oxoLCA is confined to **trace/low-nM total (sub-nM unbound)** concentrations, systemic unbound exposure is orders of magnitude below typical micromolar bile acid enzyme inhibition thresholds—and well below its own **potent off-target human TGR5 (GPBAR1) agonism (`EC50 = 270.0 nM`, efficacy `106.0%` vs. LCA, `PMID:18307294`)** and **VDR modulation (`PMID:16480267`, `PMID:28610979`)**.
- **ClinicalTrials.gov Audit**:
  - Direct query (`3-oxolithocholic OR 3-oxoLCA OR dehydrolithocholic OR 3-ketolithocholic`): **0 trials** (matches pre-fetched `clinical_trials_count: 0`).
  - No aging, frailty, sarcopenia, or Alzheimer's trials investigate 3-oxoLCA or bile acid 11β-HSD1 inhibitors.

---

## 4. Safety Liabilities Precluding Dose Escalation
Even if oral formulation attempted to force micromolar systemic exposure, 3-oxoLCA carries substantial class and compound-specific risks for chronic aging use:
1. **Cholestatic / Hepatotoxic Risk**: Secondary lithocholic acid species are classic cholestatic hepatotoxins (`PMID:42395639`, `PMID:41373683`).
2. **Adaptive Immune Suppression**: Exogenous 3-oxoLCA impairs human and mouse Tfh cell differentiation via mitophagy and suppresses antibody responses after oral gavage in mice (`PMID:41993612`).
3. **Neurotoxicity Under Metabolic/Ischemic Stress**: CSF/intraneuronal 3-oxoLCA accumulation exacerbates neuronal death via ASBT–PLOD2–PTEN signaling (`PMID:37477767`).
4. **Potent Off-Target Receptor Activation**: `270 nM` TGR5 agonism (`PMID:18307294`) and VDR antagonism/modulation (`PMID:16480267`) at concentrations below putative 11β-HSD1 inhibition.

---

## 5. Verdict: `PK_LOW_EXPOSURE`
3-Oxolithocholic acid (`OTCC_5283906`) fails Tier 10 clinical PK audit with **`PK_LOW_EXPOSURE`**. It has no FDA/EMA label, no established human oral dose or `%F`, zero clinical trials, no experimental human 11β-HSD1 IC50, and only trace/low-nanomolar endogenous total plasma levels (sub-nanomolar unbound due to high lipophilicity `XLogP 5.8` and hepatic extraction). Furthermore, off-target TGR5 (`EC50 = 270 nM`), VDR, immunosuppressive (`PMID:41993612`), ischemic neurotoxic (`PMID:37477767`), and LCA-class hepatotoxic liabilities block safe dose escalation.