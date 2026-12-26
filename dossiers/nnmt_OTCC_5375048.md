# Primary Audit: Indole-3-acrylic acid (`OTCC_5375048` / `CHEMBL445966`) vs. NNMT (`CHEMBL2346486`, UniProt `P40261`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** `INTERMITTENT_PULSE_ONLY` (not eligible for `CHRONIC_DAILY_CANDIDATE` without human exogenous PK, oral `%F`, and chronic safety data, as it is currently a microbial metabolite / research reagent rather than a standardized OTC supplement).

## 2. Computational Binding & Target Novelty
- **Target:** Human Nicotinamide N-methyltransferase (NNMT; `CHEMBL2346486`, UniProt `P40261`).
- **In Silico Docking & MD:** Consensus score `-8.659 kcal/mol` (`conf1`: `-8.561 kcal/mol`; `conf2`: `-8.758 kcal/mol`), `12` total contacts (`3` polar) engaging `ALA168_A`, `ALA198_A`, `ALA247_A`, `ASP167_A`, `LEU164_A`, `SER201_A`, `SER213_A`, `TYR204_A`, `TYR20_A`, and `TYR242_A`. Molecular dynamics classified the complex as `STABLE_BINDER` with mean RMSD `1.217 A` and interaction energy `-24.3 kcal/mol`.
- **Scaffold & Literature Novelty:** Max Tanimoto similarity to known NNMT actives is `0.1556`, indicating high structural novelty. PubMed search for `("indole-3-acrylic acid" OR "indoleacrylic acid") AND (NNMT OR "nicotinamide N-methyltransferase")` returned **0 publications**, confirming that direct NNMT inhibition by indole-3-acrylic acid is unpublished and requires biochemical `IC50`/`Ki` validation.

## 3. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL445966`)
- **Physicochemical Profile:** `C11H9NO2`, MW `187.20` (`187.19` in PubChem CID `5375048`), ALogP `2.27` (XLogP `2.2`), TPSA `53.09 A^2`, HBD `2`, HBA `1`, rotatable bonds `2`, `0` Lipinski Ro5 violations, QED `0.71` (`0.7083`).
- **Verified ChEMBL Bioactivities:**
  - **Tryptophan 2,3-dioxygenase (TDO, `CHEMBL1075307`):** `IC50 = 18000.0 nM` (`18 uM`) in mouse P815B cells (`PMID:21726069`, `CHEMBL1811872`).
  - **Kynurenine--oxoglutarate transaminase 1 (`CHEMBL3962`):** Tested (`PMID:19338303`, `CHEMBL1138442`; no quantified `IC50`).
  - **Cholinesterases (`CHEMBL4078` AChE, `CHEMBL5763` BChE):** Inactive (`-10.03%` and `4.54%` inhibition at `2 mg/ml`, `PMID:23062825`, `CHEMBL2163249`).
- **Primary Endogenous Signaling:** Well-characterized gut-microbial tryptophan metabolite and Aryl Hydrocarbon Receptor (AhR) agonist active in the `1-100 uM` range in cellular assays (`PMID:43126872`, `PMID:43108174`, `PMID:42925394`, `PMID:42912465`), and reported to modulate renal organic anion transporters OAT1 and OAT3 (`PMID:42134511`).

## 4. Oral Bioavailability, Clinical PK & Dose Realism
- **Human PK Gap:** Endogenous indole-3-acrylic acid is synthesized in the gut lumen by commensals (e.g., *Peptostreptococcus* spp.) and absorbed into circulation at trace (nanomolar to low-micromolar) baseline levels. However, **human oral bioavailability (`%F`), first-pass glucuronidation/sulfation/glycine conjugation kinetics, half-life, and unbound plasma `Cmax` following exogenous dosing are uncharacterized**.
- **Clinical Trials:** `NCT05576038` evaluates oral tryptophan supplementation for impaired AhR signaling in celiac disease rather than direct dosing of indole-3-acrylic acid.
- **PK-Affinity Mismatch Risk:** Achieving systemic unbound concentrations comparable to typical in vitro AhR/TDO potency (`1-18 uM`) or potential NNMT inhibition via unformulated oral dosing is unproven and may require formulation or prodrug/microbiome-targeted strategies.

## 5. Safety Profile & Commercial/OTC Access
- **Safety Data:** In vitro cytotoxicity in mouse P815B cells is low (`LD50 = 400.0 uM` after 8 h MTT assay, `CHEMBL3879801`, `PMID:21726069`), and physiological levels show anti-inflammatory and barrier-protective effects (`PMID:43126872`, `PMID:43108174`). No hERG, DILI, or formal GLP/clinical toxicology datasets exist for chronic exogenous dosing; PubChem (`CID 5375048`) carries a GHS07 (Irritant) hazard pictogram, and the alpha,beta-unsaturated acrylic acid motif plus OAT1/OAT3 interaction (`PMID:42134511`) warrant caution against unsupervised chronic daily use.
- **CAS & Availability:** Confirmed CAS numbers `29953-71-7` (trans-isomer) and `1204-06-4`. Despite the `OTC/Nutra` pipeline tag, pure indole-3-acrylic acid is **not** a standard commercial OTC dietary supplement; it is widely available as a chemical reference reagent/research standard (e.g., Sigma-Aldrich, TargetMol, InvivoChem) for preclinical/biochemical testing.

## 6. Recommended Next Steps
1. Run a recombinant human NNMT (`P40261`) enzymatic `IC50`/`Ki` dose-response assay.
2. Profile AhR activation selectivity, OAT1/OAT3 inhibition, hERG, and hepatocyte metabolic stability / conjugation rates before any in vivo dosing.