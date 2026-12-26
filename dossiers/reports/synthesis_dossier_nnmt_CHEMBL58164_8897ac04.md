<!-- task_key=synthesis_dossier:nnmt_CHEMBL58164 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Synthesis Dossier: `CHEMBL58164` (`nnmt_CHEMBL58164`)

## 1. Candidate Identity & Computational Profile
- **Target:** Nicotinamide N-methyltransferase (NNMT)
- **Candidate ID:** `CHEMBL58164` | **PubChem CID:** `15168452`
- **Chemical Name:** 5-chloro-4-oxo-1,2,3,4-tetrahydroquinoline-2-carboxylic acid (a 2,3-dihydrokynurenic acid derivative; racemic/unspecified stereocenter, ChEMBL `chirality = -1`)
- **SMILES:** `O=C1CC(C(=O)O)Nc2cccc(Cl)c21` (PubChem Connectivity SMILES: `C1C(NC2=C(C1=O)C(=CC=C2)Cl)C(=O)O`)
- **Formula / MW:** `C10H8ClNO3` / `225.63 g/mol`
- **Physicochemical Properties:** ALogP `1.79` (XLogP `1.6`), TPSA `66.40 Å²`, HBD `2`, HBA `3`, Rotatable Bonds `1`, Heavy Atoms `15`, Aromatic Rings `1`, Ro5 violations `0`, QED `0.76`
- **In Silico Docking / MD Status:** Consensus docking score **`-8.671 kcal/mol`** (`tier_c_promising_followup`); molecular dynamics validation not yet performed (`md_verdict: null`, `md_rmsd_mean_A: null`).

---

## 2. Deliverable 1: Verified CAS & Commercial Vendor Sourcing (<= 1 Week Gate)
- **CAS & Stock Status:** **FAIL for <= 1-week Tier-1 off-the-shelf delivery.** `CHEMBL58164` is an early medicinal chemistry literature compound synthesized by Carling et al. (*J Med Chem* 1992, 35(11):1942–1953; `CHEMBL1126052`; DOI `10.1021/jm00089a003`; PMID `1534583`).
- **Database & Catalog Check:**
  - UniChem returned `404` for `CHEMBL58164` cross-references, and PubChem PUG-REST/PUG-View synonym lookups were rate-limited (`HTTP 429`).
  - Web catalog searches confirm no dedicated off-the-shelf CAS catalog stock with <= 1-week delivery at Tier-1 translational suppliers (MedChemExpress, Selleckchem, Cayman Chemical, Sigma-Aldrich).
- **Actionable Sourcing Path:**
  1. Query exact-structure SMILES aggregators (**MolPort**, **Mcule**) for legacy screening-library vials (1–10 mg) that may ship within 1–2 weeks.
  2. If unavailable in screening collections, commission custom synthesis (2–6 week lead time) via **Enamine**, **ChemBridge**, **Fluorochem**, or **WuXi AppTec** using SMILES `O=C1CC(C(=O)O)Nc2cccc(Cl)c21`. Request chiral resolution or enantiomer-pure synthesis if initial racemate testing confirms NNMT potency, as C2 stereochemistry is expected to modulate both target and off-target binding.

---

## 3. Deliverable 2: Clinical PK/Dose & Unbound $C_{\max}$ vs $\mathrm{IC_{50}}$ Feasibility
- **Clinical & PK Evidence Gap:** `clinical_trials_count = 0`, ChEMBL `max_phase = null`, `first_approval = null`, and `pubmed_pk_safety = []`. There are **no human PK, dosing, plasma protein binding ($f_{u,p}$), or toxicology datasets** for `CHEMBL58164`.
- **Known Off-Target Activity (Critical Liability):**
  - ChEMBL records 1 experimental bioactivity (`activity_id: 622234`, `assay_chembl_id: CHEMBL746728`): inhibition of `[3H]glycine` binding to rat **Glutamate NMDA receptor** (`CHEMBL1907608`) with **`IC50 = 6,960 nM` (`6.96 µM`, `pChEMBL = 5.16`)** (PMID `1534583`).
  - While the low MW (`225.63 g/mol`), low lipophilicity (`XLogP 1.6`), and moderate TPSA (`66.40 Å²`) suggest good passive solubility and oral developability, the carboxylate (`-COOH`) at pH 7.4 will be ionized, which may limit passive CNS penetration (potentially favorable for peripheral NNMT inhibition while reducing central NMDA antagonism, though peripheral/gut NMDA effects and active organic anion transport remain uncharacterized).
