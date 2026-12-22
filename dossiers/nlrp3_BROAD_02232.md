# Tier 1 Scientific Audit: INC-280 (Capmatinib) vs. NLRP3 (`nlrp3_BROAD_02232`)

## 1. Executive Summary & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` is clinically viable for aging/inflammaging indications).
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `CHEMBL1741208`, UniProt `Q96P20`).
- **Candidate:** `INC-280` / Capmatinib (`Tabrecta`, `CHEMBL3188267`, PubChem CID `25145656`, CAS `1029712-80-8`).

Although INC-280 shows favorable in silico binding stability at the NLRP3 NACHT pocket and high structural novelty (`max_tanimoto = 0.1905`, `0` PubMed hits linking capmatinib to NLRP3), it is a prescription-only oncology tyrosine kinase inhibitor carrying **severe/fatal ILD/pneumonitis**, **drug-induced hepatotoxicity (DILI)**, **pancreatic toxicity**, **photosensitivity**, and **embryo-fetal toxicity** warnings, alongside ultra-potent `0.13 nM` c-MET inhibition (`CHEMBL3717`) that precludes safe geroprotective repurposing.

---

## 2. Structural & Computational Profile (In Silico)
- **Docking Consensus:** `-9.74 kcal/mol` (`conf1: -9.46 kcal/mol`, `conf2: -10.02 kcal/mol`), `QED = 0.4889`, MW `412.4 g/mol`, `XLogP = 2.9`, rotatable bonds `4`.
- **Binding Pose Contacts:** `11` total contacts (`2` polar) involving NLRP3 NACHT domain residues `ALA227_A, ALA228_A, ARG351_A, ARG578_A, ASP662_A, ILE411_A, ILE574_A, MET408_A, MET661_A, PHE575_A`.
- **Molecular Dynamics:** `STABLE_BINDER` with `md_rmsd_mean_A = 2.562` A and `md_interaction_kcal = -39.16 kcal/mol`.
- **Novelty:** `max_tanimoto = 0.1905` relative to known NLRP3 ligands.

---

## 3. PubMed Novelty & ChEMBL Pharmacology
- **PubMed Novelty (`NLRP3`):** `0` peer-reviewed records found for `(capmatinib OR INC280) AND (NLRP3 OR inflammasome)` on PubMed (`pubmed_novelty: []`). No direct NLRP3 (`CHEMBL1741208` / UniProt `Q96P20`) biochemical or cellular `IC50`/`Ki` data exist in ChEMBL.
- **Primary Target (`CHEMBL3717`):** Hepatocyte growth factor receptor (`c-MET`), `IC50 = 0.13 nM` (ChEMBL `CHEMBL3188267`).
- **Kinome Selectivity:** High kinome selectivity in ChEMBL (`Kd = 30,000 nM` / `30 uM` across tested off-targets including `ABL1` `CHEMBL1862`, `ABL2` `CHEMBL4014`, and `AAK1` `CHEMBL3830`).
- **Clinical Development (`PMID:33594387`):** FDA-approved for metastatic non-small cell lung cancer (NSCLC) harboring *MET* exon 14 skipping mutations (`NCT02750215`, `NCT05642572`, `NCT05567055`, `NCT02520752`, `NCT05243641`).

---

## 4. Human Pharmacokinetics & Exposure vs. Target Affinity
Per the FDA prescribing information for Tabrecta (capmatinib):
- **Oral Absorption & Metabolism:** Oral absorption `> 70%`, `Tmax = 1–2 h`, effective elimination `t1/2 = 6.5 h`, `Vss/F = 164 L`, `CL/F = 24 L/hr`; primarily metabolized by `CYP3A4` and aldehyde oxidase (`78%` fecal recovery, `22%` urinary).
- **Clinical Exposure (`400 mg` BID):** Steady-state mean plasma `Cmax` is `~4,800–5,448 ng/mL` (`~11.6–13.2 uM`).
- **Unbound Plasma `Cmax`:** With `96%` plasma protein binding (`fu = 0.04`), unbound `Cmax,u` is `~465–528 nM` (`~0.47–0.53 uM`).
- **Pharmacodynamic Mismatch:** At `400 mg` BID, unbound exposure (`465–528 nM`) exceeds primary `c-MET` `IC50` (`0.13 nM`) by **>3,500-fold**, causing complete systemic blockade of physiological HGF/c-MET signaling (required for tissue and hepatic regeneration) before any unverified NLRP3 off-target engagement could be safely exploited.

---

## 5. Clinical Safety, CAS & Availability Assessment
- **CAS & Regulatory Status:** CAS `1029712-80-8` (`INC-280` / capmatinib). Strictly prescription-only oncology drug (not OTC).
- **FDA Label Warnings & Precautions:**
  1. **Interstitial Lung Disease (ILD) / Pneumonitis:** Severe and fatal cases reported; mandates permanent discontinuation.
  2. **Hepatotoxicity (DILI):** Grade 3/4 ALT/AST elevations; requires LFT monitoring prior to initiation, every 2 weeks for the first 3 months, and monthly thereafter.
  3. **Pancreatic Toxicity:** Clinically significant amylase/lipase elevations.
  4. **Photosensitivity:** In vivo NOAEL at `14,000 ng/mL` (`~2.9x` human clinical `Cmax`); UV avoidance required.
  5. **Embryo-Fetal Toxicity & Hypersensitivity:** Teratogenic risk requiring contraception.

**Conclusion:** Despite a clean in silico docking/MD profile and zero prior NLRP3 literature (`PMID:33594387` covers NSCLC only), capmatinib is rejected on clinical safety grounds (`REJECTED_CLINICAL_SAFETY`) due to fatal ILD/pneumonitis risk, hepatotoxicity, embryo-fetal toxicity, and sub-nanomolar c-MET kinase inhibition.