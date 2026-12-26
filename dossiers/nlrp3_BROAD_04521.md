# Tier 1 Primary Audit: Tulrampator (`BROAD_04521`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `UNCERTAIN_NEEDS_DATA` | **Regimen Fit:** `CHRONIC_DAILY_CANDIDATE` *(provisional: 24–52 wk QD tolerated in elderly AD patients; pending undisclosed hERG/CYP/genotox/reprotox data & NLRP3-over-AMPA selectivity)* | **Class:** Investigational oral AMPA-PAM (**not** approved, **not** OTC, **not** generic).

## 1. Identity & Physicochemical Properties

| Field | Value | Source |
| :--- | :--- | :--- |
| Name / Synonyms | Tulrampator (`[INN]`), S 47445 / S47445, CX-1632 / CX1632 | PubChem CID `24857397` |
| CAS / UNII / DTXSID | `1038984-31-4` / `7633T9D4LN` / `DTXSID701110122` | PubChem CID `24857397` |
| ChEMBL / Origin Doc | `CHEMBL1276826` / `CHEMBL1275320` (`PMID:20839777`) | ChEMBL API |
| Formula / MW / ExactMass | `C20H17FN4O3` / `380.38 Da` (`380.4`) / `380.1285 Da` | ChEMBL / PubChem |
| InChIKey | `JHCFQXNWYDLBOG-UHFFFAOYSA-N` | PubChem |
| SMILES | `O=C1c2cc3nnn(CCc4cccc(F)c4)c(=O)c3cc2OCN1C1CC1` | Task JSON / PubChem |
| `XLogP` / `ALogP` / `TPSA` | `3.5` / `2.13` / `74.6–77.32 Å²` | PubChem / ChEMBL |
| `HBD` / `HBA` / `RotB` / `HA` | `0` / `6` / `4` / `28` (`3` arom. rings; `0` Ro5 viol.; `QED=0.693`) | ChEMBL / Task JSON |
| Unit Conversion | `1 nM = 0.3804 ng/mL`; `100 nM = 38.04 ng/mL`; `1 µM = 380.4 ng/mL` | Calculated (`380.38 Da`) |

*DB discrepancy:* ChEMBL lists `max_phase: null`, `oral: false`, and `pref_name: null` for `CHEMBL1276826`, lagging behind two completed oral **Phase 2** trials (`NCT02626572`, `NCT02805439`). Note the neutral benzotriazinone–oxazinone core with **`HBD = 0`**.

## 2. Target Novelty & Structural Assessment vs. NLRP3 (`UniProt:Q96P20`)

- **Literature novelty (EuropePMC; NCBI E-utilities returned HTTP 429):** `46` total tulrampator/S 47445/CX-1632 hits, **`0` `TITLE_ABS` hits** with `NLRP3/inflammasome/pyroptosis/IL-1/caspase-1`. Full-text search returned `4` broad reviews for `NLRP3` (`PMID:42951886`/`PMC13716902`, `PMID:40881472`/`PMC12381880`, `PMID:41583906`/`PMC12828075`, `PMID:36232725`/`PMC9569598`) plus `PMID:37124348`/`PMC10140449` for `inflammasome`; `0/5` mention either drug or NLRP3 in their abstracts (full-text XML timed out, so co-occurrence distance was not measured).
- **ChEMBL NLRP3 (`CHEMBL1741208`, `2,478` activities):** **`0` records** for `CHEMBL1276826` and **`0` records** for analogs ≥60% similarity (`CHEMBL1835471`, sim `71.6%`, activity fetch timed out; `CHEMBL1835570`, sim `66.2%`, `CD=0.2 µM` in `CHEMBL612545`, `10%` activity at `CHEMBL376`). Novel scaffold (`max_tanimoto=0.2188`), **zero experimental NLRP3 evidence**.

| Docking / Benchmark | Metric / Contacts | Structural Assessment |
| :--- | :--- | :--- |
| Tulrampator docking | `-9.265 kcal/mol` (`-9.261`, `-9.270`) | Raw `Kd ≈ 162 nM` (298 K) *if* score = true ΔG (**uncalibrated**). |
| Pocket vs. `PDB:7PZC` (`3.9 Å`) | `10/10` contacts in `5.0 Å` CRID3 (`8GI`) shell | `ALA227`, `ALA228`, `ARG578`, `ASP662`, `ILE411`, `MET408`, `MET661`, `PHE575`, `THR439`, `TYR443` (`22` shell res. total). |
| MD & contacts | `11` total / `2` polar; `RMSD=3.276 Å`; `E_int=-30.77 kcal/mol` | **`MARGINAL_BINDER`**: >3 Å drift; modest energy for 28 HA buried ligand. |
| MCC950/CRID3 (`CHEMBL3183703`) | `IC50 = 5.0–8.1 nM` (human MDM / THP-1) | Acidic diarylsulfonylurea anchors `ARG578`/Walker A; tulrampator lacks HBD/acid. |
| Dapansutrile (`CHEMBL3989943`) | `IC50 = 1,000 nM` (Phase 2) | Modest-potency neutral clinical benchmark. |

