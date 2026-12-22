## Tier 1 Primary Audit: PF-02545920 (Mardepodect) vs. ROCK2

**Compound:** PF-02545920 (Mardepodect, MP-10; `BROAD_03334`, `CHEMBL562318`, PubChem CID `11581936`)  
**CAS Numbers:** `898562-94-2` (free base), `1292799-56-4`, `898563-49-0`  
**Target:** Rho-associated protein kinase 2 (ROCK2; `CHEMBL2973`, UniProt `O75116`, *Homo sapiens*)  
**SMILES:** `Cn1cc(-c2ccncc2)c(-c2ccc(OCc3ccc4ccccc4n3)cc2)n1`

---

### 1. Target Novelty & In Silico Plausibility
- **Literature & Assay Novelty:** Both the pre-fetched PubMed novelty query and EuropePMC / ChEMBL lookups found **zero prior experimental reports** linking PF-02545920 to human **ROCK2 (`CHEMBL2973`, `O75116`)** or cellular senescence/longevity pathways. None of the 50 ChEMBL bioactivity records for `CHEMBL562318` test ROCK2 or Ser/Thr kinases.
- **Primary Pharmacology & Selectivity Risk:** PF-02545920 is a canonical, ultra-potent **PDE10A (`CHEMBL4409` / `CHEMBL6140`) inhibitor** with `IC50 = 0.18–0.37 nM` and `Ki = 0.17 nM` (`PMID:19630403`, `PMID:22548439`, `PMID:24758746`, `PMID:30888810`), exhibiting `>1000-fold` to `>3000-fold` selectivity over other PDE isoforms (`PMID:21705115`, `PMID:22834877`). Note: `CHEMBL1154708` (`PMID:19919087`) also lists `2.1 nM` screening entries for PDE9A (`CHEMBL3535`) and PDE1C (`CHEMBL4619`), whereas PubChem BioAssay (`CHEMBL1201862`) shows only weak micromolar off-target cellular/biochemical activity (`AbsAC35 = 12.86–51.69 uM`).
- **Docking & Structural Assessment:** The consensus docking score is `-10.371 kcal/mol` (`conf1 = -10.718 kcal/mol`, `conf2 = -10.024 kcal/mol`) with low structural similarity to known ROCK2 ligands (`max_tanimoto = 0.2267`) and moderate drug-likeness (`QED = 0.4085`; `MW = 392.46 g/mol`, `ALogP = 5.28`, `XLogP = 4.2`, `PSA = 52.83 Å²`, `HBD = 0`, `HBA = 5`, 5 aromatic rings, 1 Lipinski violation). Docked contacts (`12` total, `2` polar) map to `ILE98_A, GLY99_A, ARG100_A, GLY101_A, ALA102_A, LYS121_A, LEU123_A, ASP218_A, LEU221_A, ASP232_A` (P-loop, catalytic lysine, DFG motif), but lack canonical ATP-hinge hydrogen-bond donors (`HBD = 0`) and have **no molecular dynamics validation** (`md_verdict = null`).

---

### 2. Oral Bioavailability, PK & Unbound Exposure vs. Affinity
- **Oral Bioavailability (%F) & Clearance:** PF-02545920 is an orally bioavailable, brain-penetrant small molecule. Preclinical ChEMBL PK (`PMID:19630403`) shows species-dependent oral `%F`: `F = 30–42%` in rats (`T1/2 = 1.4–2.1 hr`, `CL = 36.0 mL/min/kg`), `F = 68%` in cynomolgus monkeys (`T1/2 = 0.6 hr`, `CL = 13.9 mL/min/kg`), and `F = 100%` in dogs (`T1/2 = 4.3–7.1 hr`, `CL = 7.2 mL/min/kg`), with human liver microsome clearance `CL = 37.2 mL/min/g` (`CHEMBL1152448`). Explicit human `%F` is not published in open abstracts, though human Phase 1/2 oral dosing (`5–20 mg` QD/BID) achieved dose-proportional systemic exposure.
- **Unbound Plasma Cmax vs. Target Potency:** Clinical PET/PK modeling at `10–20 mg` oral doses reported an `EC50` for 50% striatal PDE10A occupancy at `93.2 ng/mL` total serum concentration (`~238 nM` at `MW 392.5`). However, human plasma protein binding is very high: `97 ± 1%` (`fu ≈ 0.03`) in literature and `99.61–99.88%` (`fu ≈ 0.0012–0.0039`; brain PPB `99.8%`) in ChEMBL DMPK assays (`PMID:24758746`, `CHEMBL3301361`). Thus, **unbound human plasma Cmax** at clinical doses is approximately **`0.3–7.1 nM`**—sufficient to strongly inhibit PDE10A (`IC50 = 0.37 nM`), but creating a severe selectivity barrier: any putative ROCK2 inhibition (`>10–100 nM` or unconfirmed) cannot be selectively achieved in vivo without complete striatal PDE10A saturation.

---

### 3. Clinical Safety, Development Status & Availability
- **Clinical History (Phase 2 Discontinued):** Pfizer discontinued PF-02545920 across all CNS indications (2016–2017). It failed primary efficacy endpoints in Phase 2 acute schizophrenia (`NCT01175135`, 5 mg and 15 mg; `PMID:31688451`) and Phase 2 Huntington's disease (`NCT02197130`, 5 mg and 20 mg BID; `NCT02342548` open-label extension terminated due to lack of efficacy, explicitly noting *"No safety concerns"* as termination reason). `NCT01244880` (Phase 1) was terminated; `NCT01829048` (Phase 1 PK/safety in stable schizophrenia) completed with `0` SAEs.
- **Adverse Events & Safety Risks:** No FDA black-box warning (unapproved investigational drug) and no established DILI or carcinogenicity flag, though dedicated hERG IC50 data were not verified in ChEMBL. Clinical trials documented mechanism-linked extrapyramidal/motor and CNS adverse events—including **akathisia, dystonia, oculogyric crisis, blepharospasm, gait disturbance, fatigue**, and GI events (**diarrhea, nausea, vomiting, dysphagia**). Serious adverse events in `NCT01175135` (7 SAEs, including acute MI, myocardial rupture, sudden cardiac death, psychiatric decompensation) and `NCT02197130` / `NCT02342548` (23–24 SAEs, including atrial fibrillation, pancreatitis, falls, pneumonia) occurred in severe psychiatric/neurodegenerative cohorts.
- **Commercial Availability:** **Not FDA-approved and not available OTC.** Supplied solely as a research reagent (`CAS 898562-94-2`).

---

### 4. Regimen Fit & Audit Conclusion
- **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** (Not suitable as a `CHRONIC_DAILY_CANDIDATE` due to discontinued/unapproved status, very high plasma protein binding `97–99.88%`, and unavoidable sub-nanomolar PDE10A engagement causing extrapyramidal/CNS side effects at 5–20 mg clinical exposure).
- **Required Next Steps:** Before any progression, run MD stability validation and a biochemical human **ROCK2 (`O75116`) `IC50`/`Kd` assay** plus **hERG/kinome selectivity panel** to test whether ROCK2 binding is real and within an achievable nanomolar window relative to PDE10A (`0.37 nM`).