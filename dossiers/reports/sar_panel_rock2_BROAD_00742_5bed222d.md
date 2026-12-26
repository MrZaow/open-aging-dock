<!-- task_key=sar_panel:rock2_BROAD_00742 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-pro) -->

# Tier 8 SAR Panel Dossier: BMS-626529 (Temsavir) × Human ROCK2 (`CHEMBL2973`)

**Task:** `sar_panel:rock2_BROAD_00742` | **Verdict:** `SAR_PANEL_READY` | **Queue:** `tier_c_promising_followup`  
**Parent Hit:** **BMS-626529 (temsavir)** — `CHEMBL3301620`, PubChem CID `11317439`, CAS `701213-36-7` (active moiety of FDA-approved HIV-1 gp120 attachment inhibitor prodrug **fostemsavir / BMS-663068**, Rukobia®, `CHEMBL3301594`)  
**Target:** Human Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, UniProt `O75116`, 1,388 aa; kinase domain `92–354`; 20,284 ChEMBL activities; **0** recorded kinase or ROCK2 activities for `CHEMBL3301620`)  
**In Silico Profile:** Consensus docking `-10.004 kcal/mol` | MD `STABLE_BINDER` (RMSD `1.388 Å`, interaction `-20.59 kcal/mol`) | `max_tanimoto` vs known ROCK2 ligands `0.2247` | QED `0.3448`  

> **API Verification Note (Transparency):** PubChem PUG REST returned `HTTP 429 Too Many Requests` during both orchestrator pre-fetch and live retries from this IP. Accordingly, PubChem CIDs, CAS numbers, and InChIKeys were cross-verified via **Wikidata SPARQL (`P662`/`P231`/`P235`/`P592`)** and indexed NCBI/vendor records, while canonical/isomeric SMILES, formulas, MW, **ALogP** (in lieu of PubChem XLogP), TPSA, HBD/HBA/RTB, QED, and **ECFP4/Morgan Tanimoto** similarities were live-verified via **ChEMBL REST API**. All human PK/safety data derive from live **OpenFDA (Rukobia® label)** and **ChEMBL** queries; PDB contacts derive directly from **RCSB PDB** atomic coordinates.

---

## 1. Structural Context: A Non-Hinge ROCK2 Pose Anomaly

Mapping the 10 docked contact residues onto UniProt `O75116` and comparing directly against co-crystallized human ROCK2 kinase domain structures (**`PDB:6ED6`**, 2.86 Å, ligand `J0P`, `PMID:30384606`; **`PDB:8X92`**, 2.20 Å, ligand `YEW`) exposes a critical mechanistic feature (note: classic `PDB:2ESM` is **ROCK1**, UniProt `Q13464`, not ROCK2):

| Kinase Subregion (`O75116`) | Residues (`O75116` Sequence) | `PDB:6ED6` (≤4.5 Å) | `PDB:8X92` (≤4.5 Å) | `BMS-626529` Docked | Mechanistic Implication |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **P-loop (ATP Gly-rich)** | `I98, R100, G101, A102, F103` (`98–106`) | Yes (`F103(N)` 3.05 Å) | Yes (`F103(N)` 2.83 Å) | **Yes (5/5)** | Core roof/selectivity clamp (`F103` drives isoform effects) |
| **β3 / Catalytic Lys** | `K121, L123` (`YAMK121LL`) | Yes (`K121(NZ)` 2.87 Å) | Yes (`K121(NZ)` 2.72 Å) | **Yes (2/2)** | Polar/H-bond anchor & hydrophobic floor |
| **αC-Adjacent Pocket** | `F136` (N-term to `E140`) | Yes (`F136` 4.15 Å) | Yes (`F136` 3.61 Å) | **Yes** | Back-pocket aromatic packing wall |
| **Gatekeeper & Hinge** | `M169, E170, Y171, M172` | **Yes (`M172(N)` 2.86 Å; `E170(O)` 3.33 Å)** | **Yes (`M172(N)` 2.96 Å; `E170(O)` 3.20 Å)** | **ABSENT (0/4)** | **Major deviation from canonical ATP-competitive ROCK2 inhibitors** |
| **Catalytic Loop (`KPD`)** | `D218` (2 aa past `D214`) | No | No | **Yes** | Unique polar/electrostatic contact |
| **DFG Motif** | `D232` (`D232FG`) | Yes (`D232(CB)` 3.16 Å) | Yes (`D232(CB)` 3.51 Å) | **Yes** | Mg²⁺-loop anchor; steric sensitivity site |