## 3. Primary & Off-Target Pharmacology (Confounding Target)

Discovered by Cortex/Servier (`PMID:20839777`; `PMID:28886144`/`PMC5590943`), tulrampator is a selective **AMPA-PAM**:
- **ChEMBL (`CHEMBL1285628`):** Rat cortical neuron AMPA current `EC2 = 0.1 µM`.
- ***Xenopus* oocytes (`PMID:28886144`):** Human hippocampal AMPA `EC50 = 7.08 µM` (`EC2X = 4.77 µM`, `Emax = 6.87×`); rat cortical `EC50 = 6.54 µM` (`EC2X = 1.53 µM`, `Emax = 7.85×`). Inactive at NMDA/kainate (`GluK2`, ≤`100 µM`). Recombinant human GluA1/2/4 `EC50 = 2.5–5.4 µM`, except **GluA4 flop `0.7 µM`**; GluA1 flop max ~9×.
- **Sub-µM HEK-293 GluA1o/GluA2i patch-clamp:** **`0.1 µM` (`100 nM`)** left-shifts glutamate `EC50` ~16× (`647 → 41 µM`) and raises peak current (`94.7 → 247 pA`), with progressive potentiation at `0.1–0.3 µM`.
- **Selectivity:** CEREP panel (~100 targets, `PMID:28886144` S1 Table) `<50%` inhib. at `10 µM` (`Ki > 10 µM`; individual entries such as hERG not readable via XML).
- **In vivo CNS:** Procognitive `0.03–0.3 mg/kg p.o.` aged mice (`PMID:29167913`), `0.3–3 mg/kg p.o.` rat NOR (`PMID:28886144`); neurotrophic/LTP/antidepressant `1–10 mg/kg p.o./i.p.` (`PMID:28769796`, `28442348`, `28603025`, `29578034`, `30980840`, `30489342`).
- **Confound risk:** Unbound brain ≥`100 nM` will strongly potentiate CNS AMPA transmission unless NLRP3 `IC50` is far below AMPA potency.

## 4. Oral Bioavailability, Human PK & Free-Concentration Math

No human Phase 1 PK (`%F`, `Cmax`, `AUC`, `Tmax`, `t1/2`, `fu`, `CL/F`, `Vd/F`, `CYP/UGT/SULT`) is publicly indexed in EuropePMC or CT.gov (`hasResults: false` on both Phase 2 studies).

| PK / Delivery Parameter | Verified Value / Status | Translational Assessment |
| :--- | :--- | :--- |
| Human oral regimen | `5`, `15`, `50 mg` tablet **QD w/ breakfast** | `NCT02626572` (24+28 wk), `NCT02805439` (8 wk); `50 mg = 0.71 mg/kg` (70 kg) |
| Solubility / formulation | **Poor aqueous solubility**; **micronized** API | Blocked GluA2 crystallization (`PMID:28886144`); dissolution-limited `%F` risk |
| Human `%F`, `Cmax`, `t1/2`, `fu` | **Undisclosed** | Critical gap; cannot confirm `Cmax,u / IC50` |
| First-pass metabolism | **Undisclosed** | `HBD=0`, no phenol/acid (low direct UGT/SULT); CYP oxidation likely |
| Rodent brain (`0.3 mg/kg p.o.`) | **Total `Cmax ≈ 0.1–0.2 µM`** (`38–76 ng/mL`) | Only published PK value (`PMID:28886144`); HED `1.7 mg` (mouse) / `3.4 mg` (rat) |
| Human BBB penetration | **Confirmed qualitatively** | CSF drug + PCC glutamate/fMRI shift in elderly (`PMID:31297437`, citing Ciuciu 2016) |

**Sensitivity — Hypothetical `Cmax,u` at 50 mg Oral QD vs. Uncalibrated `162 nM` Docking Proxy (`1 nM = 0.3804 ng/mL`):**

| Scenario Total `Cmax` | Total (`nM`) | `Cmax,u` (`fu=0.05`) | `Cmax,u` (`fu=0.10`) | `Cmax,u` (`fu=0.20`) | `Cmax,u / 162 nM` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Low (`10 ng/mL`) | `26.3` | `1.3 nM` | `2.6 nM` | `5.3 nM` | `0.008–0.03×` |
| Mid (`50 ng/mL`) | `131.4` | `6.6 nM` | `13.1 nM` | `26.3 nM` | `0.04–0.16×` |
| Moderate (`150 ng/mL`) | `394.3` | `19.7 nM` | `39.4 nM` | `78.9 nM` | `0.12–0.49×` |
| High (`500 ng/mL`) | `1,314.5` | `65.7 nM` | `131.4 nM` | `262.9 nM` | `0.41–1.62×` |

