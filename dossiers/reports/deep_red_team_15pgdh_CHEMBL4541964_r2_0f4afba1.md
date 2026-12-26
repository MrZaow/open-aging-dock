<!-- task_key=deep_red_team:15pgdh_CHEMBL4541964:r2 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-flash) -->

### Executive Red-Team Assessment: Zatolmilast (`CHEMBL4541964` / BPN14770) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict: `PATENT_BLOCK`** (Proprietary Phase 3 NCE under active Shionogi/Tetra Discovery Partners patent protection; additionally carries major primary-target PDE4D selectivity and 99.5% plasma protein binding liabilities).

---

### 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Novelty
- **Patent Block (FTO):** Zatolmilast (BPN14770) is an investigational Phase 3 asset originally developed by Tetra Discovery Partners and acquired by **Shionogi**. Core composition-of-matter coverage stems from the 2013 priority patent family (e.g., **WO2014066659**), conferring a nominal 20-year statutory term through **~2033** prior to any PTA/PTE. Secondary method-of-use patents (e.g., **US 10,093,686**) extend protection into the **late 2030s**. Direct repurposing or commercial translation is blocked without a license from Shionogi.
- **Clinical Pipeline:** Active late-stage trials include Fragile X Syndrome Phase 3 (`NCT05367960`, `NCT05358886`) and Phase 2/3 (`NCT05163808`), Jordan's Syndrome / PPP2R5D Phase 2 (`NCT06717438`), and a Phase 1 rosuvastatin DDI study (`NCT07011992`).
- **PubMed / Literature Novelty for 15-PGDH:** Pre-fetched `pubmed_novelty` returned **0 hits**, and a targeted EuropePMC query (`("BPN14770" OR "Zatolmilast") AND ("15-PGDH" OR "HPGD" OR "prostaglandin")`) yielded 14 hits—none demonstrating experimental 15-PGDH inhibition or HPGD binding (all were general PDE4/cAMP or neuroprotection papers such as PMIDs `43102773`, `39970871`, `29116166`, `40081105`). Computational docking (`-10.36 kcal/mol`, `STABLE_BINDER`) is therefore **novel but unvalidated experimentally**.

---

### 2. ChEMBL Primary-Target Liability & Close-Analog Selectivity (>= 0.70 Tanimoto)
- **Potent Primary Target (PDE4D NAM):** Per ChEMBL document `CHEMBL4396869` (PMID `31013090`), zatolmilast is a low-nanomolar negative allosteric modulator of activated long-form PDE4D:
  - `PDE4D3 UCR1 S54D` (`CHEMBL612545`): `IC50 = 7.4 nM` (`pChEMBL = 8.13`, `Imax = 89.0%`)
  - `PDE4D7 UCR1 S129D` (`CHEMBL612545`): `IC50 = 7.8 nM` (`pChEMBL = 8.11`, `Imax = 90.2%`)
  - `PDE4D2` (`CHEMBL288`): `IC50 = 127.0 nM` (`pChEMBL = 6.90`)
  - `PDE4D7 UCR1` wild-type: `IC50 = 1,018 nM`; `PDE4B1 UCR1 S133D` (`CHEMBL275`): `IC50 = 2,013 nM`; `PDE4D UCR2`-deleted catalytic domain: `IC50 = 6,561 nM`; `PDE1A5/1B/1C`: inactive.
- **Close Analogs (>= 0.70 Tanimoto):** ChEMBL similarity search (`>= 70%`) returned **3 analogs**: `CHEMBL5845675` (`82.0%`), `CHEMBL5776627` (`77.4%`), and `CHEMBL5912453` (`72.5%`). All 3 were profiled only on `PDE4B` (`CHEMBL275`, `<1000 nM` for `CHEMBL5845675` and `CHEMBL5912453`, `>1000 nM` for `CHEMBL5776627`) and `PDE4D` (`CHEMBL288`, `>1000 nM`); **none have 15-PGDH (`CHEMBL1293255`) bioassay records**.
- **Required Counter-Screens:** Any 15-PGDH hit validation must include enzymatic **15-PGDH NAD+-dependent PGDH assay** alongside a **PDE4D/PDE4B counter-screen** and intracellular cAMP vs. PGE2 orthogonal readouts, because 7.4–7.8 nM PDE4D modulation will confound cellular/in vivo phenotypes.

