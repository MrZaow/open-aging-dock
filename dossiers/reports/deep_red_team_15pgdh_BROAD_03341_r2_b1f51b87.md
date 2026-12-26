<!-- task_key=deep_red_team:15pgdh_BROAD_03341:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Deep Red-Team Audit: PF-04457845 (`15pgdh_BROAD_03341`)

**Verdict:** `DOWNGRADE_RISK`  
**Candidate:** PF-04457845 (`BROAD_03341`, Redafamdastat / JZP-150; `CHEMBL1651534`; PubChem CID `24771824`; CAS `1020315-31-4`)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] / 15-PGDH (`CHEMBL1293255`)  
**In Silico Input:** Consensus `-10.536 kcal/mol` (`STABLE_BINDER`); MW `455.4`, XLogP `3.3`, Rotatable Bonds `4`

---

## 1. PubMed Novelty & Target Validation Gap
- **Novelty for 15-PGDH:** High theoretical novelty, **zero empirical validation**. Pre-fetched `pubmed_novelty` returned `0` hits; EuropePMC cross-queries for `("PF-04457845" OR "redafamdastat" OR "JZP-150" OR "FAAH") AND ("15-PGDH" OR "HPGD")` returned `0` relevant records, and ChEMBL holds `0` bioactivity measurements for `CHEMBL1651534` against `CHEMBL1293255`.
- **Mechanistic Red Flag (Covalent vs. Reversible):** PF-04457845 (`PMID:21505060`, `PMID:21666860`) is a **covalent, irreversible** serine hydrolase inhibitor whose pyridazin-3-yl urea warhead carbamylates **FAAH1 Ser241**. 15-PGDH is an NAD(+)-dependent short-chain dehydrogenase/reductase lacking a catalytic serine nucleophile; thus, any 15-PGDH engagement would rely purely on reversible non-covalent binding, which remains unconfirmed experimentally despite `-10.536 kcal/mol` docking stability.

## 2. ChEMBL Potency, Selectivity & Close-Analog Liabilities (`>= 0.70` Tanimoto)
- **Primary-Target Potency (`CHEMBL2243` / `CHEMBL3229`):** PF-04457845 potently and irreversibly inhibits human FAAH1 (`IC50 = 1.8–7.2 nM` in primary assays; `kinact/Ki = 40,300 /M/s`) and rat FAAH1 (`IC50 = 5.7–7.4 nM`; `kinact/Ki = 32,400 /M/s`; rat `MED = 0.1 mg/kg`).
- **Close-Analog Landscape (`>= 0.70` Tanimoto):** Querying ChEMBL returned `14` close structural analogs (`70.3%–83.6%` Tanimoto similarity, including `CHEMBL1651535` [83.6%], `CHEMBL1651540` [80.3%], `CHEMBL1651533` [79.7%], `CHEMBL1651545` [77.9%], `CHEMBL1651525` [77.1%], `CHEMBL1651536` [76.5%], and `CHEMBL6028356` [75.7%]). Across all tested analogs, ChEMBL bioactivities map strictly to **FAAH1** (`CHEMBL2243`/`CHEMBL3229`) and weak **CYP3A4/CYP2D6** (`CHEMBL340`/`CHEMBL289`), with zero annotated activity on 15-PGDH.
- **Broad Off-Target Panel (`1,559` ChEMBL records):** Clean across kinases, MAGL (`CHEMBL3321`), ABHD6 (`CHEMBL3708569`), and COX-2 (`CHEMBL230`). Only weak micromolar binding is noted for 5-HT2A (`CHEMBL224`, `Ki = 1,600 nM`), CB2 (`CHEMBL253`, `Ki = 5,100 nM`), CB1 (`CHEMBL218`, `Ki = 14,000 nM`), CYP2D6 (`IC50 = 14,500 nM`), and CYP3A4 (`IC50 = 30,000 nM`).
- **Counter-Screen Requirement:** Mandatory **15-PGDH biochemical IC50 + NAD+ competition assay** paired with a **human FAAH1 counter-screen** (`CHEMBL2243`) and broad serine hydrolase ABPP to verify whether any non-covalent 15-PGDH window exists without total FAAH1 ablation.

