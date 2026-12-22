## Tier 1 Primary Audit: STX107 (`CHEMBL3642985`) vs. Monoamine Oxidase B (`CHEMBL2039`)

### 1. Executive Summary & Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(provisional; `CHRONIC_DAILY_CANDIDATE` is not supported without multi-dose human PK/toxicology and separation from potent `20.0 nM` mGluR5 antagonism)*
- **Candidate Identity:** STX107 (STX-107; `CHEMBL3642985`; PubChem `CID 16662948`; `CAS 935685-90-8`; IUPAC: 3-fluoro-5-(5-((2-methylthiazol-4-yl)ethynyl)pyridin-2-yl)benzonitrile; MW `319.4` g/mol; `XLogP 3.8`; `QED 0.6387`).
- **Summary:** STX107 exhibits strong consensus docking (`-11.488 kcal/mol`) into the canonical MAO-B active-site/aromatic-cage pocket with high structural novelty (`max_tanimoto = 0.25`) and zero prior PubMed links to MAO-B. However, STX107 is a discontinued Phase 2 investigational **mGluR5 negative allosteric modulator (NAM)** (`Ki = 20.0 nM`, `CHEMBL2564`) with **no publicly disclosed human oral bioavailability (`%F`), plasma `Cmax`, clinical dose levels, or MAO-B biochemical `IC50`/`Ki`**, precluding exposure-to-affinity validation.

---

### 2. Target Engagement & PubMed Novelty
- **Docking & Structural Fit:** Consensus score of **`-11.488 kcal/mol`** (`conf1 = -10.979 kcal/mol`, `conf2 = -11.998 kcal/mol`) with `11` contacts (`2` polar) engaging key MAO-B binding-cavity residues: `GLN206_A, ILE198_A, ILE199_A, ILE316_A, LEU171_A, PHE343_A, PRO102_A, TYR326_A, TYR398_A, TYR435_A` (spanning the aromatic cage `TYR398`/`TYR435` and gatekeeper `ILE199`/`TYR326`).
- **Scaffold Novelty:** `max_tanimoto = 0.25` relative to known MAO-B ligands. MD simulation metrics are not yet generated (`md_verdict: null`).
- **Literature Novelty (PubMed):** E-utilities queries returned **`0` PubMed records** linking `STX107` / `STX-107` to `MAO-B` or `monoamine oxidase`. Total PubMed indexed literature on STX107 comprises only `2` studies (`PMID:32358164` and `PMID:29522307`), both strictly focused on mGluR5 allosteric pharmacology. Repurposing STX107 for MAO-B is **100% novel** in peer-reviewed literature.

---

### 3. Known Pharmacology & Off-Target Liability
- **Primary Pharmacology (`CHEMBL2564`):** ChEMBL records a potent affinity at **Metabotropic glutamate receptor 5 (mGluR5)** with **`Ki = 20.0 nM`** (`pChEMBL = 7.70`). In vitro pharmacological profiling (`PMID:32358164`) confirms STX107 is a selective mGluR5 NAM (`pKi ~ 8.32` reported in literature) with fast receptor-offset kinetics (residence time `< 10 min`), blocking glutamate-evoked intracellular Ca2+ mobilization, IP1 accumulation, ERK1/2 phosphorylation, and receptor internalization. Molecular dynamics binding modes at the mGluR5 transmembrane allosteric pocket are characterized in `PMID:29522307`.
- **Polypharmacology Risk:** Because STX107 engages CNS mGluR5 in the low-nanomolar range (`Ki = 20.0 nM`), achieving systemic/brain exposure for MAO-B modulation will inevitably drive strong mGluR5 inhibition. Class-wide mGluR5 NAMs carry CNS tolerability liabilities (e.g., dizziness, somnolence, cognitive/behavioral perturbation) that conflict with chronic pro-longevity or neuroprotective regimens unless MAO-B `IC50` proves substantially more potent (`< 1-5 nM`)—which is currently untested.

---

### 4. Human Pharmacokinetics, Bioavailability (`%F`), and `Cmax` Gap
- **Clinical Development History (ClinicalTrials.gov):**
  - `NCT00965432` (**Phase 1, `COMPLETED`**, est. `n = 40`): Oral single-ascending-dose (SAD) safety, tolerability, and PK study in healthy normal volunteers (Merck / Seaside Therapeutics).
  - `NCT01325740` (**Phase 2, `SUSPENDED`**, est. `n = 16`): Single-dose safety, tolerability, PK, and PD study in adults with Fragile X Syndrome; stopped *"pending further evaluation"* amidst sponsor corporate/funding wind-down (~2013).
  - `NCT01896843` (**Phase 1, `COMPLETED`**): Evaluation of two radioactive PET ligands for brain mGluR5 imaging.
- **PK & Exposure Data Gap:** Neither ClinicalTrials.gov nor peer-reviewed publications report quantitative human **oral bioavailability (`%F`)**, **first-pass gut/hepatic extraction**, **unbound plasma `Cmax`**, **half-life**, or **administered mg doses** from `NCT00965432`. Structurally, the diaryl-alkyne (`C#C`) thiazole-pyridine-benzonitrile scaffold (`XLogP = 3.8`, `3` rotatable bonds) resembles MPEP-class mGluR5 NAMs that frequently undergo rapid CYP-mediated oxidative clearance. Unbound `Cmax` vs. predicted MAO-B affinity cannot be calculated from public data.

---

### 5. Clinical Safety & Commercial Availability
- **Clinical Safety:** Oral single ascending doses in `NCT00965432` cleared initial Phase 1 tolerability to enable Phase 2 initiation (`NCT01325740`), and the Phase 2 suspension was driven by Seaside Therapeutics' financial/pipeline restructuring rather than a reported acute clinical safety signal. However, **multi-dose/chronic human safety, hERG `IC50`, DILI, and carcinogenicity data remain unpublished**.
- **CAS & Availability:** `CAS 935685-90-8` (`CID 16662948`) is **not** an FDA/EMA-approved drug and is **not** available OTC; it is supplied solely as a research chemical reagent (e.g., MedChemExpress, TargetMol, MedKoo).

---

### 6. Recommended Next Steps
1. **Biochemical Assay:** Measure human recombinant MAO-B (`CHEMBL2039`) `IC50`/`Ki` and MAO-A selectivity (`< 20 nM` MAO-B potency needed to outcompete `20.0 nM` mGluR5 activity).
2. **Computational Validation:** Run Tier 2 MD simulation to verify stable binding pose and RMSD in the MAO-B cavity.
3. **PK/Safety Triage:** Obtain microsomal stability, hepatocyte clearance, and hERG patch-clamp `IC50` before considering any in vivo dosing.