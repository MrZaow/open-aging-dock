# Tier 1 Primary Audit: IOWH032 (`BROAD_02270`) vs. 15-PGDH (`CHEMBL1293255`)

## 1. Identity & Commercial Availability
- **Name / Identifiers**: `IOWH032` (`iOWH032`, `IOWH-032`), ChEMBL `CHEMBL4297392`, PubChem CID `135565181`, CAS `1191252-49-9`, InChIKey `DSFNLJXHXBIKDS-UHFFFAOYSA-N`.
- **Physicochemical Profile**: MW `545.19 g/mol` (`C22H15Br2N3O4`), `XLogP = 5.5` (`ALogP = 5.69`), `PSA = 97.48 Å²`, `HBD = 2`, `HBA = 6`, `6` rotatable bonds, `2` Lipinski Ro5 violations (MW > 500, LogP > 5), `QED = 0.3234`.
- **Regulatory & Commercial Status**: Investigational synthetic small molecule (`max_phase = 2` in ChEMBL), discontinued after Phase 2a cholera testing (`PMID:34793441`). Not FDA-approved and **not available OTC**; available only as a laboratory research reagent (e.g., Cayman Chemical, ApexBio, MedChemExpress, InvivoChem).

## 2. Target Novelty & Structural Binding Assessment
- **Target**: `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`, `CHEMBL1293255` (UniProt `P15428`).
- **Literature Novelty**: Zero prior linkage to `15-PGDH` / `HPGD` (`pubmed_novelty = []`; EuropePMC co-occurrence query count = `0`). Repurposing `IOWH032` for `15-PGDH` inhibition is completely novel.
- **In Silico Docking & MD**:
  - Consensus docking score: **`-10.267 kcal/mol`** (`conf1: -10.229`, `conf2: -10.305 kcal/mol`), with low structural similarity to known 15-PGDH ligands (`max_tanimoto = 0.2208`).
  - Pocket engagement: `15` contacts (`1` polar) across catalytic/cofactor-adjacent residues (`ALA140_A`, `ALA146_A`, `ASN95_A`, `GLN147_A`, `GLN148_A`, `ILE190_A`, `ILE194_A`, `LEU191_A`, `MET213_A`) and cofactor **`NAD301_A`**.
  - Molecular dynamics: **`STABLE_BINDER`** with low backbone/ligand drift (`md_rmsd_mean_A = 1.736 Å`) and favorable interaction energy (`md_interaction_kcal = -33.59 kcal/mol`).

## 3. ChEMBL Pharmacology & Off-Target Profile
- **Primary Annotated Mechanism**: Human **CFTR** chloride channel inhibitor (`CHEMBL4051`, `PMID:34793441`, `PMID:21859305`), inhibiting CFTR chloride conductance with cellular **`IC50 ≈ 1.01–6.87 µM`** and displaying ortholog-dependent CFTR potentiation/blockade (`PMID:27288484`).
- **Known Off-Targets**:
  - **SARS-CoV-2 Nsp13 helicase**: Inhibits dual ATPase/helicase activities at low `µM` concentrations by displacing nucleic-acid substrate (`PMID:38980755`); suppresses SARS-CoV-2 replication in bronchial cells at `IC50 = 4.52 µM` (`PMID:36899912`, `PMID:35456026`).
  - **HSV-1 / HSV-2**: Antiviral suppression reported at `5–20 µM` (`PMID:39205282`).
  - **ChEMBL Screening**: Weak/inactive against `HDAC6` (`CHEMBL1865`, `4.3–19.03%` inhibition) and SARS-CoV-2 primary screens (`CHEMBL4303835`, `CHEMBL4523582`, `<13%` inhibition).