- **Feasibility & Regimen Assessment (Chronic vs. Pulse):**
  - Unbound $C_{\max}/\mathrm{IC_{50}}$ cannot be calculated until NNMT $\mathrm{IC_{50}}$ and plasma protein binding ($f_{u,p}$) are measured.
  - **Selectivity Gate:** To avoid NMDA glycine-site engagement in vivo, any translational candidate progression requires NNMT biochemical $\mathrm{IC_{50}} \ll 0.7\ \mu\mathrm{M}$ (targeting at least a **>= 10-fold selectivity window** over the `6.96 µM` NMDA receptor $\mathrm{IC_{50}}$) and confirmation of minimal brain partitioning ($K_{p,uu}$).
  - **Regimen Preference:** NNMT modulation in aging/metabolic indications generally favors chronic daily dosing, making a clean off-target margin against NMDA mandatory; if the margin is narrow (< 10-fold), `CHEMBL58164` should be treated strictly as a fragment-like scaffold (LE `0.47` at NMDA, MW `225.63`) for medicinal chemistry optimization rather than an in vivo tool.

---

## 4. Deliverable 3: Biochemical $\mathrm{IC_{50}}$ / $K_i$ Wet-Lab Assay Protocol & Counter-Screen
### Assay Principle & Reagents
- **Enzyme & Reaction:** Recombinant human **NNMT**, catalyzing methyl transfer from **S-adenosyl-L-methionine (SAM)** to **nicotinamide (NAM)** to yield **1-methylnicotinamide (1-MNA)** and **S-adenosyl-L-homocysteine (SAH)**.
- **Primary HTS/Dose-Response Format:** Homogeneous SAH detection via TR-FRET / HTRF (e.g., *AptaFluor SAH* or *Transcreener* SAH assay) in 384-well plates; run SAM and NAM near their apparent $K_m$ values to remain sensitive to both NAM-competitive and SAM-competitive binding modes.
- **Orthogonal Confirmation Format:** Direct **LC-MS/MS** quantification of **1-MNA** product formation (eliminates optical/fluorophore interference).
- **Dose-Response Design:** 10-point 3-fold serial dilution of `CHEMBL58164` (e.g., `100 µM` top concentration, `<= 1%` DMSO final, technical triplicates) to determine $\mathrm{IC_{50}}$; follow up active hits with substrate-competition matrix (varying `[NAM]` and `[SAM]`) to determine mechanism of inhibition and $K_i$.

### Reference Control Inhibitors & Assay QC
- **Positive Controls (NAM-competitive / slow-turnover):**
  - **5-amino-1MQ** (human NNMT $\mathrm{IC_{50}} \approx 1.0 - 1.2\ \mu\mathrm{M}$)
  - **JBSNF-000088** (human NNMT $\mathrm{IC_{50}} \approx 1.8 - 2.5\ \mu\mathrm{M}$; cellular U2OS $\mathrm{IC_{50}} \approx 1.6\ \mu\mathrm{M}$)
- **SAM-Pocket / Product Controls:**
  - **Sinefungin** ($\mathrm{IC_{50}} \approx 17.0\ \mu\mathrm{M}$)
  - **1-MNA** ($\mathrm{IC_{50}} \approx 24.6\ \mu\mathrm{M}$) or **SAH** ($\mathrm{IC_{50}} \approx 35.3\ \mu\mathrm{M}$)
- **Quality Control Gate:** Plate **$Z'$-factor > 0.7** (standard benchmark for NNMT AptaFluor/Transcreener assays), CV < 10%, and reference control $\mathrm{IC_{50}}$ within 2-fold of literature benchmarks.

### Counter-Screens & Go/No-Go Criteria
1. **Assay Interference Control:** No-enzyme control spiked with fixed SAH to exclude TR-FRET quenching or detection-kit inhibition, plus LC-MS/MS 1-MNA confirmation.
2. **NMDA Glycine-Site Counter-Screen (Mandatory):** `[3H]glycine` binding or patch-clamp electrophysiology against human NMDA receptor (`CHEMBL58164` benchmark: `6.96 µM` on rat NMDA).
3. **Methyltransferase Selectivity Panel:** Counter-screen against **COMT**, **DNMT1**, and **PRMT3** (benchmark selectivity panel used for 5-amino-1MQ).
- **Wet-Lab Pitch & Decision Gate:** Because `CHEMBL58164` is a compact (`MW 225.63`, `15` heavy atoms) carboxylic acid scaffold with a strong `-8.671 kcal/mol` NNMT consensus score, a single-batch acquisition (MolPort/Mcule or custom synthesis) followed by a 384-well NNMT $\mathrm{IC_{50}}$ + LC-MS/MS confirmation directly tests whether this kynurenic-acid chemotype achieves sub-micromolar NNMT inhibition. **Go criterion:** Human NNMT $\mathrm{IC_{50}} \le 1\ \mu\mathrm{M}$ (matching/beating 5-amino-1MQ) AND >= 10-fold selectivity over NMDA glycine-site and off-target methyltransferases.