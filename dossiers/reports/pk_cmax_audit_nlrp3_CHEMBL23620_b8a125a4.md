<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL23620 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `CHEMBL23620` (`nlrp3_CHEMBL23620`)

## 1. Candidate Identity & Development Status
- **Candidate ID:** `nlrp3_CHEMBL23620`
- **ChEMBL ID:** `CHEMBL23620` (`max_phase: null`, `first_approval: null`, `dosed_ingredient: false`)
- **PubChem CID:** `11090400` (Catalog / screening status; no CAS registry number listed in PubChem)
- **Standard InChIKey:** `AENGNZMXXWOIGO-UHFFFAOYSA-N`
- **IUPAC Name:** `4-(morpholine-4-carbonyl)-8,16-diazapentacyclo[10.7.1.02,7.08,20.014,19]icosa-1(20),2(7),3,5,12,14(19)-hexaen-9-one`
- **SMILES:** `O=C(c1ccc2c(c1)c1c3c(cc4c1n2C(=O)CC4)CNCC3)N1CCOCC1`
- **Molecular Properties:** Formula `C23H23N3O3`, MW `389.46 g/mol`, XLogP `1.7` (ChEMBL ALogP `2.50`), PSA `63.57 Å²`, HBD `1`, HBA `5`, Rotatable Bonds `1`, Lipinski Ro5 violations `0`, QED `0.69`.

## 2. Human Dosing Regimen & Pharmacokinetic Parameters
- **Regulatory Labels (FDA/EMA):** None. `CHEMBL23620` is an unapproved preclinical medicinal chemistry compound with no OTC or clinical formulation.
- **Human Oral Dose:** None established (no human dosing reported).
- **Oral Bioavailability (%F):** Unknown / not experimentally determined in humans or animals (no PK publications indexed in PubMed/EuropePMC).
- **Plasma Protein Binding ($f_u$):** Unknown / not experimentally determined.
- **Peak Plasma Concentration ($C_{\max}$, total & unbound):** **N/A (0 nM in humans)** — no human PK data exist.
- **Half-Life ($t_{1/2}$) & BBB Penetration:** Experimental $t_{1/2}$ and brain-to-plasma ($K_{p,uu}$) data are unavailable. While physicochemical descriptors (`MW 389.46`, `PSA 63.57 Å²`, `HBD 1`, `ALogP 2.50`) fall within general oral and CNS-compatible property space, passive permeability, metabolic clearance, and P-gp efflux have not been characterized.

## 3. Target Potency Comparison, Off-Target Context & Clinical Trials
- **NLRP3 Potency vs. Human Unbound $C_{\max}$:**
  - In silico screening against NLRP3 indicates a favorable consensus score (`-9.915 kcal/mol`, `STABLE_BINDER`), but there are **0 experimental NLRP3 bioactivity records** in ChEMBL/PubChem.
  - Because human clinical exposure is **0 nM (untested in humans)**, unbound human $C_{\max}$ cannot reach any plausible sub-micromolar or micromolar NLRP3 $\text{IC}_{50}$.
- **Verified Experimental Pharmacology (Off-Target Context):**
  - The sole linked medicinal chemistry reference is **PMID `11881995`** (DOI `10.1021/jm010946z`; ChEMBL document `CHEMBL1135887`, *J. Med. Chem.* 2002: *"Substituted pentacyclic carbazolones as novel muscarinic allosteric agents: synthesis and structure-affinity and cooperativity relationships"*).
  - Across 12 ChEMBL activity records from `CHEMBL1135887`, `CHEMBL23620` acts as an allosteric ligand at **muscarinic acetylcholine receptors ($\text{M}_1$–$\text{M}_4$)** with $\log(1/M)$ affinities of `5.1` ($\text{M}_1$, ~7.9 µM), `4.71` ($\text{M}_2$, ~19.5 µM), `4.45` ($\text{M}_3$, ~35.5 µM), and `5.14` ($\text{M}_4$, ~7.2 µM), and positive cooperativity (`3.0`) with N-methylscopolamine at $\text{M}_2$ (cooperativity `0.2` at $\text{M}_1$). Thus, even if dosed systemically, micromolar concentrations carry muscarinic cholinergic off-target activity.
- **ClinicalTrials.gov Audit:** **0 studies** found (searched by compound name, `CHEMBL23620`, `CID 11090400`, and InChIKey `AENGNZMXXWOIGO-UHFFFAOYSA-N`). No aging or age-related clinical trials exist.

## 4. Conclusion & Verdict
**Verdict: `PK_LOW_EXPOSURE`**

`CHEMBL23620` (`CID 11090400`) is a preclinical catalog/literature pentacyclic carbazolone with zero human clinical data, no established oral dose, unknown `%F` and `fu`, and **no measurable human $C_{\max}$** (`0 nM` / N/A). Consequently, human unbound exposure at the NLRP3 target is unachieved and unverified, requiring foundational preclinical ADME/PK, NLRP3 biochemical/cellular $\text{IC}_{50}$ validation, and muscarinic selectivity profiling before any translational consideration.