## 3. Oral Bioavailability, Human PK & Unbound Cmax Realism
- **Absorption & Bioavailability (`%F`):** High oral bioavailability preclinically (`F = 88.0%` in rat `CHEMBL376`, `t1/2 = 14.3 h`; `F = 58.0%` in dog `CHEMBL373`, `t1/2 = 35.2 h`; `doc:CHEMBL1649098`) with good MDCK permeability (`20.2` / `15.2 x 10^-6 cm/s`, efflux ratio `1.33`). In humans (`NCT00836082`), oral absorption is rapid (`tmax = 0.5–1.2 h`), tablet relative bioavailability is ~`100%` vs. oral solution, and high-fat food has no clinically meaningful effect. No liposomal/phytosome/sublingual formulation is needed.
- **Metabolism & Half-Life:** Hepatically cleared (predominantly CYP3A4; renal excretion `<0.1%`). Human terminal `t1/2` is `12–23 h` (~`20 h`), reaching steady state by Day 7 with `2–3x` accumulation.
- **Unbound `Cmax` vs. Predicted Affinity:** In human single-ascending-dose cohorts (`NCT00836082`), mean total plasma `Cmax` ranges from `6.93 ng/mL` (`~15.2 nM` total at MW `455.4`) at low doses up to `53.7–129 ng/mL` (`~118–283 nM` total) at `17–24 mg`. Using ChEMBL liver microsome/PPB `90.0%` (`fu ~ 0.10`), **unbound human `Cmax` is only `~1.5 nM` at low doses and `~12–28 nM` at `17–24 mg`**.
- **Dose-Window Collision:** Maximal (>97%) irreversible FAAH1 inhibition occurs at **`>= 0.3–0.5 mg/day`**. Phase 2 trials (`NCT05178316` PTSD) dosed `0.3 mg` and `4 mg` once daily. Because consensus docking (`-10.536 kcal/mol`) often overpredicts real IC50 by 10–100x, achieving unbound plasma exposures needed for unverified 15-PGDH inhibition (>20–100 nM) would require supratherapeutic dosing while guaranteeing **100% chronic CNS/peripheral FAAH1 ablation** and sustained anandamide elevation.

## 4. Safety Profile, Toxicology & Regimen Classification
- **AMES / hERG / DILI:** Literature reports negative AMES/genotoxicity and no significant hERG channel liability (`CHEMBL240` has `0` active hits in ChEMBL). Preclinical animal toxicology identified liver, male genital tract, and CNS as target organs (`NCT00836082` / Pfizer safety summaries), though human Phase 1/2 trials (`NCT00981357`, `NCT01092845`, `NCT01618656`, `NCT01665573`, `NCT05178316`) demonstrated good overall tolerability without BIA 10-2474-like acute neurotoxicity.
- **Regimen & Safety Classification:** **`INTERMITTENT_PULSE_ONLY`** (conditional on proving <=10 nM reversible 15-PGDH potency) or **scaffold re-design** — chronic daily dosing (`CHRONIC_DAILY_CANDIDATE`) for an aging indication is penalized by continuous, irreversible CNS FAAH1 inactivation (`>97%` at `0.3–0.5 mg`, slow recovery governed by enzyme resynthesis) and preclinical hepatic/male reproductive target-organ flags.

## 5. Patent / Freedom-to-Operate (FTO) & Commercial Access
- **Patent / FTO:** Pfizer's foundational biaryl ether piperidine urea patents (`WO2008047229`, `US 8,044,052`, `US 8,530,476`; ~October 2007 priority) reach their standard 20-year statutory expiry benchmark in **2027** (subject to USPTO Patent Term Adjustments, terminal disclaimers, and regional SPCs). Although Jazz Pharmaceuticals discontinued `JZP-150` (`NCT05178316`) in December 2023 after missing primary/secondary PTSD endpoints—reducing commercial competition—near-term FTO prior to verified composition-of-matter expiration and secondary indication patent clearance remains constrained.
- **Lab & OTC Access:** CAS `1020315-31-4` is commercially available from fine-chemical/research suppliers (e.g., Cayman, MedChemExpress, Selleckchem) for laboratory testing, but it is **NOT approved, NOT OTC, and NOT a cheap generic**.

---

## Final Recommendation
**Downgrade (`DOWNGRADE_RISK`)**: Before advancing, run a recombinant human 15-PGDH biochemical IC50 assay alongside a human FAAH1 selectivity counter-screen. If 15-PGDH potency is verified, pursue **non-covalent urea-warhead-modified analogs** (replacing the 3-aminopyridazine leaving group) to eliminate irreversible nM FAAH1 ablation and clear residual Pfizer composition-of-matter IP.