# Primary Audit Dossier: Acumapimod (`maob_BROAD_00199`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Fit:** `INTERMITTENT_PULSE_ONLY`  
**Target:** Monoamine oxidase B (MAO-B) | **ChEMBL:** `CHEMBL2039` | **UniProt:** `P27338` (`AOFB_HUMAN`)  
**Compound:** Acumapimod (`BCT197` / `BCT-197`) | **ChEMBL:** `CHEMBL5314397` | **PubChem CID:** `11338127` | **CAS:** `836683-15-9` | **InChIKey:** `VGUSQKZDZHAAEE-UHFFFAOYSA-N`

---

## 1. Novelty & Structural Docking Assessment
- **Literature Novelty:** PubMed and EuropePMC queries show **zero prior publications** linking acumapimod (`BCT197`) to MAO-B (`CHEMBL2039`, `P27338`) or aging/neurodegeneration (`pubmed_novelty: []`). All clinical and preclinical literature focuses on p38 MAPK inhibition in acute exacerbations of COPD (AECOPD) (`PMID:31682162`, `PMID:33107218`).
- **Scaffold Novelty & Pose:** Acumapimod exhibits a low `max_tanimoto = 0.25` against known MAO-B ligands and a favorable drug-likeness (`QED = 0.6557`, MW `385.4 g/mol`, `XLogP = 3.4`, `5` rotatable bonds). Consensus docking reaches **`-11.589 kcal/mol`** (Conf1 `-12.123 kcal/mol`, Conf2 `-11.056 kcal/mol`) with `12` contacts (`7` polar) across canonical active-site, gating, and cofactor residues: `FAD600_A`, `ILE199_A` (cavity gating residue), `CYS172_A`, `LEU171_A`, `PHE168_A`, `ILE198_A`, `GLN206_A`, `ILE316_A`, `PHE343_A`, and `PRO102_A`.
- **Validation Gap:** Molecular dynamics (`md_verdict: null`) and biochemical MAO-B `IC50`/`Ki` measurements are absent; docking affinity alone cannot confirm functional MAO-B inhibition.

## 2. ChEMBL Pharmacology & Off-Target Liability
- **Primary Known Activity:** Acumapimod (`CHEMBL5314397`) is a potent, selective oral **p38α/β MAPK inhibitor** (`IC50 < 1 µM` against p38 MAPK) developed by Novartis and Mereo BioPharma to suppress pro-inflammatory cytokines (TNF-α, IL-6, IL-1β).
- **Off-Target Concern:** For MAO-B repurposing, potent p38 MAPK inhibition represents a major **on-target immunomodulatory liability** rather than an inert scaffold. Chronic p38 blockade risks immunosuppression and cellular tolerance/tachyphylaxis, and selectivity vs. p38α/β cannot be assumed without a head-to-head MAO-B `IC50`/`Ki` assay.

## 3. Human Oral Bioavailability, PK & Exposure vs. Predicted Affinity
- **Absorption & Bioavailability (`%F`):** Acumapimod is orally active (`10–75 mg` tested in humans), but absolute `%F` is not publicly reported. PBPK modeling (`PMID:33107218`, `PMC7825188`) indicates incomplete absorption (~`33.9%` recovered unchanged in feces) and mixed-order absorption with an absorption plateau (less-than-dose-proportional `Cmax` at higher doses). Apparent clearance is `CL/F ≈ 1.76 L/h` with a terminal half-life `t1/2 ≈ 30–35 h`.
- **Metabolism & DDIs:** Cleared predominantly via **CYP3A4** (~`97.8%` of CYP-mediated metabolism) and is a **P-glycoprotein (P-gp) substrate** (`PMID:33107218`). Despite this, Phase 1 DDI trials with azithromycin (`NCT02926326`) and itraconazole (`NCT03498170`) showed minimal systemic exposure changes (`Cmax` geometric mean ratios `106.34%` and `99.44%`; `AUC0-inf` ratios `104.2%` and `109.9%`).
- **Clinical `Cmax` vs. Target Affinity:** At a **14 mg single oral dose** in healthy males (`PMID:33107218`), mean total plasma `Cmax` was **`111–116 ng/mL`** (`~288–301 nM` at MW `385.4 g/mol`) with `AUC0-inf` of `5,954–6,029 ng·h/mL`. Human plasma `fu` is not publicly disclosed in `PMID:33107218`; assuming typical moderate-to-high binding for `XLogP = 3.4` (`fu` plausibly `0.05–0.20`), unbound plasma `Cmax` at 14 mg would be on the order of `~15–60 nM` (and higher at `75 mg`, moderated by the absorption plateau). While low-nanomolar `Ki` would be achievable in plasma if docking holds, **P-gp efflux** poses an uncharacterized barrier to **CNS/brain MAO-B** exposure (`Kp,uu` unknown).

## 4. Clinical Safety & Regimen Classification
- **Trial & Safety Record:** ClinicalTrials.gov lists 5 trials: completed Phase 1 DDI studies (`NCT02926326`, `NCT03498170`), two Phase 2 AECOPD trials (`NCT01332097`, `NCT02700919`), and one terminated Phase 2 cardiac surgery study (`NCT01336959`). In `NCT01332097` (`N=183`, `PMID:31682162`), single or repeated doses (`20 mg` or `75 mg` on Days 1 and 6) were **well tolerated**, with no hepatotoxicity/DILI signal (transaminases stable vs. placebo) and minimal/absent acneiform rash—improving on earlier p38 inhibitors.
- **Safety Boundaries & Regimen Fit (`INTERMITTENT_PULSE_ONLY`):** No FDA black-box warning exists because the compound is unapproved/investigational, and `75 mg` sits near the upper targeted safety exposure margin (`PMID:33107218`). Because all human safety data cover only short-course intermittent dosing (5–14 days), chronic daily dosing is unsupported given long `t1/2` (`30–35 h`), p38 MAPK immunosuppressive risk, and missing chronic toxicology/hERG data.

## 5. CAS & Commercial Availability
- **CAS `836683-15-9`** verified (`CID 11338127`). **Not OTC or approved**; available strictly as a research reagent (e.g., MedChemExpress `HY-16715`, Cayman Chemical `39527`).

## 6. Go/No-Go Next Steps
1. Run an in vitro human MAO-B (`P27338`) enzymatic `IC50`/`Ki` assay (plus MAO-A selectivity) to verify whether true potency is `<100 nM` vs. p38α (`IC50 < 1 µM`).
2. Assess MDCK-MDR1 / P-gp efflux ratio and brain `Kp,uu` if CNS MAO-B inhibition is intended, alongside MD simulation (`100+ ns`) of the `FAD600_A`/`ILE199_A` pose.