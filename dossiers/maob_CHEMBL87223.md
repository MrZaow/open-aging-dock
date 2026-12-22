# Tier 1 Primary Audit: AMINOQUINURIDE (`CHEMBL87223`) vs. MAO-B (`CHEMBL2039`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` systemic dosing)
- **Summary:** Despite strong predicted binding to human Monoamine oxidase B (MAO-B; UniProt `P27338`, `CHEMBL2039`; consensus `-11.578 kcal/mol`) and structural novelty (`max_tanimoto = 0.2963`), aminoquinuride (Surfen, CAS `3811-56-1`) is **not an approved oral systemic drug** (`first_approval = null`, `oral = false` in `CHEMBL87223`), lacks human oral bioavailability (`%F`) or plasma `Cmax` data, and acts as a promiscuous pan-glycosaminoglycan (heparan sulfate / chondroitin sulfate) antagonist that **inhibits CNS remyelination in vivo** (`PMID:29301568`) and disrupts vascular/growth-factor proteoglycan homeostasis (`PMID:39847723`).

---

## 2. Candidate & Target Profile
- **Compound:** AMINOQUINURIDE (Surfen) | `CHEMBL87223` | PubChem `CID:71166` | CAS `3811-56-1` (dihydrochloride salt CAS `5424-37-3`)
- **SMILES:** `Cc1cc(N)c2cc(NC(=O)Nc3ccc4nc(C)cc(N)c4c3)ccc2n1`
- **Physicochemical Properties:** MW `372.4 g/mol`, XLogP `2.5`, Rotatable Bonds `2`, QED `0.4202`
- **Target:** Human Monoamine oxidase B (MAO-B) | `CHEMBL2039` | UniProt `P27338`
- **Docking & Structural Contacts:**
  - Consensus affinity: `-11.578 kcal/mol` (`conf1`: `-11.319 kcal/mol`; `conf2`: `-11.837 kcal/mol`)
  - Structural novelty: `max_tanimoto = 0.2963` vs. known MAO-B ligands
  - Contacts: `12` total (`3` polar) across canonical MAO-B active-site/entrance-cavity residues (`CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU164_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`, `TYR326_A`)
  - Molecular dynamics: Not yet performed (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`)

---

## 3. PubMed Novelty & Pharmacology
- **Target Novelty (`MAO-B` / `CHEMBL2039`):** Pre-fetched `pubmed_novelty` returned `0` hits and ChEMBL contains `0` MAO-B bioactivity records (`IC50`/`Ki` unmeasured). While computational novelty against MAO-B is high (`max_tanimoto = 0.2963`), MAO-B enzymatic inhibition remains completely unvalidated experimentally.
- **Known Neurodegeneration Context:** Surfen is primarily characterized as a small-molecule antagonist of heparan sulfate (HS) and chondroitin sulfate proteoglycans (`PMID:29301568`, `PMID:41784488`). In a zebrafish tauopathy model (`PMID:29568517`, `PMID:33342432`), Surfen and oxalyl surfen reduced tau hyperphosphorylation by blocking 3-*O*-sulfated HS—not via MAO-B.
- **ChEMBL Off-Target Pharmacology (`CHEMBL87223` — 23 total nM records):**
  - `ALOX15` (`CHEMBL2903`): Potency `631.0 nM` (`pChEMBL = 6.20`)
  - Peripheral myelin protein 22 (`CHEMBL2007624`): Potency `720.8 nM`
  - Nonstructural protein 1 (`CHEMBL1293303`): Potency `1000.0 nM` (`pChEMBL = 6.00`)
  - *Plasmodium falciparum* (`CHEMBL364`): Potency `1199.5 nM` and `3793.3 nM`
  - `ALOX15B` (`CHEMBL2457`): Potency `5011.9 nM`
  - DNA polymerase kappa (`CHEMBL5365`): Potency `6309.6 nM`
  - 4'-phosphopantetheinyl transferase (`CHEMBL1293248`): Potency `7943.3 nM` (`pChEMBL = 5.10`)
  - Ubiquitin carboxyl-terminal hydrolase 1 (`CHEMBL1795087`): Potency `10000.0 nM` (`10.0 uM`)
  - RecQ-like DNA helicase BLM (`CHEMBL1293237`): Potency `14125.4 nM` (`14.13 uM`, `pChEMBL = 4.85`)
  - Menin/MLL (`CHEMBL2093861`): Potency `15848.9 nM` (`15.85 uM`, `pChEMBL = 4.80`)

---

## 4. Human PK, Oral Bioavailability & Clinical Status
- **Regulatory & Commercial Status:** Verified CAS `3811-56-1` (and dihydrochloride CAS `5424-37-3`) is sold strictly as a preclinical biochemical research reagent (e.g., Cayman Chemical, MedChemExpress, Sigma-Aldrich), **not** as an approved oral or OTC systemic medicine. In `CHEMBL87223`, `max_phase = 2.0` with `first_approval = null`, `drug_indications = []`, `oral = false`, `parenteral = false`, and `topical = false`. Historically, surfen was used in European depot insulin excipients and local/topical preparations rather than chronic systemic CNS therapy.
- **ClinicalTrials.gov Check:** The sole linked record (`NCT04362384`, Phase 3, `UNKNOWN` status) evaluates endoanal Vitamin E ovules vs. prednisolone ointment for hemorrhoids and provides no systemic human aminoquinuride PK or efficacy data.
- **Bioavailability (`%F`) & Unbound `Cmax` vs. Predicted Affinity:** No human oral `%F`, hepatic first-pass clearance, or unbound plasma/brain `Cmax` measurements exist (`pubmed_pk_safety = []`). Oral absorption of a dibasic bis-4-aminoquinoline urea is expected to be poor/variable, and systemic exposure cannot be benchmarked against any experimentally verified MAO-B `IC50`/`Ki`.

---

## 5. Clinical & Preclinical Safety Liabilities
1. **Inhibition of CNS Remyelination (`PMID:29301568`):** In a murine lysolecithin corpus callosum demyelination model, Surfen reduced inflammation in EAE but **significantly inhibited remyelination**, presenting a major mechanistic contraindication for chronic CNS aging or neurodegenerative repurposing.
2. **Pan-GAG / Vascular & Coagulation Disruption (`PMID:39847723`, `PMID:39180066`):** Tight binding to ubiquitous cell-surface heparan sulfate and heparin disrupts antithrombin-endothelial HS thromboinflammatory protection, neutralizes anticoagulant heparin, and perturbs growth-factor signaling (FGF2, VEGF).
3. **Off-Target & Missing GLP Safety Data:** Sub-micromolar/micromolar screening hits on `ALOX15` (`631 nM`), `PMP22` (`720.8 nM`), and DNA repair/epigenetic targets (`6.3–15.8 uM`), coupled with absence of formal human hERG, DILI, or ICH carcinogenicity/genotoxicity batteries (mouse i.p. LD50 ~312 mg/kg reported in vendor safety summaries), preclude safe chronic or intermittent systemic human dosing.