**Interpretation:** `BMS-626529` lacks the classic isoquinoline/indazole/pyridine hinge pharmacophore (explaining `max_tanimoto = 0.2247`). The docked pose instead bridges the **P-loop (`I98–F103`)**, **catalytic lysine (`K121–L123`)**, **αC wall (`F136`)**, **catalytic loop (`D218`)**, and **DFG (`D232`)**. Because omitting the hinge (`E170`/`M172`) carries elevated **false-positive docking risk**, the experimental SAR panel below is intentionally constructed to **either validate this non-hinge binding mode or rapidly falsify it**.

---

## 2. Primary 6-Compound Experimental SAR Panel

| Role | Name | PubChem_CID | CAS | MW | Structural Delta | Hypothesis |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (`REF`)** | BMS-626529 (Temsavir) | 11317439 | 701213-36-7 | 473.49 | Baseline (`4-OMe`, `7-(3-Me-1,2,4-triazol-1-yl)` 6-azaindole, oxoacetyl-benzoylpiperazine) | Anchors baseline ROCK2 `IC50`/`Ki`; predicted to bridge P-loop (`I98–F103`), `K121/L123`, `F136`, `D218`, and `D232` without hinge `M172` contact |
| **Analog 1 (`C7-vector`)** | BMS-488043 | 507806 | 452296-83-2 | 422.44 | `C7-(3-Me-1,2,4-triazol-1-yl) → C7-OCH3` (`ΔMW −51.05 Da`, HBA `8→6`) | Tests whether the planar `C7` triazole is required for π-stacking / H-bond / cation-π engagement with `PHE103`, `ARG100`, or `LYS121` vs a compact H-bond acceptor |
| **Analog 2 (`C4 + triazole vector`)** | BMS-585248 | 11193463 | 619331-12-3 | 447.43 | `C4-OCH3 → C4-F`; `C7-(3-Me-1,2,4-triazol-1-yl) → C7-(1,2,3-triazol-1-yl)` (`ΔMW −26.06 Da`) | Probes `C4-OMe` oxygen lone-pair / steric fit against `ILE98–ALA102–PHE103` P-loop and sensitivity to `C7` triazole `C3-Me` deletion + `N4→N3` acceptor shift |
| **Analog 3 (`N-walk + C7-del + linker`)** | BMS-378806 (BMS-806) | 5495818 | 357263-13-9 | 406.44 | `6-azaindole (N6) → 7-azaindole (N7)`; `C7 → H`; piperazine `2-(R)-Me` (`ΔMW −67.05 Da`) | Multi-vector test: probes `N6` acceptor loss (shifted to `N7` ortho to `N1-H`), complete `C7` deletion, and `(R)-Me` dihedral locking near `LEU123`/`ASP218`/`PHE136` |
| **Analog 4 (`East-west terminal vector`)** | BMS-599793 (DS003)† | 5279835 | 676489-50-2 | 478.51 | `C7 → pyrazin-2-yl` (C-linked); benzoylpiperazine → `4-(cyano(phenyl)methylene)piperidine` (`ΔMW +5.02 Da`) | Replaces benzoyl `C=O` acceptor and `N4` amide with rigid vinylogous nitrile (`=C(CN)Ph`) + `C7` pyrazine; probes terminal pocket (`F136`/`D218`/`D232`) H-bond vs hydrophobic vector |
| **Negative Control (`NEG_CTRL`)** | Fostemsavir (BMS-663068)‡ | 11319217 | 864953-29-7 | 583.50 | `N1-H → N1-CH2OPO3H2` (`ΔMW +110.01 Da`, dianionic `−2` at pH 7.4) | **Key polar/steric abrogation:** caps 6-azaindole `N1-H` donor and installs bulky dianion, predicted to clash/repel `ASP232`/`ASP218` or `PHE103`/`LEU123` (`≥100×` cliff) |