Unless human `Cmax` exceeds ~`300–500 ng/mL` with high `fu` (unlikely to avoid strong AMPA engagement, since `5 mg` QD already shifted human fMRI/NPI), NLRP3 `IC50` must be **≤`10–30 nM`** for target coverage. Formulation upgrades (ASD/lipid/phytosome) address poor solubility only *after* potency is proven.

## 5. Clinical Trials & Safety Summary

| Domain | Quantitative Evidence | Source / Flag |
| :--- | :--- | :--- |
| **Phase 2 AD (`NCT02626572`)** | `N=520` (5/15/50 mg QD vs. PBO, 24 wk + 28 wk donepezil ext); **missed primary** (`ΔADAS-Cog11` 15 mg = `-0.90`, `p=0.290`); post-hoc NPI `-2.55` at 5 mg (`p=0.023`). | `PMID:31297437`; null cognition |
| **Phase 2 MDD (`NCT02805439`)** | `N=400` actual (15/50 mg QD + SSRI, 8 wk); completed Apr 2017; **no posted results/paper**. | CT.gov (`hasResults: false`) |
| **EUCTR** | `2` entries under CID `24857397` (EudraCT IDs unresolved). | PubChem PUG View |
| **EAEs / SAEs (24 wk)** | EAE: `45.3%` (`177/391`; `46.5%`/`37.7%`/`51.5%`) vs. `50.4%` PBO (`65/129`). SAE: `5.6%` (`22/391`) vs. `5.4%` (`7/129`). Withdrawal: `4.6%` (`18/391`) vs. `3.9%` (`5/129`). | `PMID:31297437` Table 2 |
| **50 mg imbalances** | CPK↑ `4.5%` (`6/132`) vs. `3.1%` PBO; upper abdominal pain `3.0%` (`4/132`) vs. `0%` PBO; fall `2.3–3.1%` vs. `1.6%` PBO. | Minor numerical |
| **Mortality / Seizures / ECG** | Deaths: `1/391` (50 mg) vs. `1/129` PBO (ext: `2` vs. `2`). **0 seizures**. No significant lab/BP/ECG/QT diff vs. PBO. | Clean 24–52 wk elderly safety |
| **Preclinical neurotox** | Rat cortical neurons (24 h, `0.1–10 µM`): **non-toxic**; `10 µM` cut glutamate LDH **`32.2–50.9%`** (BDNF-dependent). Irwin: 0 seizures ≤`300 mg/kg` (mouse, HED `1.7 g`) & `1,000 mg/kg` (rat, HED `11.3 g`). | `PMID:28886144` |
| **hERG / DILI / Genotox / Carc. / Reprotox / CYP** | **No disclosed values** (`black_box_warning=0`, `withdrawn_flag=False`); no clinical LFT/QT signal (`N=520`). | **Data gap** |
| **Class risk (AMPA-PAM)** | Theoretical pro-convulsant liability (`PMID:31766938`, MDI-222 MEST margin `≥1,000×`); `NCT02626572` excluded epilepsy/seizure history. | Manageable class note |

## 6. IP, Lab Access & Experimental Next Steps

- **IP:** Owned by **Les Laboratoires Servier** (`PMID:28886144`): **`WO2008085506A1`**, **`US8173644`**, **`EP2144506A1`/`B1`** (`74` patent IDs in PubChem; ~2028 core expiry, verify SPC/PTE).
- **Availability:** **CAS `1038984-31-4`** sold only as a **research reagent** (`70` PubChem sources: MedChemExpress `HY-109046`, TargetMol `T17179`, Combi-Blocks, MolPort, Biosynth, AbaChemScene, DC Chemicals, InvivoChem, Alfa Chemistry). **Not OTC, not generic, not approved.**
- **Go/No-Go Experimental Gates:**
  1. **Direct NLRP3 assays (`0.01–30 µM`):** Human THP-1 / BMDM IL-1β (`LPS+nigericin/ATP`), pyroptosis, purified NLRP3 ATPase + SPR/DSF vs. MCC950 (`8 nM`) & dapansutrile (`1 µM`); NLRC4/AIM2 counter-screens. **Gate:** `IC50 ≤ 100 nM`.
  2. **ADMET & selectivity:** Human `fu,p`, `fu,brain`, kinetic solubility, MDCK-MDR1, CYP3A4/2D6/2C9, hERG IC50, and AMPA-PAM `EC50` / NLRP3 `IC50` ratio.
  3. **Human PK:** Retrieve Phase 1 SAD/MAD exposure from EUCTR/sponsor before considering in vivo repurposing.