## 4. Human Pharmacokinetics, Oral %F & Exposure vs. Affinity
- **Clinical Trials**: `NCT01823939` (Phase 1 SAD 30–1,000 mg / MAD up to 500 mg q8h × 3 days in healthy volunteers & 300 mg cholera PK, COMPLETED), `NCT02111304` (Phase 2 cholera, WITHDRAWN), `NCT04150250` (Phase 2a cholera CHIM, COMPLETED, `PMID:34793441`).
- **Oral Bioavailability (%F)**: Preclinical rat oral `%F ≈ 65%` (`t1/2 ≈ 5.5 h`, `Cmax ≈ 80 ng/mL` at `10 mg/kg PO`). Human absolute `%F` is **not published** in peer-reviewed literature; despite being designed for local GI luminal action, substantial systemic exposure occurs in humans at high oral doses.
- **Human Plasma Exposure & Unbound `Cmax`**:
  - In `NCT04150250` (`PMID:34793441`), oral `500 mg q8h (TID) × 3 days` (`1,500 mg/day`) yielded a mean steady-state plasma concentration of **`4,270 ± 2,170 ng/mL` (`~7.83 µM` total)** with human terminal **`t1/2 ≈ 11.5 ± 3.1 h`**.
  - Reported plasma protein binding is **`90–92%`** (PBPK-predicted human fraction unbound `fu ≈ 2.94%`, experimental range `fu ≈ 0.0294–0.10`), yielding an estimated unbound plasma concentration **`Cmax,u ≈ 230–783 nM` (`0.23–0.78 µM`)**.
- **Exposure vs. Predicted Affinity**: While `-10.267 kcal/mol` docking suggests putative sub-micromolar affinity for `15-PGDH`, no wet-lab `IC50`/`Ki` exists. At `500 mg TID`, `Cmax,u` (`0.23–0.78 µM`) approaches the lower end of human CFTR cellular `IC50` (`1.01–6.87 µM`), indicating a narrow/unproven selectivity margin without biochemical `15-PGDH` potency data.

## 5. Clinical Safety & Regimen Classification
- **Safety Data**: GLP NOAELs of `2,000 mg/kg/day` (rat) and `1,000 mg/kg/day` (dog). In humans (`NCT01823939`, `NCT04150250`, `PMID:34793441`), short-term (3-day) `500 mg TID` dosing was generally safe and well-tolerated without serious drug-related AEs.
- **Key Risks & Gaps**:
  1. **No chronic (>3-day) human safety data**; chronic systemic CFTR inhibition poses theoretical risks to airway mucociliary clearance, GI motility, and pancreatic ductal secretion.
  2. **Unpublished Phase 1 PK/safety details (`NCT01823939`)** and missing public hERG/QTc or dedicated DILI/hepatotoxicity profiles (compound contains a lipophilic dibromophenol core, `XLogP = 5.5`, 2 Ro5 violations).
  3. **Discontinued clinical asset** due to lack of cholera efficacy (`23%` non-significant stool output reduction, `PMID:34793441`).
- **Regimen Fit**: **`INTERMITTENT_PULSE_ONLY`** — only short-course (1–3 day) pulse dosing aligns with existing human tolerability (`PMID:34793441`) and avoids cumulative systemic CFTR blockade risks; unsuitable as a `CHRONIC_DAILY_CANDIDATE`.

## 6. Conclusion & Gating Experiments
**Verdict: `UNCERTAIN_NEEDS_DATA`**. `IOWH032` is a genuinely novel (`0` 15-PGDH hits), stable-binding (`-10.267 kcal/mol`, `1.736 Å` MD RMSD) Phase 2 clinical compound with measurable human plasma exposure (`4,270 ng/mL` total; `~230–783 nM` unbound at `500 mg TID`), but advancing it requires: (1) recombinant human `15-PGDH` (`P15428`) enzymatic `IC50`/`Ki` to verify potency `<100 nM` (well below CFTR `IC50 1.01–6.87 µM`), (2) hERG/cardiac and hepatocyte DILI screening, and (3) human PK dose-down-titration characterization.