†*Stock note:* `BMS-599793` (`DS003`) vendor stock fluctuates (MedKoo/MCE/custom synthesis). If backordered, substitute **BMS-818251** (CAS `2974489-09-1`, `C29H26N6O5S`, MW `570.62`, **in-stock** MCE HY-125183, MedKoo, ProbeChem; `PMID:40863730`; no verified PubChem CID yet), which similarly replaces benzoylpiperazine with `4-(cyano(phenyl)methylene)piperidine` and extends `C7` to `thiazole-2-carboxamide-hydroxyethyl`.  
‡*Assay QC requirement:* Fostemsavir **must** be assayed in **alkaline-phosphatase (ALP)-free purified biochemical ROCK2 buffer** with LC-MS confirming `<1%` hydrolysis to temsavir over incubation time (residual phosphatase will artificially restore activity!).

### 2.1 Verified Structures, Descriptors, and Commercial Sourcing

| Name | ChEMBL ID | Formula | ALogP* | TPSA (Å²) | HBD/HBA/RTB | QED | ECFP4 Tan | Verified InChIKey / Canonical SMILES & Vendors |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **BMS-626529** | `CHEMBL3301620` | `C24H23N7O4` | 1.63 | 126.31 | 1 / 8 / 5 | 0.34 | 1.000 | `QRPZBKAMSFHVRW-UHFFFAOYSA-N`<br>`COc1cnc(-n2cnc(C)n2)c2[nH]cc(C(=O)C(=O)N3CCN(C(=O)c4ccccc4)CC3)c12`<br>*Vendors:* Selleckchem, MCE, Cayman, Sigma-Aldrich |
| **BMS-488043** | `CHEMBL238103` | `C22H22N4O5` | 1.75 | 104.83 | 1 / 6 / 5 | 0.50 | 0.708 | `DBPMWRYLTBNCCE-UHFFFAOYSA-N`<br>`COc1ncc(OC)c2c(C(=O)C(=O)N3CCN(C(=O)c4ccccc4)CC3)c[nH]c12`<br>*Vendors:* MCE (`HY-14135`), TargetMol (`T30527`), Sigma-Aldrich |
| **BMS-585248** | `CHEMBL236995` | `C22H18FN7O3` | 1.45 | 117.08 | 1 / 7 / 4 | 0.37 | 0.560 | `YILIMUKOYIOIAY-UHFFFAOYSA-N`<br>`O=C(C(=O)N1CCN(C(=O)c2ccccc2)CC1)c1c[nH]c2c(-n3ccnn3)ncc(F)c12`<br>*Vendors:* MCE (`HY-13829`), TargetMol, AdooQ |
| **BMS-378806** | `CHEMBL337301` | `C22H22N4O4` | 2.13 | 95.60 | 1 / 5 / 4 | 0.53 | 0.463 | `OKGPFTLYBPQBIX-CQSZACIVSA-N`<br>`COc1ccnc2[nH]cc(C(=O)C(=O)N3CCN(C(=O)c4ccccc4)C[C@H]3C)c12`<br>*Vendors:* Selleckchem, MCE, Sigma-Aldrich |
| **BMS-599793** | *(not indexed)* | `C27H22N6O3` | N/D | N/D | N/D | N/D | N/D | `COc1cnc(-c2cnccn2)c3c1c(c[nH]3)C(=O)C(=O)N4CCC(=C(C#N)c5ccccc5)CC4`<br>*Vendors:* MedKoo / MCE (fluctuating stock; backup `BMS-818251`) |
| **Fostemsavir** | `CHEMBL3301594` | `C25H26N7O8P` | 1.17 | 182.21 | 2 / 11 / 8 | 0.17 | 0.641 | `SWMDAPWAQQTBOG-UHFFFAOYSA-N`<br>`COc1cnc(-n2cnc(C)n2)c2c1c(C(=O)C(=O)N1CCN(C(=O)c3ccccc3)CC1)cn2COP(=O)(O)O`<br>*Vendors:* Selleckchem, MCE, Cayman, Sigma-Aldrich |

*\*ALogP, TPSA, HBD/HBA/RTB, QED, and ECFP4 Tanimoto computed via ChEMBL API; N/D = not yet indexed in ChEMBL/Wikidata (formula & MW verified stoichiometrically).*

