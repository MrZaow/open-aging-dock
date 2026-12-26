<!-- task_key=synthesis_dossier:nnmt_CHEMBL107280 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Translational Synthesis Dossier: `nnmt_CHEMBL107280`

**Target:** Nicotinamide *N*-methyltransferase (`NNMT`, human ChEMBL `CHEMBL2346486`)  
**Candidate:** `CHEMBL107280` — *(E)*-*N*-ethyl-3-[3-(trifluoromethyl)phenyl]prop-2-enamide  
**SMILES:** `CCNC(=O)/C=C/c1cccc(C(F)(F)F)c1` | **InChIKey:** `FCIHMGBPVMONLW-VOTSOKGWSA-N`  
**Docking Consensus:** `-8.641 kcal/mol` | **MD Verdict / RMSD:** Not run (`null`) | **Queue:** `tier_c_promising_followup`

---

## 1. Verified Identifiers & Commercial Vendor Sourcing (<= 1 Week Delivery)

| Identifier / Property | Verified Value | Source |
| :--- | :--- | :--- |
| **ChEMBL ID** | `CHEMBL107280` | ChEMBL API |
| **PubChem CID** | `6435514` | UniChem (`src_id: 22`) |
| **CAS Registry Number** | `64380-26-3` (*(E)*-isomer); cross-ref `93040-60-9` | Web search / NCI Cactus |
| **Formula / MW** | `C12H12F3NO` / `243.23 g/mol` | ChEMBL API |
| **Physicochemical Profile** | `ALogP = 2.85`, `TPSA = 29.10 Å²`, `HBD = 1`, `HBA = 1`, `RotB = 3`, `Ro5 = 0`, `Ro3 = Y`, `QED = 0.81` | ChEMBL API |

### Sourcing Assessment & <= 1 Week Delivery Plan
- **Catalog Status:** `CHEMBL107280` (`max_phase: null`) is **not** a standard pre-packaged bioactive catalog item at MedChemExpress, Selleckchem, or Cayman Chemical.
- **Recommended Sourcing Channel:** Query screening-library and building-block aggregators (**MolPort**, **Mcule**, **Enamine**, **ChemBridge**, **Ambinter**, **Sigma-Aldrich** building blocks) by **CAS `64380-26-3`** and InChIKey `FCIHMGBPVMONLW-VOTSOKGWSA-N`.
- **<= 1 Week Delivery Gate:** Rapid delivery (3–7 business days) is only achievable if an **in-stock US/EU screening lot** is confirmed prior to PO; custom/make-on-demand lots typically require 2–4 weeks. Require a COA confirming **>= 95% purity (LC-MS/HPLC)** and ***(E)*-alkene geometry** (`1H NMR` coupling constant $J \approx 15\text{–}16\text{ Hz}$) before assay deployment. *(Fallback: 1-step EDC/HATU amide coupling from commercially abundant (E)-3-(trifluoromethyl)cinnamic acid and ethylamine.)*

---

## 2. Clinical PK, Dose & Unbound $C_{\max}$ vs $\text{IC}_{50}$ Feasibility

### Empirical Evidence Inventory
- **Target Activity (`NNMT`):** `0` ChEMBL bioactivity records; `0` clinical trials; no measured human or rodent $\text{IC}_{50}$, $K_i$, $f_{u,p}$, or PK parameters exist.
- **Preclinical In Vivo Toxicology / CNS Pharmacology (`CHEMBL1123065`, PMID `3965710`, Houlihan et al., *J Med Chem* 1985, DOI `10.1021/jm00379a007`):**
  - **Rat (i.p.) $\text{LD}_{50}$:** `333.3 mg/kg` (2 h post-dose, male Royal Hart Wistar rats)
  - **Mouse (i.p.) ataxia $\text{ED}_{50}$:** `90.0 mg/kg`
  - **Mouse (i.p.) loss of righting reflex $\text{ND}_{50}$ / hexobarbital re-induction $\text{RD}_{50}$:** `> 75.0 mg/kg`

### Feasibility Check (Unbound $C_{\max}/\text{IC}_{50}$ & Chronic vs Pulse Regimen)
1. **Unbound $C_{\max}$ vs $\text{IC}_{50}$:** Cannot be established without wet-lab $\text{IC}_{50}$ and mouse/human PK ($C_{\max}$, $t_{1/2}$, $f_{u,p}$). To achieve a >= 10-fold systemic safety margin below the mouse CNS ataxia $\text{ED}_{50}$ (`90 mg/kg` i.p.), `CHEMBL107280` will likely require **sub-micromolar NNMT potency ($\text{IC}_{50} \le 0.5\text{–}1.0\ \mu\text{M}$)** and high free fraction/low metabolic clearance.
2. **BBB / CNS Liability:** Low MW (`243.23`) and low TPSA (`29.10 Å²`) strongly favor passive BBB permeation, matching the documented rodent CNS sedation/ataxia profile (PMID `3965710`). This is a major liability for **chronic** peripheral metabolic/aging indications (e.g., adipose/liver NNMT inhibition).
3. **Electrophilic Linker Flag:** The $\alpha,\beta$-unsaturated cinnamamide (`-CH=CH-C(=O)NH-`) is a potential weak Michael acceptor; non-specific thiol reactivity must be excluded before *in vivo* dosing.
4. **Regimen Recommendation:** **Not ready for chronic daily dosing.** Prioritize **acute biochemical/cellular validation first**, followed (if potent) by **intermittent/pulse dosing** or peripheral-restriction SAR (raising TPSA > 70 Å² or adding polar/HBD groups) rather than chronic systemic administration of this unmodified CNS-penetrant scaffold.

