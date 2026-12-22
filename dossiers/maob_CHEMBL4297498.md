## Tier 1 Primary Audit: SSR-150106 (`CHEMBL4297498`) vs. Monoamine Oxidase B (`CHEMBL2039`)

### 1. Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(provisional/experimental only; NOT cleared for `CHRONIC_DAILY_CANDIDATE` until undisclosed Phase 2 PK/safety data, hERG profiling, and MAO-B substrate vs. inhibitor testing are completed; would escalate to `REJECTED_CLINICAL_SAFETY` if MAO-B-mediated bioactivation to a neurotoxic pyridinium species is observed).*

---

### 2. Compound Identity & Commercial Availability
- **Preferred Name / Codes:** SSR-150106 (`SSR150106`, `SSR150106XB`, `UNII-5WX0OAF07I`, `DTXSID1047362`, `DrugBank DB16204`)
- **Database Identifiers:** `CHEMBL4297498` | PubChem `CID 9842945` | Verified CAS: `335267-09-9` | InChIKey: `ZXXHOPNSTZKWRI-UHFFFAOYSA-N`
- **SMILES:** `FC(F)(F)c1cccc(C2=CCN(CCc3ccc4ccncc4c3)CC2)c1`
- **Physicochemical Profile:** MW `382.43 g/mol` (`C23H21F3N2`), `ALogP = 5.59` (`XLogP = 5.2`), `TPSA = 16.13 Å²`, `HBD = 0`, `HBA = 2`, rotatable bonds `4`, Lipinski violations `1` (`ALogP > 5`), `QED = 0.5851`.
- **Commercial / OTC Availability:** **Not approved and not commercially available as a prescription or OTC product** (`first_approval = null`, `dosed_ingredient = false`, `availability_type = null` in ChEMBL). Available strictly as a research chemical via specialty chemical vendors (PubChem `Chemical Vendors: true`).

---

### 3. Target Novelty & Structural Analysis (`MAO-B` / `UniProt P27338`)
- **Target:** Human Monoamine oxidase B (`CHEMBL2039`, `UniProt P27338`).
- **Literature & Database Novelty:** **Completely novel / untested against MAO-B in public repositories.**
  - PubMed queries for `SSR150106`, `SSR-150106`, `pubmed_novelty`, and `pubmed_pk_safety` returned **0 publications**.
  - ChEMBL (`CHEMBL4297498`) contains **0 bioactivity (`nM`) records** and **0 mechanism records** (including 0 records against `CHEMBL2039`).
  - Nearest ChEMBL analog (>=70% similarity) is **Xaliproden** (`CHEMBL1512580`, `78.57%` Tanimoto similarity, Phase 3 `5-HT1a` receptor agonist `CHEMBL214`), which likewise has **0 MAO-B (`CHEMBL2039`) records** in ChEMBL and **0 PubMed hits** for `xaliproden AND (MAO OR monoamine oxidase OR MPTP)`.
- **In Silico Docking vs. Validation Gap:**
  - Consensus docking score is strong (`-12.561 kcal/mol`; `conf1 = -12.261 kcal/mol`, `conf2 = -12.861 kcal/mol`, `max_tanimoto = 0.2535` vs. known MAO-B ligands), forming `13` contacts (`1` polar) with canonical MAO-B entrance/substrate-cavity gating residues (`CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU164_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`, `PRO102_A`).
  - **Missing Validation:** No MD simulation (`md_verdict = null`, `md_rmsd_mean_A = null`, `md_interaction_kcal = null`) and no experimental `IC50` or `Ki` against MAO-B exist.

---

