<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL114823 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `CHEMBL114823` (Target: 15-PGDH)

## 1. Compound Identity & Regulatory Status
- **Candidate ID:** `15pgdh_CHEMBL114823`
- **ChEMBL ID:** `CHEMBL114823` (`max_phase`: `null`; `oral`: `false`; `first_approval`: `null`; `dosed_ingredient`: `false`)
- **PubChem CID / BindingDB:** `CID 10498624` / `BDBM50091644`
- **IUPAC / Synonym:** `5-[4-(4-Benzyl-piperidin-1-yl)-but-1-ynyl]-1,3-dihydro-indol-2-one`
- **InChIKey:** `CZEXVXQIAFWROO-UHFFFAOYSA-N`
- **SMILES:** `O=C1Cc2cc(C#CCCN3CCC(Cc4ccccc4)CC3)ccc2N1`
- **Physicochemical Profile (ChEMBL / PubChem):** MW `358.49` (`C24H26N2O`), XLogP `4.2` (ALogP `3.88`), PSA `32.34 Å²`, HBD `1`, HBA `2`, Rotatable Bonds `4–5`, Ro5 violations `0`, QED `0.84`.
- **FDA/EMA & ClinicalTrials.gov Status:** No FDA or EMA drug label, no ATC classification, and **0** registered studies on ClinicalTrials.gov (`clinical_trials_count: 0`, including 0 aging/age-related trials).

---

## 2. Human Dosing & Pharmacokinetic Parameters
- **Typical Human Oral / Clinical Dosing Regimen:** **None.** `CHEMBL114823` is strictly a preclinical medicinal chemistry catalog compound (`phase: Catalog`) synthesized in a 2000 SAR series targeting NMDA receptors (`CHEMBL1133639`, Wright et al., *J Med Chem* 2000;43(18):3408-3419; `PMID: 10978188`).
- **Oral Bioavailability (`%F`):** **Unknown / Not established in humans** (and not reported for `CHEMBL114823` in `PMID: 10978188`, where only an advanced benzimidazolone analogue, `46b`, was tested orally in 6-OHDA-lesioned rats at 10–30 mg/kg).
- **Plasma Protein Binding (`fu`):** **Not reported in humans.** High lipophilicity (`XLogP = 4.2`) and a basic tertiary piperidine amine indicate substantial plasma protein binding is plausible, but no experimental `fu` exists.
- **Human Peak Plasma `Cmax` (Total & Unbound) and Half-Life (`t1/2`):** **N/A (0 nM verified clinical exposure).** Zero PubMed PK studies or human SAD/MAD trials exist for `CHEMBL114823` or InChIKey `CZEXVXQIAFWROO-UHFFFAOYSA-N`.
- **BBB Penetration:** **Unmeasured in humans.** Physicochemical descriptors (`MW 358.49`, `PSA 32.34 Å²`, `HBD 1`, `XLogP 4.2`) predict passive CNS/BBB permeability, consistent with its CNS-targeted NMDA scaffold (`PMID: 10978188`).

---

## 3. Target Potency vs. Unbound Human `Cmax` & Off-Target Liability
- **Primary Target (`15pgdh`):** Docking consensus score `-11.168 kcal/mol` (`STABLE_BINDER`), with **no experimental 15-PGDH IC50/Ki** reported in ChEMBL or PubMed.
- **Verified Off-Target Activity (`CHEMBL2015` — Human Glutamate receptor ionotropic, NMDA 1):**
  - **NR1A/2B (`CHEMBL747072`):** `IC50 = 320 nM` (`pChEMBL = 6.50`, *Xenopus* oocyte electrophysiology, `PMID: 10978188`)
  - **NR1A/2A (`CHEMBL747069`):** `IC50 = 52,000 nM` (`pChEMBL = 4.28`)
  - **NR1A/2C (`CHEMBL747075`):** `IC50 > 100,000 nM`
- **Exposure vs. Potency & Safety Assessment:** Because `CHEMBL114823` has never entered human testing, unbound human `Cmax` is **unknown / unverified (0 nM clinical exposure)** and cannot be compared favorably against any required 15-PGDH cellular IC50. Furthermore, even if oral PK were optimized, potent **320 nM** antagonism of human **NR1A/2B NMDA** receptors coupled with predicted CNS penetrance (`PSA 32.34 Å²`) creates a major CNS off-target liability (neurobehavioral/dissociative/motor effects) incompatible with safe chronic systemic 15-PGDH inhibition without structural separation of NMDA activity.

---

## 4. Verdict: `PK_LOW_EXPOSURE`
`CHEMBL114823` has **no verified human dosing, no oral bioavailability (`%F`), no human `Cmax` (`total` or `unbound`), no half-life data, and 0 clinical trials**, making human systemic exposure at 15-PGDH completely unestablished/absent (`PK_LOW_EXPOSURE`), compounded by a `320 nM` human NMDA NR1A/2B off-target liability (`PMID: 10978188`).