### 2.2 Tier-2 Orthogonal Controls, Single-Point MMPs & Assay Benchmarks
- **Second Neg-Ctrl (backup):** `BMS-663749` free acid (`CHEMBL2219875`, CID `11341586`, CAS `864953-33-3`, MW `532.45`, Tan `0.481`; commercial lysine salt `CHEMBL2165861`, CID `73425508`, CAS `864953-34-4`) — double perturbation (`C7-OMe + N1-CH2OPO3H2`).
- **Cellular-Safe Neg-Ctrl (1-step synthesis):** *N1-methyl temsavir* (via `NaH/MeI` from commercial BMS-626529) — non-ionizable, non-hydrolyzable control removing phosphatase confounding for cell-based pMYPT1/pMLC assays.
- **Single-Point Synthesis MMPs (ChEMBL literature, `PMID:23360431`, `PMID:29271653`, `PMID:34992041`):** `CHEMBL2332338` (pure `C4-OMe→F`, MW `461.46`, Tan `0.788`), `CHEMBL4104608` (pure triazole `C3-Me→H`, MW `459.47`, Tan `0.776`), `CHEMBL5204063` (pure `C7-H`, MW `392.42`, Tan `0.580`).
- **ROCK2 Assay Positive Controls (ChEMBL `CHEMBL2973`):** **Belumosudil** (`CHEMBL2005186`, `IC50 = 60–105 nM`, `Ki = 100–105 nM`, ROCK2-selective), **Ripasudil** (`CHEMBL3426621`, `IC50 = 3.8–19 nM`, `Ki = 330 nM`), **Fasudil** (`CHEMBL541388`, `IC50 = 508.8 nM`), **Y-27632** (`CHEMBL1994526`, `Ki = 79.43 nM`).

---

## 3. Falsifiable Potency-Cliff Hypothesis & Decision Tree

**Primary Hypothesis (Non-Hinge P-Loop / `K121` / `D218` / `D232` Clamp):**  
BMS-626529's predicted stability (`−20.59 kcal/mol`, RMSD `1.388 Å`) depends on a **bipartite polar-steric lock**:
1. **West anchor (`N1-H` / `N6` / `C7-triazole`):** The 6-azaindole `N1-H` H-bond donor and coplanar `C7` 3-Me-1,2,4-triazole engage the polar DFG/catalytic-loop rim (`ASP232`/`ASP218`) and/or `PHE103`/`ARG100` under the P-loop.
2. **East anchor (oxoacetyl-benzoylpiperazine):** Spans across the `K121`/`L123`/`F136` channel, presenting a carbonyl acceptor toward `LYS121(NZ)` while packing the benzoyl ring against `PHE136`/`ILE98`.

**Predicted Quantitative Potency Cliffs (`298 K`, `ΔΔG = RT ln(fold)`):**
- **H1 — `NEG_CTRL` Cliff (Fostemsavir, ALP-free):** Loss of the `N1-H` H-bond donor + dianionic `−CH2OPO3²⁻` repulsion against `ASP232`/`ASP218` and steric clash against `PHE103`/`LEU123` → **`≥100-fold` potency loss (`ΔΔG ≥ +2.73 kcal/mol`)**; e.g., if parent `IC50 ≤ 0.5 µM`, fostemsavir `IC50 > 50 µM` (with LC-MS `<1%` hydrolysis).
- **H2 — `C7` Heteroaryl Cliff (BMS-488043 vs BMS-626529):** Contracting the planar `C7` 3-Me-1,2,4-triazole to `C7-OCH3` eliminates π-stacking / `N2`/`N4` acceptor contacts → **`10–30-fold` loss (`ΔΔG = +1.36 to +2.02 kcal/mol`)** if the triazole anchors `PHE103`/`ARG100`/`K121`; flat (`<3-fold`) if solvent-exposed.
- **H3 — `C4` & Triazole Geometry (BMS-585248):** `C4-OMe→F` tests P-loop (`I98–A102–F103`) steric/electronic tolerance (`≤3-fold` if space-filling hydrophobic, `>10-fold` if `C4-O` is an essential H-bond acceptor). Follow up with `CHEMBL2332338` if shifted `>5-fold` to deconvolve `C4-F` from `1,2,3-triazole`.
- **H4 — `N6→N7` Azaindole Walk (BMS-378806):** Disrupts `N6` lone-pair orientation, deletes `C7`, and constrains piperazine via `(R)-2-Me`. Predict **`≥30-fold` loss (`ΔΔG ≥ +2.02 kcal/mol`)** if **both** `C7` and `N6` participate in ROCK2 binding; conversely, **improved potency** flags an unanticipated hinge-reoriented `7-azaindole` binding mode (since `7-azaindoles` are classic hinge binders at `E170/M172`!).
- **H5 — Terminal Benzoyl Probe (BMS-599793 / DS003):** `≥10-fold` loss upon removing the benzoyl `C=O` implicates an essential H-bond with `LYS121(NZ)` or `PHE103(N)`; retention (`≤3-fold`) indicates hydrophobic `F136` packing tolerates the rigid `=C(CN)Ph` bioisostere.

