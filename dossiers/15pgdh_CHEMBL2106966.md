# Primary Audit: Piketoprofen (`CHEMBL2106966`) vs 15-PGDH (`CHEMBL1293255`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(provisional; unsuitable as `CHRONIC_DAILY_CANDIDATE` and cannot advance to systemic dosing without oral PK/hydrolysis and target potency data)*

---

## 1. Compound Identity & Commercial Availability
- **Name / Identifiers:** Piketoprofen (`CHEMBL2106966`, PubChem `CID:68801`, CAS `60576-13-8`)
- **Structure & Physicochemical Profile:** 2-(3-benzoylphenyl)-N-(4-methylpyridin-2-yl)propanamide (`Cc1ccnc(NC(=O)C(C)c2cccc(C(=O)c3ccccc3)c2)c1`), the 4-picoline amide derivative of ketoprofen (`CHEMBL571`). MW `344.4 g/mol`, XLogP `4.2`, rotatable bonds `5`, QED `0.6996`.
- **Commercial / Regulatory Status:** Marketed in Europe (e.g., Spain) as **Calmatel** (`1.8%` / `18 mg/g` topical cream, gel, and spray) for localized musculoskeletal pain and inflammation. ChEMBL lists `max_phase = 2.0`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, and `0` registered trials on ClinicalTrials.gov (`clinical_trials_count = 0`). No oral clinical formulation exists.

---

## 2. Target Novelty & In Silico Binding Assessment
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, UniProt `P15428`).
- **Literature & Assay Novelty:** **High computational novelty, zero experimental validation.** PubMed returns `0` publications linking piketoprofen to `15-PGDH`/`HPGD` (out of `8` total piketoprofen records), and ChEMBL holds `0` bioactivity records for `CHEMBL2106966` against `CHEMBL1293255`. Notably, parent acid **ketoprofen** (`CHEMBL571`) was tested against 15-PGDH in confirmatory qHTS assay `CHEMBL1614038` (`CHEMBL1201862`), showing only weak, inconclusive activity (`Potency = 25,118.9 nM` / `~25.1 uM`, `pChEMBL = 4.60`).
- **Docking & MD:** Strong predicted binding (`consensus_kcal = -10.79 kcal/mol`; `conf1 = -10.385`, `conf2 = -11.195`) with `15` contacts (`1` polar) across catalytic/cofactor-adjacent residues (`ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE210_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `MET213_A`, `NAD301_A`) and a `STABLE_BINDER` MD profile (`RMSD = 2.927 A`, `interaction = -28.28 kcal/mol`), with low similarity to known 15-PGDH actives (`max_tanimoto = 0.2466`).

---

## 3. Pharmacology, Off-Targets & Mechanistic Conflict
- **Known ChEMBL Activity:** No ChEMBL mechanism-of-action record (`mechanisms = []`). Only weak single-point screening data exist: `CHEMBL1865` (HDAC6, `3.29–39.14%` inhibition in `CHEMBL4808148`) and `CHEMBL4303835`/`CHEMBL4523582` (SARS-CoV-2 / replicase polyprotein 1ab, `<= 13.52%` inhibition).
- **Prodrug / COX-Inhibition Liability:** As an arylpropionic acid amide of ketoprofen, systemic or gut-liver first-pass amidase hydrolysis can release **ketoprofen**, a potent non-selective **COX-1/COX-2** inhibitor. Because 15-PGDH inhibition aims to **preserve/elevate endogenous PGE2** for tissue regeneration, concomitant COX-1/COX-2 inhibition by parent ketoprofen (or intact piketoprofen) would directly **antagonize PGE2 accumulation** unless intact piketoprofen selectively inhibits 15-PGDH without COX blockade or metabolic cleavage.

---

## 4. Human Oral Bioavailability (%F), Exposure & Clinical Safety
- **PK & Cmax Gap:** **No human oral `%F` or human plasma `Cmax` data exist.** Available PK literature is limited to rabbit percutaneous absorption (`PMID:3487466`, 1986). Topical Calmatel `1.8%` is designed for local tissue retention with minimal systemic exposure, so unbound plasma `Cmax` cannot be benchmarked against predicted sub-micromolar/nM affinity. High lipophilicity (`XLogP = 4.2`) and amide linkage also raise first-pass hepatic metabolism/hydrolysis uncertainty.
- **Clinical Safety:** Topically, piketoprofen has well-documented **allergic contact dermatitis** (`PMID:7774201`, `PMID:15725293`) and **photoallergic / consort photocontact dermatitis** with photopatch cross-reactivity to ketoprofen and dexketoprofen (`PMID:11016682`, `PMID:15552721`, `PMID:18186752`). Systemically, human oral MTD, hERG, DILI, and GI/renal NSAID toxicity remain uncharacterized; if hydrolyzed to ketoprofen, chronic daily dosing would carry classic NSAID gastrointestinal, renal, and cardiovascular liabilities.

---

## 5. Regimen Fit & Go/No-Go Requirements
- **Regimen Classification:** **`INTERMITTENT_PULSE_ONLY`** *(strictly conditional)*. Disqualified as `CHRONIC_DAILY_CANDIDATE` due to NSAID/ketoprofen-prodrug GI-renal-CV risks, UV photosensitization/allergic cross-reactivity, and potential COX-mediated PGE2 suppression. Not immediately `REJECTED_CLINICAL_SAFETY` because it is a marketed topical drug (`black_box_warning = 0`) lacking verified lethal systemic toxicity, but unusable orally without data.
- **Required Experiments Before Progression:**
  1. Biochemical `IC50`/`Ki` on recombinant human 15-PGDH (`UniProt:P15428`) alongside COX-1/COX-2 selectivity profiling.
  2. Human hepatocyte / plasma S9 amidase stability to quantify conversion to ketoprofen (`CHEMBL571`).
  3. Oral `%F`, unbound plasma `Cmax`, and non-clinical safety (hERG, cytotoxicity, GI tolerability) if intact 15-PGDH potency `< 1 uM` is confirmed.