---

## 3. Biochemical $\text{IC}_{50}/K_i$ Assay Protocol & Wet-Lab Pitch

### Primary Assay Format (96/384-Well Plate)
- **Enzyme:** Recombinant full-length human NNMT (`residues 1–264`, *E. coli* BL21(DE3) expression, cf. ChEMBL assays `CHEMBL4028398` / `CHEMBL2350640`), titrated to linear initial velocity (~10–50 nM).
- **Substrates / Cofactor:** **Nicotinamide (NA)** + **S-adenosyl-L-methionine (SAM)** balanced near $K_m$ for $\text{IC}_{50}$ screening; perform $3 \times 3$ matrix titrations across $[S]/K_m$ (`0.5×`, `1×`, `4×` $K_m$ for NA and SAM separately) to determine $K_i$ and competitive vs non-competitive mode.
- **Reaction & Buffer:** Standard Tris/PBS-based methyltransferase reaction buffer (pH 7.4–7.5, supplemented with DTT/BSA as compatible with coupled detection); **30 min pre-incubation** of enzyme + compound (10-point 3-fold dilution, `100 µM` to `5 nM`, `<= 1%` final DMSO) followed by **20–60 min substrate reaction** (per `CHEMBL4028398` / `CHEMBL4188597`).
- **Readout (Primary + Orthogonal):**
  - **Primary:** **MTase-Glo™ Methyltransferase Assay (Promega)** or **SAHH-coupled fluorescence assay** quantifying **S-adenosyl-L-homocysteine (SAH)** formation.
  - **Orthogonal Confirmation:** **LC-MS/MS** direct quantitation of **1-methylnicotinamide (MNA)** product (eliminating optical/coupled-enzyme artifacts, per PMID `29483571`).

### Controls, Quality Gate ($Z'$-Factor) & Counter-Screens
- **Reference Positive Controls:**
  - **JBSNF-000088** (6-methoxynicotinamide; benchmark hNNMT $\text{IC}_{50} = 1.8\ \mu\text{M}$ biochemical / `~2.4 µM` LC-MS/MS, mNNMT $\text{IC}_{50} = 5.0\ \mu\text{M}$; PMID `29483571`).
  - **5-Amino-1MQ** (5-amino-1-methylquinolinium; hNNMT $\text{IC}_{50} \approx 1.2\text{–}2.3\ \mu\text{M}$).
- **Plate QC ($Z'$-Factor):** Enforce **$Z' \ge 0.50$** (benchmark NNMT HTS/FP assays achieve **$Z' = 0.76$**), CV < 10%, and reference $\text{IC}_{50}$ within 2-fold of historical mean.
- **Mandatory Counter-Screens:**
  1. **Coupled-Enzyme Artifact Check:** MTase-Glo / SAHH reagents spiked with exogenous SAH (no NNMT) up to `100 µM` test compound.
  2. **Reversibility & Thiol Reactivity:** 0 min vs 30 min pre-incubation $\text{IC}_{50}$ shift + LC-MS **glutathione (GSH) adduct assay** to flag covalent cinnamamide reactivity.
  3. **Selectivity Panel:** **INMT** (human indolethylamine *N*-methyltransferase, `CHEMBL2131`) and **COMT/PNMT**.

### Wet-Lab Go/No-Go Pitch
Because `CHEMBL107280` is an unvalidated, low-MW fragment-like hit (`QED = 0.81`, `Ro3 = Y`) with documented rodent CNS ataxia (`ED50 = 90 mg/kg` i.p.), invest only in a **low-cost 1-plate MTase-Glo $\text{IC}_{50}$ + SAHH counter-screen** (~1–2 mg in-stock lot via CAS `64380-26-3`). **Go criteria to advance to LC-MS/MS MNA & cellular/PK follow-up:** hNNMT $\text{IC}_{50} \le 1.0\ \mu\text{M}$ (beating JBSNF-000088 at `1.8 µM`), non-reactive in GSH/0-vs-30 min TDI checks, and >10-fold selectivity over INMT.