# Tier 1 Primary Audit: 6-aminochrysene (`BROAD_00094`) vs. 11β-HSD1

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** *(Disqualified from both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` regimens due to irreversible genotoxicity, DNA adduct formation, and established mammalian carcinogenicity.)*
- **Target:** Human 11-beta-hydroxysteroid dehydrogenase 1 (`11β-HSD1`, `CHEMBL4235`, UniProt `P28845`)
- **Compound:** 6-aminochrysene (`CHEMBL313154`, PubChem `CID:17534`, `CAS 2642-98-0`, historical names `Chrysenex` / `NSC 80186`, SMILES `Nc1cc2c3ccccc3ccc2c2ccccc12`)

---

## 2. Novelty & Computational Docking Profile
- **PubMed Novelty:** **0 prior publications** (`pubmed_novelty = []`) linking 6-aminochrysene to `11β-HSD1` / `HSD11B1` (`CHEMBL4235`, UniProt `P28845`).
- **Docking Summary:** Consensus score `-10.42 kcal/mol` (`conf1: -10.536 kcal/mol`, `conf2: -10.304 kcal/mol`), `max_tanimoto: 0.1552`, `QED: 0.3505`, `12` contacts (`1` polar) across `ALA172_A, ALA223_A, ALA226_A, ILE121_A, LEU126_A, NAP301_A, SER170_A, THR222_A, TYR177_A, TYR183_A` (spanning catalytic triad residues `SER170`/`TYR183` and the `NAP301` cofactor). No MD simulation data (`md_verdict: null`).
- **Structural Caveat:** `MW = 243.3 g/mol`, `XLogP = 5`, `RotatableBondCount = 0` (PubChem `CID:17534`). The rigid, planar tetracyclic polycyclic aromatic amine scaffold favors promiscuous hydrophobic stacking in lipophilic enzyme pockets rather than selective `11β-HSD1` inhibition.

---

## 3. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL313154`)
ChEMBL records (`CHEMBL313154`, `max_phase: None`, 49 bioactivities) show no confirmed `11β-HSD1` (`CHEMBL4235`) potency (`IC50`/`Ki`), while revealing broad off-target and cytotoxic qHTS hits:
- **Trypanosoma cruzi HGPRT (`CHEMBL2360`):** `Ki = 600.0 nM`
- **Plasmodium falciparum (`CHEMBL364`):** `AbsAC35 = 0.249 uM` and `1.01 uM`
- **BRCA1 expression activator (`CHEMBL5990`):** `Potency = 1995.3 nM`
- **Geminin / DNA re-replication (`CHEMBL1293278`):** `Potency = 3264.3 nM` (`20596.2 nM` in secondary screen)
- **APOBEC-3F (`CHEMBL2007626`) / HIV-1 Vpr (`CHEMBL2146310`):** `Potency = 6309.6 nM` / `3981.1 nM`
- **Cytotoxicity & stress counterscreens:** `HEK293` (`CHEMBL614818`, `15848.9 nM`), `TXNRD1` (`CHEMBL6035`, `19952.6 nM`), `Nrf2` (`CHEMBL1075094`, `23109.3 nM`), `HepG2` (`CHEMBL395`, `35481.3 nM`), and `VDR` (`CHEMBL1977`, `56234.1 nM`).

---

## 4. Human Pharmacokinetics, Bioavailability & Clinical Status
- **Clinical Trials:** `0` trials registered on ClinicalTrials.gov (`clinical_trials_count = 0`). Although BroadHub annotates it as `Phase 2` (from historical experimental oncology use as `Chrysenex` / `NSC 80186`), **no modern human clinical PK, oral bioavailability (`%F`), or unbound plasma `Cmax` data exist**.
- **Metabolic & PK Liabilities:** Very poor aqueous solubility (`XLogP = 5`, 0 rotatable bonds) and extensive first-pass/systemic bioactivation by hepatic and extrahepatic CYPs (`CYP1A2`, `CYP1B1`, `CYP2A6`, `CYP2E1`, `CYP3A4`) and `NAT1`/`NAT2` (`PMID:15728263`, `PMID:10357791`, `PMID:8674051`), alongside macromolecular and hemoglobin adduct formation. Even if systemic exposure were achieved, no safe therapeutic window exists relative to genotoxic bioactivation.

---

## 5. Clinical Safety, Genotoxicity & Carcinogenicity
6-Aminochrysene is a well-characterized **genotoxic procarcinogen and promutagenic aromatic amine**:
- **Bioactivation to Mutagens:** Activated by human cytochrome b5-stimulated `CYP1A2`/`2A6`/`2E1` (`PMID:15728263`), human `CYP1B1` (`PMID:8674051`), and `NAT1`/`NAT2` / `O`-acetyltransferases (`PMID:10357791`, `PMID:7885366`).
- **Covalent DNA Adducts Resistant to Repair:** Forms bulky `N-(deoxyguanosin-8-yl)-6-aminochrysene`, `5-(deoxyguanosin-N2-yl)-6-aminochrysene`, and `5-(deoxyguanosin-N2-yl)-1,2-dihydroxy-1,2-dihydro-6-aminochrysene` DNA lesions (`PMID:32551527`, `PMID:21114286`, `PMID:15606134`) as well as adenine-DNA adducts that resist human nucleotide excision repair (`PMID:24112095`, `PMID:32721818`).
- **In Vivo Carcinogenicity & Phototoxicity:** Induces mammary gland tumors in rats (`PMID:12119009`), mutational signatures in mammary epithelial cells (`PMID:17602172`), AhR-dependent `CYP1A1`/`1A2`/`1B1` induction in mice (`PMID:12117779`), and UVA-enhanced cytotoxicity/genotoxicity in human HaCaT keratinocytes (`PMID:16833155`).

---

## 6. CAS Verification & Commercial Status
- **CAS Number:** `2642-98-0` (verified in PubChem `CID:17534`).
- **Availability:** Sold strictly as a hazardous research/toxicology standard (cancer-suspect agent) by chemical suppliers; **not** an approved therapeutic or OTC/nutraceutical compound.