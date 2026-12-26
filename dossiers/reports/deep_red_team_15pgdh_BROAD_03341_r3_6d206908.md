<!-- task_key=deep_red_team:15pgdh_BROAD_03341:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Tier 6 Deep Red-Team Audit: `PF-04457845` (`BROAD_03341`) on `15-PGDH` (`CHEMBL1293255`)

**Verdict:** `DOWNGRADE_RISK` | **Regimen Classification:** `INTERMITTENT_PULSE_ONLY`
**Compound:** PF-04457845 (Redafamdastat / JZP-150) | **CAS:** `1020315-31-4` | **ChEMBL:** `CHEMBL1651534` (Max Phase 2) | **PubChem CID:** `24771824`
**In Silico Profile:** Consensus Docking `-10.536 kcal/mol` | MD Verdict `STABLE_BINDER` | MW `455.4`, XLogP `3.3`, Rotatable Bonds `4`

---

### 1. PubMed & ChEMBL Novelty Check
* **15-PGDH (`HPGD` / `CHEMBL1293255`) Novelty:** **Confirmed Novel.** Pre-fetched `pubmed_novelty` returned `0` hits, web literature queries found no prior experimental link between PF-04457845 and 15-PGDH, and none of the `1,559` ChEMBL bioactivity records for `CHEMBL1651534` evaluate 15-PGDH (note: COX-2 / `CHEMBL230` was inactive at `-37%` inhibition).
* **Known Aging/Clinical Literature:** All clinical and PubMed records (`PMID:30528676`, `PMID:31901141`, `PMID:35815028`, `PMID:41025421`, `PMID:42209468`) concern **FAAH1 inhibition** for pain, osteoarthritis (`NCT00981357`), sleep (`NCT01092845`), fear conditioning (`NCT01665573`), cannabis withdrawal (`NCT01618656`), and PTSD (`NCT05178316`, discontinued by Jazz Pharmaceuticals in Dec 2023 after missing CAPS-5 primary and secondary endpoints).

---

### 2. Patent / Freedom-to-Operate (FTO) & Prior Art
* **Composition-of-Matter Patent:** **Active near-term block.** Pfizer Products Inc. holds **WO2008047229** (*"Biaryl Ether Urea Compounds"*), claiming priority from US provisional filings on Oct 18, 2006 and Aug 17, 2007, with an international PCT filing date of **October 5, 2007**.
* **Expiry Horizon:** The standard 20-year statutory term places base expiration at **October 2027** (subject to national PTA/PTE adjustments; European regional baseline Oct 2026 / Oct 2027). Rights were previously licensed/transferred to Jazz Pharmaceuticals (`JZP-150`) prior to PTSD discontinuation.
* **Repurposing White Space:** Method-of-use for 15-PGDH modulation / tissue regeneration has no identified prior art, so FTO opens after Oct 2027 or via scaffold-hopped analogs lacking the Pfizer biaryl ether pyridazinyl-urea claim scope.

---

### 3. ChEMBL Selectivity, Covalent Mechanism & Close-Analog Liabilities (`>= 0.70` Tanimoto)
* **Critical Primary-Target Off-Target Liability (FAAH1):** PF-04457845 is an **irreversible covalent serine hydrolase inhibitor** whose pyridazin-3-yl urea warhead (`O=C(Nc1cccnn1)N1CCC...`) carbamylates the catalytic serine of **FAAH1** (`CHEMBL2243` human `IC50 = 1.8–7.2 nM`, `k_inact/Ki = 40,300 /M/s`; `CHEMBL3229` rat `IC50 = 5.7–7.4 nM`, `32,400 /M/s`).
  * In human trials (`NCT00836082`), single oral doses `>= 0.3 mg` and multiple daily doses `>= 0.5 mg` achieve **`>97%` leukocyte FAAH1 inhibition** and multi-fold elevation of plasma anandamide and related fatty acid amides.
  * **Mechanistic mismatch warning:** 15-PGDH is an NAD(+)-dependent short-chain dehydrogenase/reductase (SDR), not a serine amidase; stable docking (`-10.536 kcal/mol`) does not verify covalent or reversible inhibition of 15-PGDH, while any systemic dose will completely ablate FAAH1.
