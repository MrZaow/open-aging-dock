# Primary Scientific Audit: 6-Aminochrysene (`rock2_BROAD_00094`)

- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)*
- **Target:** Rho-associated protein kinase 2 (ROCK2) — `CHEMBL2973` / `UniProt:O75116`
- **Compound:** 6-Aminochrysene (`BROAD_00094`, `CHEMBL313154`, PubChem `CID:17534`, CAS `2642-98-0`)
- **SMILES:** `Nc1cc2c3ccccc3ccc2c2ccccc12` (MW `243.3 Da`, `XLogP = 5`, `0` rotatable bonds, `QED = 0.3505`)

---

## 1. Executive Assessment
Although 6-aminochrysene shows an apparent favorable consensus docking score (`-10.188 kcal/mol`; `conf1 = -10.394 kcal/mol`, `conf2 = -9.982 kcal/mol`; `13` contacts, `1` polar; hinge/P-loop residues `ILE98_A, ARG100_A, ALA119_A, LYS121_A, GLU140_A, MET169_A, GLU170_A, LEU221_A, ALA231_A, ASP232_A`) and high novelty relative to known ROCK2 ligands (`max_tanimoto = 0.1887`), it is **disqualified on clinical safety**. 6-Aminochrysene is a flat, lipophilic 4-ring polycyclic aromatic amine (`chrysene` core) that acts as a potent pro-mutagen and experimental animal carcinogen bioactivated by human cytochrome P450 enzymes into repair-resistant DNA adducts, alongside causing severe hemolytic anemia and urogenital organ toxicity.

---

## 2. PubMed Novelty & Target Evidence (ROCK2 / Aging)
- **ROCK2 / Aging Literature:** Pre-fetched PubMed novelty returned `0` hits, and targeted EuropePMC/PubMed searches identified **no biochemical, structural, or aging-related link** between 6-aminochrysene and ROCK2 (`CHEMBL2973` / `UniProt:O75116`).
- **Binding Plausibility:** With `0` rotatable bonds, `XLogP = 5`, and only `1` polar contact out of `13`, the predicted `-10.188 kcal/mol` score likely reflects non-specific hydrophobic $\pi$-stacking inside the kinase ATP pocket rather than selective ROCK2 inhibition. No molecular dynamics (`md_verdict: null`) or biochemical ROCK2 validation exists.

---

## 3. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL313154`)
ChEMBL records `49` bioactivities for `CHEMBL313154` (with `max_phase = None` in ChEMBL) and **zero ROCK2 activity**:
- **Non-mammalian / enzymatic hits:** *Trypanosoma cruzi* HGPRT (`CHEMBL2360`, `Ki = 600.0 nM`); *Plasmodium falciparum* (`CHEMBL364`, `AbsAC35 = 0.249 uM` and `1.01 uM`).
- **Human off-targets & DNA-stress screens:** Confirmatory qHTS hits include BRCA1 expression activation (`CHEMBL5990`, `1995.3 nM`), Geminin / DNA re-replication induction (`CHEMBL1293278`, `3264.3 nM` and `20596.2 nM`), HIV-1 Vpr (`CHEMBL2146310`, `3981.1 nM`), APOBEC-3F (`CHEMBL2007626`, `6309.6 nM`), APOBEC-3G (`CHEMBL1741217`, `17782.8 nM`), Thioredoxin reductase 1 (`CHEMBL6035`, `19952.6 nM`), Nrf2 (`CHEMBL1075094`, `23109.3 nM`), and TDP1 (`CHEMBL1075138`, `20596.2 nM`). Human HDAC6 (`CHEMBL1865`) showed `96.01%` inhibition with a commercial substrate but only `23.63–24.25%` with a custom substrate (likely assay interference).
- **Mammalian cytotoxicity:** HEK293 (`CHEMBL614818`, `15848.9 nM`), HepG2 (`CHEMBL395`, `35481.3 nM`), and Vero C1008 (`CHEMBL4303840`, `CC50 > 33000.0 nM`; SARS-CoV-2 cytopathy `IC50 = 11640.0 nM`, selectivity index `2.84`).

---

## 4. Human Oral Bioavailability (%F), PK & Exposure vs Affinity
- **Clinical Trial Status:** `clinical_trials_count = 0` on ClinicalTrials.gov. Despite BroadHub listing `Phase 2`, 6-aminochrysene is an abandoned historical experimental antineoplastic (`NSC 80186`) tested in 1960s splenomegaly/leukemia studies (`PMID:13875252`) and late-1980s Phase I IV liposomal oncology formulations (required due to poor aqueous solubility).
- **Oral %F & Human Cmax:** No validated human oral bioavailability (`%F`), standard oral clinical dose, or unbound human plasma `Cmax` exists. In isolated perfused rat liver (`PMID:983120`), blood decline reflected tissue partitioning rather than benign clearance, while oral dosing in rats induces hepatic CYPs and yields Ames-positive urinary mutagens (`PMID:15598702`). Thus, safe unbound human plasma exposure vs predicted affinity cannot be established.

---

## 5. Clinical Safety, Genotoxicity & Commercial Status
- **CYP Bioactivation & Carcinogenic DNA Adducts:** Human and rodent CYP1A/CYP1B1/CYP2B enzymes bioactivate 6-aminochrysene via *N*-hydroxylation (`N`-hydroxy-6-aminochrysene; `PMID:8330339`, `PMID:7934963`, `PMID:3664962`) and ring epoxidation (`trans`-1,2-dihydroxy-1,2-dihydro-6-aminochrysene; `PMID:8118930`, `PMID:8222062`, `PMID:3168165`). These form covalent DNA adducts (`N-(dG-8-yl)-6-AC`, `5-(dG-N2-yl)-6-AC`, `N-(dA-8-yl)-6-AC`) that resist human nucleotide excision repair (`PMID:21114286`, `PMID:24112095`, `PMID:32551527`, `PMID:32721818`, `PMID:28750166`) and induce G:C mutations (`PMID:8222062`).
- **Hematologic, Organ & Phototoxicity:** Chronic rodent studies (`PMID:5632283`) and regulatory toxicology profiles document hyperchromic hemolytic anemia, bone marrow/splenic toxicity, and bladder/renal/uterine lesions, alongside acute oral toxicity (GHS H302), hepatic microsomal enzyme inhibition (`PMID:936641`), and UVA-induced cytotoxicity/genotoxicity in human HaCaT keratinocytes (`PMID:16833155`).
- **CAS & Commercial Availability:** Verified CAS `2642-98-0` is sold **strictly as a chemical/toxicology reference reagent** (e.g., Sigma-Aldrich, Cayman Chemical, MedChemExpress); it is **not** an approved pharmaceutical, OTC drug, or dietary supplement.

---

## 6. Conclusion
Even intermittent pulse dosing (`INTERMITTENT_PULSE_ONLY`) is unacceptable for an aging/ROCK2 indication because covalent, repair-resistant DNA adduct formation carries cumulative mutagenic and carcinogenic risk. **Final Verdict: `REJECTED_CLINICAL_SAFETY`.**