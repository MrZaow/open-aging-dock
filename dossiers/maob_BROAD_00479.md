# Tier 1 Primary Audit: Aticaprant (`BROAD_00479`) vs. MAO-B (`CHEMBL2039`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** `CHRONIC_DAILY_CANDIDATE` *(conditional on experimental MAO-B IC50/Ki validation and acceptability of concurrent central kappa-opioid receptor [KOR] blockade; Phase 2/3 clinical PK supports 10 mg once-daily dosing, and Phase 3 discontinuation was due to lack of MDD efficacy rather than clinical safety toxicity).*

## 2. Compound Identity & Commercial / Regulatory Status
- **Name / Synonyms:** Aticaprant (`JNJ-67953964`, `CERC-501`, `LY2456302`)
- **Identifiers:** ChEMBL `CHEMBL1921847` (max phase 3.0) | PubChem `CID:44129648` | CAS `1174130-61-0`
- **SMILES:** `Cc1cc(C)cc([C@@H]2CCCN2Cc2ccc(Oc3ccc(C(N)=O)cc3F)cc2)c1`
- **Physicochemical Profile:** MW `418.5` g/mol, `XLogP = 5`, `6` rotatable bonds, QED `0.561`.
- **Availability:** Investigational clinical-stage small molecule (**not** FDA/EMA-approved and **not** available OTC; available commercially only as a laboratory research reagent). In March 2025, Johnson & Johnson discontinued the Phase 3 VENTURA program in major depressive disorder (`NCT06514742`, terminated) due to insufficient efficacy, while a Phase 1 adjunctive schizophrenia trial (`NCT07615426`) remains recruiting.

## 3. Target Novelty & Structural Docking Assessment (`CHEMBL2039` / UniProt `P27338`)
- **PubMed Novelty:** `0` direct PubMed records link aticaprant to **Monoamine oxidase B (MAO-B)** (`CHEMBL2039`, UniProt `P27338`) or geroprotection/aging mechanisms (`pubmed_novelty: []`), confirming high literature novelty if validated.
- **In Silico Docking:** Strong consensus score (`-11.792` kcal/mol; `conf1 = -11.165`, `conf2 = -12.419` kcal/mol) with `12` total contacts (`4` polar) and low structural similarity to known MAO-B ligands (`max_tanimoto = 0.2308`). Contacted residues (`CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`, `TYR326_A`, `TYR398_A`) map to the canonical MAO-B substrate/entrance cavity, including the gating pair (`ILE199_A`, `TYR326_A`) and aromatic cage (`TYR398_A`).
- **Missing Validation:** Molecular dynamics (`md_verdict: null`) and wet-lab MAO-B `IC50`/`Ki` enzymatic assays have **not** been performed.

## 4. Known Pharmacology & Off-Target Liability (ChEMBL)
Aticaprant is a potent, centrally penetrant, selective **kappa-opioid receptor (KOR, `CHEMBL237`)** competitive antagonist—not an established MAOI:
- **KOR (`CHEMBL237`, *Homo sapiens*):** `Ki = 0.597–0.949 nM` (`PMID:21958337`, `PMID:23360448`, `PMID:25513968`). Rodent central KOR occupancy `ED50 = 0.33 mg/kg`.
- **Mu-opioid receptor (MOR, `CHEMBL233`, *Homo sapiens*):** `Ki = 16.4–22.7 nM` (`PMID:21958337`, `PMID:23360448`).
- **Delta-opioid receptor (DOR, `CHEMBL236`, *Homo sapiens*):** `Ki = 122.0–166.0 nM` (`PMID:21958337`, `PMID:23360448`).
- **MAO-B (`CHEMBL2039`):** Zero experimental `Ki` or `IC50` records in ChEMBL.
- **Selectivity Risk:** Because aticaprant exhibits sub-nanomolar potency at KOR (`Ki < 1 nM`), any systemic dose intended to engage MAO-B will produce complete central KOR antagonism (and potential partial MOR engagement at higher exposures) unless MAO-B affinity is comparable (`< 10 nM`).

## 5. Human Pharmacokinetics vs. Predicted Affinity
- **Oral Bioavailability (`%F`):** `~25%`.
- **Clinical Dosing & Kinetics:** Rapid absorption (`tmax = 1–2 h`), linear/dose-proportional exposure across `2–60 mg`, long elimination half-life (`t1/2 = 30–40 h`), reaching steady state in `6–8 days` at the clinical `10 mg` once-daily (qd) regimen (`NCT06514742`).
- **PK/PD Gap:** Exact human unbound plasma `Cmax` and plasma protein binding (`fu`) at `10 mg` qd were not confirmed in accessible public records (given `XLogP = 5`, high protein binding is expected). Without an experimentally measured MAO-B `IC50`/`Ki` and human unbound `Cmax`, an in vivo MAO-B target-engagement margin cannot be established.

## 6. Clinical Safety Profile
- **Trial History:** Evaluated in Phase 1–3 trials (`NCT02641028` completed Phase 2, `NCT04791332` completed Phase 1, `NCT02218775` withdrawn Phase 1, `NCT06514742` terminated Phase 3, `NCT07615426` recruiting Phase 1).
- **Tolerability:** J&J reported that Phase 3 discontinuation in March 2025 was driven by insufficient efficacy rather than safety signals. In Phase 2 adjunctive MDD trials, adverse events were mostly mild-to-moderate with low discontinuation rates: headache (`~11.8%` vs `7.1%` placebo), diarrhea (`~8.2%` vs `2.4%`), nasopharyngitis (`~5.9%` vs `2.4%`), and pruritus (`~5.9%` vs `0%`).
- **Preclinical Cardiac / Organ Safety:** Preclinical hERG profiling indicates low arrhythmogenic liability (`IC50 ~78 µM`). No black-box warnings or DILI flags reported in clinical summaries, though chronic geroprotective safety (>1 year) in healthy aging cohorts remains untested.

## 7. Required Next Steps
1. Run MD stability/binding free-energy simulation (`md_verdict`) on the MAO-B (`UniProt:P27338`) docked pose.
2. Measure direct human MAO-B (and MAO-A selectivity) biochemical `IC50`/`Ki` in vitro.
3. Confirm human unbound `Cmax` at `10 mg` qd against measured MAO-B `Ki` relative to primary KOR blockade (`Ki = 0.597–0.949 nM`).