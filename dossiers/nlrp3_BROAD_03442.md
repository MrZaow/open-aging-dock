# OpenAgingLab Tier 1 Primary Audit: Piketoprofen (`nlrp3_BROAD_03442`)

## 1. Candidate & Target Summary
- **Compound:** Piketoprofen (`BROAD_03442`, `CHEMBL2106966`, PubChem CID `68801`, CAS `60576-13-8`)
- **Structure / Class:** 2-(3-benzoylphenyl)-N-(4-methylpyridin-2-yl)propanamide — the 4-picolineamide derivative of the arylpropionic acid NSAID ketoprofen (MW `344.4 g/mol`, `XLogP 4.2`, ChEMBL `ALogP 4.36`, `QED 0.6996`, 5 rotatable bonds).
- **Target:** Human NACHT, LRR and PYD domains-containing protein 3 (NLRP3; `CHEMBL1741208`, UniProt `Q96P20`).
- **In Silico Docking & MD:** Consensus score `-9.778 kcal/mol` (`conf1: -9.944`, `conf2: -9.612`), 11 contacts (1 polar; `ALA227_A`, `ALA228_A`, `ARG578_A`, `ASP662_A`, `ILE411_A`, `MET661_A`, `PHE410_A`, `PHE575_A`, `PHE579_A`, `PRO352_A`), low Tanimoto similarity (`0.2464`) to known NLRP3 ligands, and `STABLE_BINDER` MD profile (`RMSD 2.211 A`, interaction energy `-36.75 kcal/mol`).

## 2. Novelty & Pharmacology (PubMed & ChEMBL)
- **NLRP3 / Aging Novelty:** **Novel.** PubMed search for `piketoprofen AND (NLRP3 OR inflammasome)` returned **0 results** (only 8 total PubMed records exist for piketoprofen in Title/Abstract). By contrast, its parent scaffold ketoprofen has 3 PubMed records linked to NLRP3/inflammasome (`PMID:41053699`, `PMID:40987978`, `PMID:34852203`).
- **ChEMBL Bioactivity & Off-Targets:** `CHEMBL2106966` lists `max_phase = 2.0` (`Arthralgia`, `Myalgia`) with `0` curated mechanism records (`MECH: []`), though piketoprofen is commercially launched regionally as a topical OTC/Rx NSAID (e.g., *Calmatel*, *Picalm*). Only 7 screening bioactivities exist in ChEMBL, with **no NLRP3 or COX-1/COX-2 `IC50`/`Ki` values**:
  - `CHEMBL1865` (HDAC6, `CHEMBL4808148`): `3.29%` and `39.14%` inhibition (weak/inactive).
  - `CHEMBL4303835` (SARS-CoV-2, `CHEMBL4303101`, `CHEMBL4303122`, `CHEMBL4495565`): `0.09%–13.52%` inhibition.
  - `CHEMBL4523582` (Replicase polyprotein 1ab, `CHEMBL4495564`): `5.87%` inhibition.
- **Canonical Mechanism:** Non-steroidal anti-inflammatory drug (COX inhibitor) developed for topical musculoskeletal analgesia.

## 3. Oral Bioavailability, Human PK & Exposure vs. Affinity
- **Route & Commercial Availability:** Verified CAS `60576-13-8` is marketed regionally (e.g., Spain/Europe) exclusively as **topical** formulations (cream, gel, aerosol). ChEMBL explicitly marks `oral: False`, `parenteral: False`, and PubMed returns **0 records** for `piketoprofen AND oral`.
- **Missing Systemic PK (`%F`, `Cmax`):** Only percutaneous absorption in rabbits has been published (`PMID:3487466`, 1986). Human oral bioavailability (`%F`), oral clinical dose, and unbound plasma `Cmax` are **unreported**. Topical NSAIDs of the ketoprofen class produce minimal systemic exposure (typically `<1%–5%` of oral parent Cmax).
- **First-Pass / Metabolic Liability:** Oral administration poses potential gut/hepatic amidase cleavage of the 4-methylpyridin-2-yl amide into ketoprofen + 2-amino-4-methylpyridine, alongside poor solubility/high lipophilicity (`XLogP 4.2`). While `-9.778 kcal/mol` implies theoretical sub-micromolar (`~68 nM`) binding if well-calibrated, systemic target coverage (`unbound Cmax >> Kd/IC50`) cannot be verified without oral PK and biochemical NLRP3 `IC50`/`Kd` assays.

## 4. Clinical Safety & Regimen Classification
- **Safety Profile:** ChEMBL records `black_box_warning = 0`, `withdrawn_flag = False`, and `0` regulatory drug warnings. No hERG, DILI, or carcinogenicity flags were identified in ChEMBL or PubMed. However, human clinical literature consistently documents **allergic and photoallergic contact dermatitis** (including consort dermatitis) from topical exposure (`PMID:18186752`, `PMID:15725293`, `PMID:11016682`, `PMID:7774201`). Systemic repurposing would also carry classic NSAID COX-inhibition liabilities (GI ulceration, renal/cardiovascular toxicity) plus uncharacterized systemic toxicity of the released pyridyl-amine moiety if hydrolyzed.
- **Clinical Trials:** `0` trials on ClinicalTrials.gov.
- **Regimen Fit:** **`INTERMITTENT_PULSE_ONLY`** (conditional on experimental validation). Chronic daily systemic administration is inappropriate given uncharacterized human oral PK/amide hydrolysis and systemic NSAID COX-inhibition risks.

## 5. Audit Conclusion & Next Experiments
**Verdict:** `UNCERTAIN_NEEDS_DATA`. Piketoprofen is a structurally novel computational NLRP3 hit (`STABLE_BINDER`, Tanimoto `0.2464`) with clean regulatory warning status, but lacks experimental NLRP3 `IC50`/`Ki` data and any human oral PK (`%F`, unbound `Cmax`). Priority gating experiments: (1) recombinant NLRP3 ATPase / IL-1beta cellular `IC50` assay (in uM/nM) vs. ketoprofen control; (2) human hepatocyte/S9 metabolic stability to quantify amide hydrolysis vs. intact parent exposure.