* **Close-Analog Cluster (`>= 0.70` Tanimoto):** ChEMBL returns **14** close analogs (`CHEMBL1651535` 83.6%, `CHEMBL1651540` 80.3%, `CHEMBL1651533` 79.7%, `CHEMBL1651545` 77.9%, `CHEMBL1651525` 77.1%, `CHEMBL1651536` 76.5%, `CHEMBL6028356` 75.7%, etc.). All profiled analogs belong to the same Pfizer FAAH1 covalent urea chemotype (`k_inact/Ki` `5,530–42,600 /M/s` on `CHEMBL2243`; `CHEMBL6028356` FAAH1 `IC50 = 17.0 nM`), with **zero** 15-PGDH selectivity data.
* **Secondary Off-Targets in ChEMBL (`CHEMBL1651534`):** Weak micromolar binding to **5-HT2A** (`CHEMBL224`, `Ki = 1,600 nM`), **CB2** (`CHEMBL253`, `Ki = 5,100 nM`), **CB1** (`CHEMBL218`, `Ki = 14,000 nM`), **CYP2D6** (`CHEMBL289`, `IC50 = 14,500 nM`), and **CYP3A4** (`CHEMBL340`, `IC50 = 30,000 nM`).

---

### 4. Clinical PK, Oral Bioavailability & Unbound Cmax Realism
* **Oral Absorption & Permeability:** High oral bioavailability in preclinical species (`88%` in rat `CHEMBL376`, `58%` in dog `CHEMBL373`), good MDCK permeability (`15.2–20.2 × 10^-6 cm/s`, efflux ratio `1.33`, `CHEMBL614068`), rapid human oral absorption (`Tmax = 0.5–1.2 h`), no food effect, `<0.1%` unchanged renal excretion, and terminal human `t1/2 ~ 18.5 h` (steady state by Day 7). No specialized phytosome/liposomal formulation is needed.
* **Human Clinical `Cmax` vs. Potency Gap:** In human ascending-dose PK (Li et al., 2012; `NCT00836082`):
  * **0.5 mg QD:** `Cmax ~ 6.93 ng/mL` (`~15.2 nM` total)
  * **1 mg QD:** `Cmax ~ 13.9 ng/mL` (`~30.5 nM` total)
  * **4 mg QD** (standard Phase 2 dose in OA/cannabis/PTSD): `Cmax ~ 53.7 ng/mL` (`~117.9 nM` total)
  * **8 mg QD** (highest 14-day MRD dose): `Cmax ~ 129 ng/mL` (`~283.3 nM` total)
* **Unbound Exposure Reality:** With `~90%` plasma protein binding (`fu ~ 0.10`, `CHEMBL613373`), **unbound human `Cmax` is only `~11.8 nM` at 4 mg QD and `~28.3 nM` at 8 mg QD**. Unless PF-04457845 proves to be a low-nanomolar 15-PGDH inhibitor, clinically safe human exposures are unlikely to sustain target coverage without driving excessive systemic exposure.

---

### 5. Safety Flags, Regimen Fit & Vendor Access
* **AMES / hERG / DILI / QT:**
  * **hERG / QT:** Preclinical safety pharmacology reports no significant hERG channel inhibition at pharmacological concentrations (no `CHEMBL240` alert in ChEMBL).
  * **DILI:** Preclinical high-multiple toxicology flagged liver, CNS, and male genital tract for monitoring, but Phase 1/2 human trials (up to 40 mg single dose, 8 mg QD × 14d, and 4 mg QD × 12w) showed good tolerability and placebo-like transaminase rates without the severe toxicity seen in BIA 10-2474 (`PMID:31901141`).
  * **AMES / Genotoxicity:** Class regulatory safety packages for PF-04457845 support non-mutagenic progression through Phase 2, though standalone Ames data are not publicly itemized in ChEMBL.
* **Regimen Fit (`INTERMITTENT_PULSE_ONLY`):** Unsuitable as a chronic daily 15-PGDH longevity candidate in its unmodified form because daily dosing causes **continuous `>97%` irreversible FAAH1 ablation** and chronic endocannabinoid elevation alongside an unvalidated 15-PGDH potency/unbound-`Cmax` window.
* **Lab & OTC Access:** Confirmed CAS `1020315-31-4`; commercially available as a **research tool compound** from Cayman Chemical and Sigma-Aldrich (MilliporeSigma). **Not available OTC and not a cheap generic** (discontinued clinical asset).

---

### 6. Required Red-Team De-Risking Gates
1. **Biochemical 15-PGDH (`CHEMBL1293255`) Enzymatic Assay + Washout:** Measure `IC50` / `Ki` against recombinant human 15-PGDH (± NAD+/NADH) and verify whether binding is reversible or covalent, alongside a parallel **FAAH1 (`CHEMBL2243`) counter-screen**.
2. **Warhead Decoupling SAR:** Replace or sterically mask the electrophilic pyridazin-3-yl urea (`O=C(Nc1cccnn1)N1...`) to eliminate irreversible Ser-carbamylation of FAAH1 and simultaneously exit Pfizer's `WO2008047229` claim scope.
3. **Standard Pre-IND Panel (If Hit Confirmed):** Independent GLP Ames, hERG patch-clamp (`CHEMBL240`), and broad serine-hydrolase ABPP selectivity profiling.