### 4. Known Primary Pharmacology, PK, Bioavailability & Dose vs. Affinity
- **Known Clinical Pharmacology:** Developed by Sanofi as an oral anti-inflammatory / chemokine-pathway and cytokine modulator (reported to suppress TNF-α, MCP-1, CRP, SAA, and IL-6).
- **Clinical Trials (`Phase 2`):**
  - `NCT00545454` (`ACT5488`, `EudraCT 2007-00760-24`, **ACCORD-RA**): Randomized, double-blind, placebo-controlled Phase 2 trial in `79` patients with active rheumatoid arthritis (completed June 2008), testing **90 µg oral solution once daily (QD)** and **90 µg once every other day (OEQD)** for 4 weeks.
  - EU Clinical Trials Register also notes an acute surgical dental pain study evaluating a single `120 µg` oral dose.
- **PK / Oral Bioavailability (`%F`) / Unbound `Cmax` Deficit:**
  - Although `NCT00545454` listed trough plasma concentrations of SSR-150106 and its primary metabolite as a secondary endpoint, **study results were never posted (`hasResults: false`)**, and **no human oral `%F`, half-life, clearance, plasma protein binding (`fu`), or unbound `Cmax` values are published**.
  - **Dose-Exposure Reality Check:** At a clinical dose of only **`90 µg` (~235 nmol)** in an oral solution, even optimistic absorption and low clearance would yield low nanomolar total plasma concentrations, and high lipophilicity (`ALogP = 5.59`) typically implies extensive plasma protein binding (`low fu`) and substantial hepatic CYP first-pass clearance. Without published `Cmax,u` or an experimental MAO-B `Ki`/`IC50`, target engagement at tolerable human doses cannot be established.

---

### 5. Clinical Safety & Structural Alert Assessment
- **Regulatory & Clinical Safety Signals:**
  - ChEMBL reports `black_box_warning = 0`, and SSR-150106 completed a 4-week Phase 2 trial (`NCT00545454`). However, **no adverse event, DILI, ECG/QT, or tolerability tables were disclosed** on ClinicalTrials.gov (`hasResults: false`), and Sanofi discontinued further development.
  - PubChem `assaysummary` returned 404 (no public ToxCast/Tox21 `DTXSID1047362` bioassay readouts available via PubChem), and **no experimental `hERG` `IC50` is publicly available**—a notable gap given its basic tertiary amine + high lipophilicity (`ALogP = 5.59`, `TPSA = 16.13 Å²`), a classic hERG pharmacophore.
  - Analog context: `CHEMBL1512580` (Xaliproden) showed weak micromolar off-target activity in ChEMBL only at high concentrations (`USP1 CHEMBL1795087` potency `19,952.6 nM`; `APEX1 CHEMBL5619` potency `17,782.8 nM`; `BSEP CHEMBL6020` `IC50 = 117,100.0 nM`).
- **Critical Mechanistic Safety Alert (Tetrahydropyridine / MAO-B Substrate Risk):**
  - SSR-150106 contains a **`4-(3-trifluoromethylphenyl)-1,2,3,6-tetrahydropyridine`** core (`C2=CCN(...)CC2`), structurally homologous to **MPTP** (`1-methyl-4-phenyl-1,2,3,6-tetrahydropyridine`). Because **MAO-B** oxidizes MPTP-type tetrahydropyridines into neurotoxic dihydropyridinium/pyridinium (`MPP+`-like) metabolites, any strong predicted binding of SSR-150106 into the MAO-B catalytic pocket (`ILE199_A`, `CYS172_A`, `GLN206_A`) **must** be tested experimentally to distinguish benign reversible inhibition from MAO-B-catalyzed bioactivation/neurotoxicity.

---

### 6. Recommended Next Steps
1. **Biochemical MAO-B Assay (`CHEMBL2039` / `UniProt P27338`):** Determine reversible `IC50`/`Ki` AND test whether SSR-150106 is oxidized as an MAO-B substrate (LC-MS pyridinium metabolite check).
2. **Safety & PK Profiling:** Measure `hERG` `IC50`, human hepatocyte/microsomal stability, plasma protein binding (`fu`), and compare against the `90–120 µg` human clinical dose window.
3. **MD Simulation:** Run molecular dynamics to verify binding stability (`md_rmsd_mean_A`, `md_interaction_kcal`).