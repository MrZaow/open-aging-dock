# Tier 1 Primary Audit: Sumanirole (`BROAD_04180`) vs. Nicotinamide N-methyltransferase (NNMT)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(conditionally; **unsuitable as `CHRONIC_DAILY_CANDIDATE`** for non-Parkinsonian aging use due to potent `9.0 nM` dopamine D2 full agonism and unverified NNMT IC50 / human unbound Cmax)*

---

## 2. Compound Identity & Commercial / Regulatory Status
- **Name / Code:** Sumanirole (`PNU-95666` / `BROAD_04180`)
- **Identifiers:** `CHEMBL419792` | PubChem CID `9818479` | CAS `179386-43-7`
- **SMILES:** `CN[C@@H]1Cc2cccc3[nH]c(=O)n(c23)C1`
- **Physicochemical Profile:** MW `203.24–203.25 g/mol` (`C11H13N3O`), XLogP `0.4` (ChEMBL ALogP `0.47`), PSA `49.82 Å²`, HBD `2`, HBA `3`, `1` rotatable bond, `0` Lipinski Ro5 violations, QED `0.7077` (`0.71` in ChEMBL).
- **Development & Availability:** Oral Phase 3 Parkinson's disease candidate developed by Pfizer (`NCT00058838` COMPLETED, `NCT00036218` COMPLETED, `NCT00036205` TERMINATED; `PMID: 17318839`). Clinical development was **discontinued in 2004** because Phase 3 efficacy failed to sufficiently differentiate sumanirole from existing therapies (e.g., ropinirole). It is **not** an FDA/EMA-approved prescription drug and is **not** available OTC; it is sold strictly as a research tool compound.

---

## 3. Target Novelty & In Silico Binding Assessment
- **Target:** Human Nicotinamide N-methyltransferase (`NNMT`, `CHEMBL2346486`, UniProt `P40261`).
- **PubMed Novelty:** **0 publications** link sumanirole to `NNMT` (both pre-fetched `pubmed_novelty` and direct PubMed query returned `0` hits).
- **Structural Novelty & Docking/MD:**
  - `max_tanimoto = 0.15` vs. known NNMT ligands (novel scaffold).
  - Consensus docking score: `-8.855 kcal/mol` (`conf1 = -8.662`, `conf2 = -9.048 kcal/mol`), with `12` total contacts and `2` polar contacts across active-site residues (`TYR20_A, LEU164_A, ASP167_A, ALA168_A, ALA198_A, SER201_A, TYR204_A, SER213_A, ALA247_A, ASN249_A`).
  - Molecular dynamics: `STABLE_BINDER` (`md_rmsd_mean_A = 0.979 Å`, `md_interaction_kcal = -30.44 kcal/mol`).
  - **Gap:** No experimental NNMT enzymatic `IC50` or `Ki` exists; `-8.855 kcal/mol` corresponds heuristically to sub-micromolar (~300 nM) theoretical affinity, which remains unvalidated in vitro.

---

## 4. ChEMBL Pharmacology & Off-Target Window Risk
Data for `CHEMBL419792` demonstrates potent primary CNS pharmacology far below typical repurposing thresholds:
- **Dopamine D2 receptor (`CHEMBL217`):** Full agonist with `Ki = 9.0 nM` (`PMID: 9057850`) and functional `EC50 = 165.0 nM` (`PMID: 15239663`; additional ChEMBL assays report `EC50 = 4.6–64.7 nM` and `Ki = 17.1 nM`).
- **Serotonin 5-HT1A receptor (`CHEMBL214`):** `Ki = 73.0 nM` (`PMID: 9057850`).
- **Dopamine D3 receptor (`CHEMBL234`):** `Ki = 2333.0 nM` (`PMID: 9057850`; `546–6330 nM` across ChEMBL assays).
- **Selectivity Panel (`PMID: 9057850`):** `<30%` inhibition at alpha-1, alpha-2, beta adrenergic, GABA-A, muscarinic, D1A, D4, opioid, and 5-HT2A receptors; in vivo mouse behavioral `ED50 = 0.41–0.73 mg/kg`.

**Therapeutic-Window Implication:** Sumanirole activates D2 (`Ki = 9.0 nM`) and binds 5-HT1A (`Ki = 73.0 nM`) at low nanomolar concentrations. Unless experimental NNMT `IC50` is unexpectedly potent (<`10 nM`), systemic exposures required to inhibit NNMT would heavily saturate D2 receptors, causing dose-limiting dopaminergic CNS/autonomic effects (nausea, orthostatic hypotension, somnolence, dyskinesias, impulse-control issues) unacceptable for chronic aging prophylaxis.

---

## 5. Human PK, Oral Bioavailability (%F), and Cmax Gap
- **Clinical Dosing:** Tested orally across `2–48 mg/day` in early/advanced Parkinson's disease (`PMID: 17318839`, `NCT00058838`, `NCT00036218`). Population PK followed a one-compartment model with first-order absorption/elimination and no meaningful pharmacokinetic interaction with levodopa (`PMID: 18691132` context / clinical PK summaries).
- **Missing Public PK Metrics:** Because Pfizer shelved the program in 2004 prior to regulatory approval, **absolute human oral bioavailability (`%F`), gut/hepatic first-pass extraction, plasma protein binding (`fu`), and exact human plasma `Cmax` at clinical doses are not publicly disclosed** in open literature or FDA labels. Consequently, unbound human `Cmax` cannot be quantitatively benchmarked against putative NNMT affinity.

---

## 6. Clinical & Preclinical Safety Summary
- **Cardiovascular / hERG:** Favorable; sumanirole caused only partial `hERG` potassium channel blockade at `10 uM` and did not meaningfully prolong action potential duration in canine Purkinje fibers (`PMID: 14660002`, `PMID: 16633074`).
- **DILI / Black Box / Carcinogenicity:** No FDA black-box warning (never marketed); hepatotoxicity (DILI) and carcinogenicity were not reported as discontinuation drivers (`PMID: 17318839` cites insufficient efficacy separation from ropinirole).
- **Conclusion:** Clean hERG/DILI profile rules out immediate structural-toxicity rejection, but lack of human `%F`/`Cmax` PK data, absence of biochemical NNMT `IC50/Ki`, and potent `9.0 nM` D2 agonism prevent recommending chronic daily dosing without experimental validation.

---

## 7. Key Citations
- `PMID: 9057850` (ChEMBL `CHEMBL419792` D2/D3/5-HT1A `Ki` and mouse `ED50`)
- `PMID: 15239663` (D2 functional `EC50`)
- `PMID: 14660002`, `PMID: 16633074` (hERG / cardiovascular safety up to `10 uM`)
- `PMID: 17318839`, `PMID: 18691132` (Phase 3 PD trial vs ropinirole/placebo; PK overview)
- `NCT00058838`, `NCT00036218`, `NCT00036205` (Phase 3 clinical trials)
- `CHEMBL2346486` / UniProt `P40261` (Human NNMT)