---

### 3. Oral Bioavailability, PK & Unbound Plasma Cmax Realism
- **Absorption & Formulation:** High preclinical oral bioavailability across species: **82%** (C57BL/6 mouse), **80%** (rat), and **80%** (dog); mouse `T1/2 = 10.0 hr`, brain-to-plasma ratio `BPR = 0.45`, and MDCK-MDR1 `Papp A->B = 53 x 10^-6 cm/s` with efflux ratio `1.3` (PMID `37525115` confirms efflux ratios `< 1.92`, not a P-gp substrate). Aqueous kinetic solubility (pH 7.4) is `95 uM` (`95,000 nM`). Standard oral capsule/tablet delivery suffices (no phytosome/liposomal/sublingual formulation required).
- **Metabolism & DDI:** High microsomal stability (`88%` parent remaining at 30 min across human, dog, rat, and mouse liver microsomes). Minimal CYP inhibition: `CYP3A4 IC50 = 15 uM`, `CYP2C19 = 43 uM`, `CYP2C9 > 51 uM`, `CYP2D6 > 100 uM`. Note `NCT07011992` (rosuvastatin DDI study), consistent with transporter/OATP monitoring for a lipophilic carboxylic acid (`XLogP = 5.4`).
- **Unbound Cmax vs. Affinity Liability:** Human, dog, rat, and mouse plasma protein binding (`PPB`) is **99.5%** (`fu = 0.005`). In ICR mice, `0.3 mg/kg po` yielded total `Cmax = 377.03 nM` (`Cmax,u ≈ 1.89 nM`), and `3–10 mg/kg po` yielded total `Cmax = 28,265.16 nM` (`Cmax,u ≈ 141 nM`). Exact human Phase 1/2 `Cmax` at the clinical **25 mg BID** adult regimen is not disclosed in open-access abstracts (though PMID `39488698` links serum exposure to auditory N1 ERP response). With `fu = 0.005`, realistic unbound human `Cmax,u` is constrained to the low-nanomolar range—matching `PDE4D` (`7.4–7.8 nM`) but creating a steep selectivity/exposure barrier if 15-PGDH `IC50` is micromolar.

---

### 4. AMES / hERG / DILI / Toxicology & Regimen Fit
- **Genotoxicity & Cardiac Safety:** Bacterial mutagenicity (AMES surrogate, `CHEMBL4397250`) is **negative/non-toxic**. `hERG` (`CHEMBL240`) `IC50 > 10,000 nM` (`CHEMBL4397249`), and no cardiovascular toxicity was observed in dog at `100 mg/kg po` (`CHEMBL4397262`).
- **Preclinical & Clinical Tolerability:** No microscopic vascular toxicity in 28-day rat or 90-day dog studies (`CHEMBL4397268–4397271`), avoiding classic PDE4 arteritis/vasculitis. No emesis in ferrets (`<=30 mg/kg po`) or cynomolgus monkeys (`<=50 mg/kg po`), though emesis/tremor/weight loss occurred at `100 mg/kg po` in dogs and inappetence/weight loss at `100 mg/kg po` in rats. Phase 2 FXS trials at `25 mg BID` showed benign tolerability with mild-to-moderate AEs and no published DILI signal, though the phenylacetic acid (`XLogP = 5.4`) scaffold warrants standard acyl-glucuronide/hepatic monitoring.
- **Regimen Classification:** **`CHRONIC_DAILY_CANDIDATE`** from a clinical safety standpoint at `25 mg BID` (clean AMES, hERG `>10 uM`, 90-day dog vascular safety), **but commercially blocked by IP (`PATENT_BLOCK`) and pharmacologically confounded by 7.4 nM PDE4D inhibition**.

---

### 5. Lab & OTC Access
- **CAS:** `1606974-33-7` (PubChem CID `90111638`).
- **Commercial Vendors (Research Use Only):** In stock at **MedChemExpress** (`HY-117571`), **Selleckchem** (`S6844`), and **Cayman Chemical** (`34075`).
- **OTC / Generic Status:** **Not available OTC and no generic exists** (proprietary Phase 3 NCE).