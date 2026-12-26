# Primary Audit: Xanthurenic acid (`OTCC_5699`) vs. Nicotinamide N-methyltransferase (NNMT)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (non-OTC research reagent with nanomolar BH4-depleting off-target activity, OATP1B1/1B3 DDI liability, diabetogenic Zn2+/insulin complexation, and no human oral safety/PK data)

---

## 1. Target & Computational Docking Summary
* **Target:** Nicotinamide N-methyltransferase (NNMT) — `CHEMBL2346486` (UniProt `P40261`)
* **Candidate:** Xanthurenic acid (`OTCC_5699`, `CHEMBL312535`, PubChem `CID 5699`, CAS `59-00-7` / `67283-71-0`, `max_phase: null`)
* **Physicochemical Profile:** MW `205.17`, `XLogP 0.9`, `1` rotatable bond, `QED 0.6455`, SMILES `O=C(O)c1cc(=O)c2cccc(O)c2[nH]1`
* **In Silico Binding Metrics:**
  * Consensus docking score: `-8.944 kcal/mol` (`conf1 = -8.596 kcal/mol`, `conf2 = -9.292 kcal/mol`)
  * Novelty vs. known NNMT ligands: `max_tanimoto = 0.1538`
  * Pocket contacts: `13` total (`6` polar) involving `ALA168_A, ALA198_A, ALA247_A, ASP167_A, ASP197_A, LEU164_A, SAH301_A, SER201_A, SER213_A, TYR204_A`
  * Molecular Dynamics: `STABLE_BINDER` (`md_rmsd_mean_A = 1.053 Å`, `md_interaction_kcal = -24.77 kcal/mol`)

---

## 2. PubMed Novelty & Biological Context
* **Direct NNMT Novelty:** `0` PubMed publications link xanthurenic acid (`CHEMBL312535`) with inhibition or direct modulation of NNMT (`CHEMBL2346486`, UniProt `P40261`). Both participate broadly in tryptophan/kynurenine and NAD+/vitamin B3 metabolic cross-talk, so the predicted NNMT binding hypothesis is computationally novel but biochemically unvalidated (no experimental `IC50` or `Ki` against NNMT).

---

## 3. ChEMBL Pharmacology, Off-Targets & Clinical Safety Liabilities
Xanthurenic acid is an endogenous kynurenine-pathway metabolite with high-affinity off-targets and established toxicity liabilities that preclude chronic or intermittent human dosing:
1. **Potent Sepiapterin Reductase (SPR, `CHEMBL3988583`) Inhibition (`Kd = 51 ± 10 nM`):** Crystal and ITC data (`PMID:26565027`) show xanthurenic acid tightly binds NADP+-saturated human SPR (`Kd = 51 ± 10 nM`), the terminal enzyme in *de novo* tetrahydrobiopterin (BH4) synthesis. Suppressing BH4 uncouples endothelial NOS (elevating ROS/oxidative stress) and impairs neurotransmitter synthesis.
2. **Hepatic & Renal Transporter DDI Liability:** In ChEMBL (`PMID:23571415`), xanthurenic acid inhibits hepatic **OATP1B1 (`CHEMBL1697668`, `115.8%` inhibition at `10 uM`)** and **OATP1B3 (`CHEMBL1743121`, `99.4%` inhibition at `10 uM`)**; it also modulates renal **OAT1 and OAT3** (`PMID:42134511`), creating clinically significant drug-drug interaction risks.
3. **Diabetogenic / Zn2+ Chelation & Insulin Impairment:** Xanthurenic acid chelates `Zn2+` and complexes directly with insulin, reducing hypoglycemic insulin activity by ~50% in classic vitamin B6-deficiency models and contributing to experimental diabetogenesis.
4. **Neuroactive & Epigenetic Off-Targets:** Acts as an endogenous Group II **mGlu2/3** agonist (`PMID:27342123`, `PMID:22491023`), competitive **VGLUT3 (`CHEMBL3472`)** inhibitor (`Ki = 190,000 nM` / `0.19 mM`; `PMID:23303071`, `PMID:24121008`), and weak micromolar inhibitor of **KDM4E (`CHEMBL1293226`, `10–17.8 uM`)**, **fructose-bisphosphate aldolase (`CHEMBL1293234`, `9.98 uM`)**, **TDP1 (`CHEMBL1075138`, `12.6 uM`)**, and **KDM4A (`CHEMBL5896`, `28.2 uM`)** (PAF-AH `CHEMBL3514` `IC50 > 100 uM`).
5. **GHS / Reagent Hazards:** Classified with GHS **H315** (skin irritation), **H319** (serious eye irritation), and **H335** (respiratory irritation); not approved for human or veterinary use.

---

## 4. Oral Bioavailability, PK Realism & Commercial/OTC Status
* **Not an OTC Supplement:** Despite the `OTC/Nutra` pipeline label, xanthurenic acid (CAS `59-00-7`) is **not** an approved drug (`max_phase: null`) or OTC dietary supplement. It is sold strictly as an analytical/biochemical research reagent (Cayman, HelloBio, MedChemExpress, SelleckChem). The 3 ClinicalTrials.gov records (`NCT06502223`, `NCT02331667`, `NCT05520437`) track endogenous kynurenines as biomarkers rather than administering exogenous xanthurenic acid.
* **PK & Dose-Affinity Gap:** No human oral bioavailability (`%F`), first-pass glucuronidation/sulfation clearance, or exogenous plasma `Cmax` data exist. In healthy humans, baseline endogenous plasma/serum xanthurenic acid is `2–35 nmol/L` (`nM`). Reaching hypothetical sub-µM/µM unbound exposures for unvalidated NNMT engagement would exceed the `51 nM` SPR (`CHEMBL3988583`) BH4-depleting threshold and approach the `10 uM` OATP1B1/1B3 inhibition range, leaving no viable therapeutic window.

---

## 5. Final Recommendation
Classify as **`REJECTED_CLINICAL_SAFETY`**. Do not advance xanthurenic acid as a human repurposing or OTC candidate; only an engineered, non-chelating synthetic analogue devoid of SPR (`CHEMBL3988583`), OATP1B1/1B3, and mGlu2/3 off-target liabilities—with experimental NNMT `IC50`/`Ki` validation—would warrant follow-up.