**Pre-Specified Stop / Go Gate (ATP-Competitive Biochemical TR-FRET/Mobility-Shift Assay, `[ATP] = K_m` and `1 mM`):**
- **GO:** Parent `IC50 ≤ 1 µM`, Hill `0.8–1.3`, **non-promiscuous** vs counter-screen panel (incl. **ROCK1** selectivity ratio!), `Fostemsavir` `≥30–100×` weaker (ALP-free QC passed), and coherent SAR across ≥2 vectors.
- **PIVOT (Re-docking):** `BMS-378806` (7-azaindole) *outperforms* `BMS-626529` → strong evidence of canonical `E170/M172` hinge flipping requiring co-crystal validation.
- **NO-GO (Falsified):** Parent `IC50 > 10 µM` OR flat SAR (`<3×` shift including `Fostemsavir`) → confirms the non-hinge docked pose was a false positive.

---

## 4. Translational PK, Free-Concentration Math & Safety

Human steady-state PK for **temsavir (`BMS-626529`)** following **Rukobia® (fostemsavir `600 mg` BID ER tablets)** — live-verified OpenFDA label + `PMID:40320754` (supported by completed Phase 1 studies `NCT02674581`, `NCT02277600`, `NCT02859259`, `NCT02138084`, `NCT02467335`, `NCT02164045`):

| Parameter | Value (Human, 600 mg BID ER) | Free / Molar Equivalent (`MW = 473.49`) | Source |
| :--- | :--- | :--- | :--- |
| **`Cmax` (total / unbound)** | `1,770 ng/mL` (CV 39.9%) | `3.74 µM` total / **`0.434 µM` (`434 nM`)** (`fu=0.116`); `0.692 µM` (`fu=0.185`*) | OpenFDA; `CHEMBL3301620` |
| **`Cavg` (`AUCτ/12`)** | `12,900 ng·h/mL` (`1,075 ng/mL`) | `2.27 µM` total / **`0.263 µM` (`263 nM`)** | OpenFDA |
| **`Ctrough` (`C12`)** | `478 ng/mL` (CV 81.5%) | `1.01 µM` total / **`0.117 µM` (`117 nM`)** | OpenFDA |
| **PPB / `Vss` / `B:P` / `t1/2`** | `88.4%` HSA / `29.5 L` / `0.74` / `11 h` | `F = 26.9%`, `Tmax = 2.0 h`, high-fat AUC ratio `1.81` | OpenFDA |
| **Clearance / Metabolism** | `CL = 17.9 L/h`, `CL/F = 66.4 L/h` | **Esterases `36.1%`**, **CYP3A4 `21.2%`**, UGT `<1%`; urine `51%` (`<2%` unch.), feces `33%` | OpenFDA |
| **Permeability / Efflux** | `Caco-2 Papp = 7.62×10⁻⁶ cm/s` | **Efflux ratio = `4.91`** (P-gp/BCRP substrate → **CNS restriction!**) | `CHEMBL3301620`; OpenFDA |
| **Transporter DDIs** | Inhibits **OATP1B1/1B3**, **BCRP** | CYPs `1A2 >40`, `2B6/2C8 = 25`, `2C9/2C19/2D6/3A4 >25 µM` | OpenFDA; `CHEMBL3301620` |
| **hERG (`KCNH2`, `CHEMBL240`)** | **`IC50 = 21.9 µM`** | **`50.5×` margin vs `Cmax,u`** (shrinks to `12.6×` at `4×` dose) | `CHEMBL3301620` |
| **Clinical QTcF** | `+11.2 ms` (upper 90% CI `13.3 ms`) | Observed at **`4×` recommended dose** (conc.-dependent; Warning 5.2) | OpenFDA |
| **Cytotoxicity (`CC50`)** | HeLa `>300`, PBMC `192`, HepG2/HEK293 `>200 µM` | Wide general cytotoxicity margin (`>400× Cmax,u`) | `CHEMBL3301620` |

