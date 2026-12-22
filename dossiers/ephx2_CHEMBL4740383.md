## Tier 1 Primary Audit: Etrumadenant (`CHEMBL4740383`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

### 1. Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `CHRONIC_DAILY_CANDIDATE` *(conditional only — requires experimental EPHX2 IC50/Ki validation and safety evaluation of chronic immunomodulation; not currently usable outside clinical trials)*

### 2. Structural & Docking Assessment
- **Identity & Physicochemical Profile:** Etrumadenant (AB928; CAS `2239273-34-6`; PubChem CID `135242184`; MW `426.5` g/mol; XLogP `1.4`; `5` rotatable bonds; QED `0.4964`).
- **Predicted EPHX2 Binding:** Consensus docking score is `-11.082 kcal/mol` (`conf1 = -11.251 kcal/mol`, `conf2 = -10.914 kcal/mol`) with `14` total contacts (`3` polar) involving `ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU408_A`, `LEU499_A`, `MET339_A`, `PHE267_A`, `PHE497_A`, `PRO268_A`, and `TRP336_A`.
- **Scaffold Novelty:** Very low structural similarity to known EPHX2 ligands (`max_tanimoto = 0.1224`), lacking the classical urea/amide sEH pharmacophore. Molecular dynamics (`md_verdict`) has not yet been run (`null`).

### 3. Literature Novelty (EPHX2 & Aging)
- **Target Novelty:** Literature searches across EuropePMC/PubMed found **zero experimental or clinical studies** linking etrumadenant (`AB928`) to `EPHX2` / soluble epoxide hydrolase (only one unrelated metabolomics review, `PMID: 39169426`, co-mentioned terms).
- **Aging Relevance:** No preclinical lifespan, healthspan, or senescence-modulation studies exist for etrumadenant; all clinical development focuses on immuno-oncology (`NCT03846310`, `NCT04791839`, `NCT05633667`, `NCT06048484`).

### 4. ChEMBL Pharmacology & Off-Target Liability
Etrumadenant is a picomolar-to-low-nanomolar **dual A2A/A2B adenosine receptor antagonist** (`CHEMBL4699449` / `PMID: 32667814`; `CHEMBL5126505`; `CHEMBL5528085`):
- **Adenosine A2a (`CHEMBL251`):** `Ki = 0.8511 nM` (`pChEMBL = 9.07`), `Ki = 1.5 nM` (`pChEMBL = 8.82`), `Kb = 1.5 nM`, `IC50 = 7.5 nM` (`pChEMBL = 8.12`).
- **Adenosine A2b (`CHEMBL255`):** `Kb = 2.0 nM`, `Ki = 3.162 nM` (`pChEMBL = 8.50`), `IC50 = 31.4 nM` (`pChEMBL = 7.50`).
- **Adenosine A1 (`CHEMBL226`):** `IC50 = 87.3 nM` (`pChEMBL = 7.06`).

**Repurposing Liability:** Any systemic concentration achieving meaningful target engagement against an unverified secondary target like EPHX2 will completely saturate A2A and A2B receptors (and partially engage A1R), driving potent systemic adenosinergic immune modulation as the dominant pharmacology.

### 5. Human PK, Oral Bioavailability & Exposure vs. Affinity
- **Oral Bioavailability & Absorption:** Orally bioavailable in humans with linear, dose-proportional PK (`PMID: 30569245`); extent of absorption is unaffected by food, though quantitative absolute human `%F` and exact plasma unbound fraction (`fu`) are not disclosed in peer-reviewed abstracts (discovered for low non-specific plasma protein binding). Eliminated hepatically via CYP3A4/UGT and P-gp.
- **Clinical Dosing & Human Cmax:** Phase 1/2 trials evaluate `75–200 mg` QD (`150 mg` QD recommended expansion dose). In ChEMBL human ADMET (`CHEMBL612558`, `CHEMBL4699449` at `75–200 mg`), `Cmax = 2748.08 nM` (`~2.75 uM`), `Tmax = 1.5–2.0 hr`, and `t1/2 = 20.0 hr`. Plasma levels `>= 1 uM` achieve `>= 90%` adenosine receptor inhibition (`PMID: 30569245`).
- **Exposure-Affinity Gap:** Although `Cmax = 2748.08 nM` is high, there is **no measured EPHX2 IC50/Ki** to establish unbound exposure margin, whereas primary A2AR/A2BR targets (`Ki = 0.85–3.16 nM`) are exceeded by ~1000-fold.

### 6. Clinical Safety & Commercial Availability
- **Safety Profile:** In a Phase 1 placebo-controlled SAD/MAD/FE study in 85 healthy volunteers (`10–200 mg` QD, `100 mg` BID; `PMID: 30569245`), AB928 was well tolerated with no SAEs or clinically meaningful alterations in adenosine-sensitive cardiovascular/physiologic parameters. Phase 1/2 oncology trials (`NCT03846310` completed; `NCT04791839`, `NCT05633667` active; `NCT06048484` recruiting; `NCT04892875` withdrawn) combine it with chemotherapy/checkpoint inhibitors, where toxicities reflect backbone regimens. No black-box warning, hERG, or DILI signal is established, but multi-year healthy-aging safety is unknown.
- **Availability:** CAS `2239273-34-6` is an investigational Phase 2 drug (not FDA/EMA approved, **not commercially or OTC available** for human use).

### 7. Recommended Next Steps
1. Run MD simulation (`md_verdict`) on the `EPHX2` (`CHEMBL2409`) complex to test stability of `ASP335`/`TRP336` interactions.
2. Measure recombinant human sEH (`EPHX2`) enzymatic `IC50` *in vitro* to determine whether potency is sub-micromolar or merely a docking false positive eclipsed by `0.85 nM` A2AR antagonism.