*\*ChEMBL in vitro `fu = 0.131–0.185` (5 µM); FDA clinical PPB `88.4%` (`fu = 0.116`) used for conservative free-concentration math.*

### 4.1 Free-Concentration Translational Math (`Cmax,u` vs Potency)
- **Known primary target (HIV-1 gp120):** sCD4-gp120 ELISA `IC50 = 14 nM` (**`Cmax,u/IC50 = 31.0×`**); JRFL gp160 `Kd = 0.83 nM`; HIV-1 BaL `EC50 = 1.7 nM` (**`Cmax,u/EC50 = 255×`**).  
- **Required potency for ROCK2 repurposing at approved exposure:** Sustaining ≥50% free target engagement at peak requires biochemical `IC50 ≤ 434 nM` (trough: **`≤ 117 nM`**; `LE ≈ 0.27 kcal/mol/HA` at 100 nM, 35 HA). If actual `IC50 = 1 µM`, `Cmax,u/IC50 = 0.43` and `Ctrough,u/IC50 = 0.12` (**sub-therapeutic**, especially before accounting for intracellular `1 mM` ATP competition!).  
- **Repurposing Risk Flags:** (1) **Antiviral pressure** — chronic low-dose repurposing in undiagnosed HIV-1 selects gp120 resistance; (2) **CNS barrier** — P-gp efflux ratio `4.91` limits utility for CNS-aging indications unless peripheral ROCK2 is targeted; (3) **QTc margin** — avoid supratherapeutic dose escalation or CYP3A4/P-gp inhibitors given hERG `IC50 = 21.9 µM` (`12.6×` at `4×` dose); (4) **Esterase/benzoyl-amide cleavage** (`36.1%` oral dose) — include plasma/microsome stability QC in any cellular follow-up; (5) **ChEMBL analog potencies (HIV-1 baseline):** `BMS-488043` (`IC50 = 26 nM` U87, `2,400 nM` gp120 ELISA, `PMID:18052117`/`19534463`), `BMS-585248` (`IC50 <5 nM` U87, `<80 nM` gp120 ELISA, `EC50 <0.23 nM` JRFL, `PMID:23360431`), `BMS-378806` (`EC50 = 0.85–15.5 nM` HIV-1, `IC50 = 100 nM` gp120 ELISA, `PMID:13678401`/`29271653`), `CHEMBL522665` (N1-Me indole, `EC50 = 265 nM`, `PMID:19251416`).

---

## 5. Key References
- **Meanwell NA et al. (2018)** *J Med Chem* 61(1):62–80 (`PMID:29271653`, `CHEMBL4033779`) — Discovery/SAR of temsavir & fostemsavir.
- **Parasrampuria R et al. (2025)** *Pharmacol Res Perspect* 13(3):e70023 (`PMID:40320754`) — PopPK & exposure–response of temsavir.
- **Hobson AD et al. (2018)** *J Med Chem* 61:11074–11100 (`PMID:30384606`, **`PDB:6ED6`**) — Human ROCK2 (`O75116`) crystal structure.
- **Lai Y-T et al. (2025)** *Antimicrob Agents Chemother* 69(10):e0191024 (`PMID:40863730`) — BMS-818251 analog characterization.
- **Additional Verified SAR/PK Primary Sources:** `PMID:13678401` (`CHEMBL1145109`), `PMID:18052117` (`CHEMBL1138356`), `PMID:19534463` (`CHEMBL1158460`), `PMID:23360431` (`CHEMBL2331109`), `PMID:26116177` (`CHEMBL3608235`), `PMID:29920093` (`CHEMBL4130629`), `PMID:34066522`, `PMID:34992041` (`CHEMBL5126520`), `PMID:35115764`, `PDB:8X92` (`O75116`), OpenFDA Rukobia® Prescribing Information.