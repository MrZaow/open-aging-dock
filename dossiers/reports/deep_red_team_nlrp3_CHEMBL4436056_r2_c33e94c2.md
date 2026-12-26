<!-- task_key=deep_red_team:nlrp3_CHEMBL4436056:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `nlrp3_CHEMBL4436056` (Round 2)

**Candidate:** `CHEMBL4436056` (`POCTUQSAEGYQQP-UHFFFAOYSA-N`) — *rac*-4-[3-(1-benzamidoethyl)-6,6-dimethyl-4-oxo-4,5,6,7-tetrahydro-1*H*-indazol-1-yl]benzamide  
**SMILES:** `CC(NC(=O)c1ccccc1)c1nn(-c2ccc(C(N)=O)cc2)c2c1C(=O)CC(C)(C)C2`  
**Target:** NLRP3 (`CHEMBL1741208`, NACHT pocket) | **Phase:** Preclinical literature / Catalog (`max_phase = null`)  
**Verdict:** **`DOWNGRADE_RISK`** (downgraded from Round 1 `PROMISING_NOVEL`)

---

## 1. Executive Summary

Round 1 misclassified `CHEMBL4436056` as a "novel, clean, non-toxic" NLRP3 binder (`consensus_kcal = -9.639`, `MD RMSD = 1.306 Å`, `E_int = -35.34 kcal/mol`, `max_tanimoto = 0.1829`). That low Tanimoto only reflects divergence from **known NLRP3 actives** (e.g., sulfonylurea `MCC950`, `CHEMBL3183703`). Cross-target substructure mining exposes a major blind spot: `CHEMBL4436056` retains the exact **`4-(6,6-dimethyl-4-oxo-4,5,6,7-tetrahydro-1H-indazol-1-yl)benzamide` warhead** of **SNX-2112 (`CHEMBL560895` / `PF-04928473`)** and **SNX-5422 (`CHEMBL1195136` / `PF-04929113`)**, a discontinued clinical **pan-Hsp90** inhibitor series halted due to **ocular/retinal toxicity** (`PMID:21908572`, `PMID:25262379`). Crucially, the source paper disclosing `CHEMBL4436056` (`PMID:30996769`, Scala et al. *ACS Med. Chem. Lett.* 2019) **explicitly cites Huang et al. 2009 (`PMID:19552433`) as Reference 2**, yet never tested Hsp90 potency. Because **HSP90β-SGT1 directly controls NLRP3 autoactivation** (`PMID:38416826`), any cellular IL-1β assay risks **false-positive indirect NLRP3 suppression**. Coupled with zero wet-lab NLRP3 potency, absent AMES/hERG/CYP/DILI/QT/PK data, destroyed CoM novelty, an MLSMR ketone alert, an unassigned stereocenter, a neutral `ARG578` pharmacophore mismatch, and a source-paper SI arithmetic error (`42.9` vs `68`), `CHEMBL4436056` warrants **`DOWNGRADE_RISK`** pending biophysical counter-screening.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

| Asset / Filing | Assignee / Authors | Priority / Filing / Pub | Scope & Structural Overlap | Legal / FTO Implication (as of Dec 2026) |
| :--- | :--- | :--- | :--- | :--- |
| **`PMID:30996769`** (`DOI:10.1021/acsmedchemlett.8b00511`, `CHEMBL4316641`) | Scala et al., Univ. Messina / KU Leuven | Pub 2019 (`patent_id: null`) | Exact disclosure of `CHEMBL4436056` ("compound 6") & HIV-1 MT4 profile | **Destroys CoM novelty.** Only method-of-use (NLRP3/aging) claims potentially patentable without re-scaffolding. |
| **`WO2006091963A2` / `US7358370`** | Serenex, Inc. (acq. Pfizer) | Priority Feb 2005; filed 27 Feb 2006; granted 15 Apr 2008 | Tetrahydroindolone / tetrahydroindazolone Hsp90 inhibitors incl. SNX-2112 | **Statutory 20-yr baseline expired Feb 2026** (verify PTA/PTE/maintenance fees via USPTO Patent Center). |
| **`WO2008130879` / `US20080269193`** | Serenex, Inc. (Pfizer) | Filed 14 Apr 2008; pub 30 Oct 2008 | Tetrahydroindole & tetrahydroindazole derivatives (Hsp90) | **20-yr baseline expires ~Apr 2028.** Requires formal claim-by-claim counsel review for unsubstituted `2-H` benzamides with `3-CH(Me)NHCOPh`. |
| **`WO2024064655A1`** | BioAge Labs, Inc. | Pub 28 Mar 2024 | Aromatic **indazole & pyrazolopyridine** NLRP3 inhibitors (e.g., BGE-102 class) | Active patent family; **chemotype-distinct** from non-aromatic 4-oxo-tetrahydroindazolone, but check broad Markush coverage of fused pyrazoles. |
| **ChEMBL `core2` literature** (`PMID:19552433`, `33428418`, `38861809`, `39290382`, `32352777`) | Academic / Serenex | 2009–2024 | 65 analogs sharing `4-(4-oxo-tetrahydroindazol-1-yl)benzamide` core | Prior art establishes scaffold as privileged Hsp90/eHsp90/PROTAC chemotype; narrows inventiveness of minor C3/C2 modifications. |

**FTO Verdict:** **No confirmed `PATENT_BLOCK`** for NLRP3 method-of-use (hence not `PATENT_BLOCK`), **but CoM IP is foreclosed** by `PMID:30996769`, and residual `WO2008130879` / `WO2024064655A1` Markush boundaries require freedom-to-operate counsel review before capital commitment.

---

## 3. ChEMBL Close-Analog Selectivity, Scaffold Privilege & Target-Confounding Risk

### 3.1 Similarity & Substructure Findings
- **Close analogs (`≥ 0.70` Tanimoto):** Only **1** neighbor — **`CHEMBL4515537`** (`77.4%`, `OBGJZPCZPVBJQB-UHFFFAOYSA-N`, `MW = 412.49`, `ALogP = 4.39`, `TPSA = 87.78 Å²`, `QED = 0.69`), the **4-benzonitrile synthetic precursor** (`-C#N` vs `-CONH2`), with only a null/qualitative HIV MT4 record (`CHEMBL4316641`).
- **`0.60–0.69` Tanimoto:** **`CHEMBL4596524`** (`62.3%`, `ILNYHZUKQSTSJQ-UHFFFAOYSA-N`, `MW = 327.38`, debenzoylated carboxylic acid — also a **plausible dual-amide hydrolysis metabolite**!) and its HCl salt **`CHEMBL4449873`** (`62.3%`, `MW = 363.85`, null HIV EC50).
- **`0.40–0.59` Tanimoto (`37` total `≥ 40%`):** Immediately enters **SNX-2112 Hsp90 analogs**: `CHEMBL551293` (`48.1%`), `CHEMBL561497` (`46.8%`), `CHEMBL561019` (`45.6%`), `CHEMBL562037` (`44.2%`), `CHEMBL562038` (`43.0%`), `CHEMBL561498` (`42.5%`), plus indolones `CHEMBL401742` (`50.0%`) and `CHEMBL3401158` (`46.9%`).
- **Core substructure (`O=C1CCCc2c1cnn2-c1ccc(C(N)=O)cc1`, 65 ChEMBL hits):**
  - **103 Hsp90/chaperone records:** `CHEMBL2095165` (Hsp90, n=37), `CHEMBL3880` (Hsp90α, n=22), `CHEMBL4303` (Hsp90β, n=13), `CHEMBL6193786` (CRBN/Hsp90α/β PROTACs, n=28), `CHEMBL1075323` (GRP94/Endoplasmin, n=4).
  - **Other activities:** `CHEMBL4153` Sigma-1 (`Ki > 1,000 nM`, `CHEMBL3400084`, `PMID:25752422`), `CHEMBL1865` HDAC6 (inactive for SNX-2112/SNX-5422: `-18.5%` to `+9.9%` inh., `CHEMBL4808148`), `HSV-1/2` (`BJ-B11`, `EC50 = 0.42 / 0.60 µM`, `PMID:21334891`).
  - **Zero (`0`) NLRP3 (`CHEMBL1741208`), `0` hERG (`CHEMBL240`), and `0` CYP records** across all 65 core analogs!

### 3.2 Direct Experimental & Benchmark SAR Table

| Compound (ChEMBL ID) | Key Structural Delta | Primary / Off-Target Potency | Cytotoxicity / Selectivity | PK / Clinical Status |
| :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL4436056`** (cand.) | `2-H` benzamide; `3-CH(Me)NHCOPh` (racemic) | **NLRP3: ND**; **Hsp90: ND**; HIV-1 MT4 `EC50 = 2,770 nM` (`pChEMBL = 5.56`, late RT block, IN neg.) | MT4 `CC50 = 118,700 nM`; **calc. SI = 42.85** vs reported **68** (`PMID:30996769`) | Catalog; 0 PK / 0 trials |
| **`CHEMBL4515537`** (`0.774`) | `4-CN` replacing `4-CONH2` | HIV-1 MT4: null/qualitative (`CHEMBL4316641`) | ND | Synthetic precursor |
| **`SNX-2112` (`CHEMBL560895`)** | `2-NH(trans-4-OH-cHex)`; `3-CF3` | **Hsp90α `Ki/Kd = 4.0 nM`** (`IC50 = 3–29 nM`); **Hsp90β `Ki = 1.1–2.8 nM`** (`6.0 nM`); **GRP94 `Ki/Kd = 484 nM`** (81–440× sel. vs β) | A375 Hsp70 `IC50 = 2.0 nM`; K562/MDA-MB-231 `6.0 nM`; HT-29 `3 nM` (`PMID:19552433`); MRC5 `CC50 = 21,340 nM` | `max_phase = -1.0`; mouse oral `F = 40%`, `t1/2 = 3.0 h` (plasma) / `10.0 h` (tumor) @50 mg/kg; hum. S9 `88%` rem. (1 h) |
| **`SNX-5422` (`CHEMBL1195136`)** | Glycine-ester prodrug of SNX-2112 | Hsp90α `IC50 = 38.0 nM` (`CHEMBL4354883`); SiHa `14.0 nM` | 13 NCT Ph1/2 trials; **ocular toxicity halted Pfizer dev.** | `max_phase = 2.0`; 3 terminated, 1 withdrawn (`NCT01848756`, `NCT02612285`, `NCT02973399`, `NCT02914327`) |
| **`MCC950` (`CHEMBL3183703`)** | Acidic diarylsulfonylurea (ref.) | **NLRP3 HMDM `IC50 = 5.0–8.1 nM`** (`PMID:25686105`); BMDM `7.5 nM` | Ph2 RA halted for **ALT/AST hepatotoxicity** | Preclinical tool; hum. WB `IC50 ~627 nM` (~77× PPB shift) |

### 3.3 Why Hsp90 Off-Target Risk Cannot Be Dismissed
In **`PDB:6LTK`** (2.14 Å X-ray, Hsp90N + SNX-2112), the **`4-CONH2` primary benzamide** drives canonical ATP-pocket anchoring to **Asp93** via direct/water-mediated H-bonds (`Ser52`/`Thr184` network), while the **4-oxo-6,6-dimethyltetrahydroindazolone** fills the lipophilic pocket (`Leu107`, `Phe138`, `Val150`). `CHEMBL4436056` is the **sole unsubstituted `2-H` benzamide** among the 65 ChEMBL `core2` compounds — removal of the `2-(trans-4-OH-cHex)NH-` group and replacement of `3-CF3` with bulky `3-CH(Me)NHCOPh` will likely weaken Hsp90 affinity, **but does not eliminate µM-range binding**. Given that **HSP90β-SGT1 controls NLRP3 autoactivation** (`PMID:38416826`) and Hsp90 inhibition destabilizes NLRP3 (`PMID:42183856`), unverified Hsp90 cross-reactivity is a **critical mechanistic confounder**.

### 3.4 Structural Basis & Binding-Pose Skepticism (NLRP3)
In cryo-EM **`PDB:7PZC`** (3.9 Å, human NLRP3 decamer + CRID3/MCC950), the acidic sulfonylurea anion anchors via an electrostatic sandwich between **`ARG578`** and `ARG351` alongside Walker A (`ALA227/ALA228`). Docked residues for `CHEMBL4436056` match that pocket (`ALA227`, `ALA228`, `PRO352`, `ILE411`, `PHE575`, `ARG578`, `GLN624`, `GLU629`, `ASP662`, `LEU628`), **yet `CHEMBL4436056` is strictly neutral at pH 7.4** (no acidic sulfonylurea/acylsulfonamide). Neutral H-bond mimics must overcome higher desolvation penalty (`TPSA = 107.08 Å²`, `HBD = 2`). Computational `ΔG = -9.639 kcal/mol` and short-MD `RMSD = 1.306 Å` cannot substitute for `SPR/DSF` validation. Also note **`PMID:30996769` internal discrepancy:** `118.7 µM / 2.77 µM = 42.85`, **not** the abstract's stated `SI = 68` (which implies `CC50 ≈ 188.4 µM` or `EC50 ≈ 1.75 µM`).

---

## 4. Structural Alerts, Physicochemical Properties & Assay Interference

- **Physicochemistry (ChEMBL):** `MW = 430.51 Da`, `ALogP = 3.62`, `TPSA = 107.08 Å²`, `HBD = 2`, `HBA = 5`, `RTB = 5`, `3` aromatic rings, `32` heavy atoms, `QED = 0.64`, `0` Ro5 violations, `NP-likeness = -0.94`.
- **Estimated CNS MPO (Pfizer, neutral `LogD7.4 ≈ ALogP`):** **`3.31 / 6.0`** (`MW: 0.50`, `ALogP: 0.69`, `LogD: 0.19`, `TPSA: 0.43`, `HBD: 0.50`, `pKa: 1.00`) — **marginal-to-poor BBB penetration** (`< 4.0`), suboptimal for CNS inflammaging/neurodegeneration without polar-surface reduction.
- **Structural Alerts:** `PAINS = 0` (pipeline); **ChEMBL MLSMR Alert #1029 (`Ketone`, `[#6]-C(=O)-[#6]`)** on the cyclic `4-oxo-tetrahydroindazolone`. Because the ketone is heteroaromatic-conjugated (vinylogous amide/enone-like pyrazole fusion), reactivity is attenuated relative to unhindered cyclohexenones, yet **carbonyl reduction** (chiral `4-OH` metabolites), **CYP epoxidation/oxidation** of the unsubstituted benzoyl ring, and **GSH-adduct formation** must be ruled out experimentally. *(Note: local RDKit was unavailable to compute BRENK/NIH filters offline.)*
- **Unassigned Stereocenter:** Racemic `C(1)-benzamidoethyl` carbon (`UHFFFAOYSA-N`); eutomer vs distomer binding, hERG, and PK must be separated.
- **Assay Interference Risk:** Near-UV chromophore (`1-aryl-tetrahydroindazol-4-one`) + `ALogP = 3.62` / `3` aromatic rings / neutral charge → **colloidal aggregation risk >10 µM** in detergent-free ATPase or caspase-1 assays; mandate **0.01% Triton X-100**, DLS, and orthogonal label-free **SPR/BLI/DSF**.

---

## 5. Clinical PK, Unbound `Cmax` Math & Safety / Liability Table

### 5.1 Illustrative Free-Concentration Coverage Matrix (`MW = 430.51 Da`; No Experimental PK/NLRP3 `IC50` Exists)
Using `fu = 0.01–0.10` (realistic range for neutral `ALogP = 3.62` benzamides; cf. MCC950 ~77× WB shift → `fu ≈ 0.013`, `98.7%` PPB):

| Hypothetical NLRP3 `IC50` | Assumed `fu` | Required `Cmax,total` for `Cmax,u = 1× IC50` | Required `Cmax,total` for `Cmax,u = 3× IC50` | `MT4 CC50 / Cmax,total` (1×) | `hERG(10 µM) / Cmax,u` (1×) | LE / LipE (HA=32) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **10 nM** (MCC950-like) | 0.01 / 0.05 / 0.10 | `1,000` (`431 ng/mL`) / `200` / `100 nM` | `3,000` (`1,292 ng/mL`) / `600` / `300 nM` | 119× / 594× / 1,187× | 1,000× | `0.343 / 4.38` |
| **100 nM** (viable hit-to-lead) | 0.01 / 0.05 / 0.10 | `10,000` (`4,305 ng/mL`) / `2,000` / `1,000 nM` | `30,000` (`12,915 ng/mL`) / `6,000` / `3,000 nM` | **11.9×** / 59.4× / 119× | 100× | `0.300 / 3.38` |
| **1,000 nM** (typical dock hit) | 0.01 / 0.05 / 0.10 | `100,000` (`43,051 ng/mL`) / `20,000` / `10,000 nM` | `300,000` / `60,000` / `30,000 nM` | **1.2×** / **5.9×** / **11.9×** | **10× (fail <30×)** | `0.258 / 2.38` |
| **2,770 nM** (matches HIV `EC50`) | 0.01 / 0.05 / 0.10 | `277,000` (`119,251 ng/mL`) / `55,400` / `27,700 nM` | `831,000` / `166,200` / `83,100 nM` | **0.4×** / **2.1×** / **4.3×** | **3.6× (fail)** | `0.238 / 1.94` |

**Takeaway:** Chronic aging/inflammaging therapy requires **low-nM potency (`IC50 ≤ 10–30 nM`)** and `fu ≥ 0.05` (with `hERG IC50 / Cmax,u ≥ 30×`). Even if `IC50` were `1,000 nM`, `Cmax,total` would collide with the MT4 cytotoxicity ceiling and **fail** a `10 µM` hERG threshold (`10×`). Compare clinical target-class benchmarks: **DFV890** (`NCT04886258`, `NCT06031844`, `NCT06097663`, `NCT05552469`; WB `IC50 ~330 nM`) and **GDC-2394** (`PMID:37350225`, `t1/2 = 4.1–8.6 h`, halted for Grade 4 DILI). **Pulse dosing** (cf. SNX-5422 `100 mg/m²` QOD 3w-on/1w-off, `PMID:25262379`) is **unsuited** for tonic NLRP3 suppression and only partially mitigates ocular toxicity.

### 5.2 Consolidated FTO & Liability Matrix

| Liability Dimension | Risk Level | Evidence / Precedent | Required Go/No-Go Gate |
| :--- | :--- | :--- | :--- |
| **CoM Patentability & FTO** | **HIGH (IP) / MOD (FTO)** | Exact 2019 disclosure (`PMID:30996769`); `US7358370` baseline expired Feb 2026; check `WO2008130879` & `WO2024064655A1` | Re-scaffold for CoM IP + counsel claim review |
| **Hsp90α/β/GRP94 Off-Target** | **HIGH** | Exact SNX-2112 warhead (`65` core hits, `103` Hsp90 records); HSP90β controls NLRP3 (`PMID:38416826`) | Cell-free Hsp90α/β/GRP94 FP/ITC (`>100–1,000×` sel. window) + Hsp70/HER2 |
| **Ocular / Retinal Toxicity** | **HIGH (class)** | SNX-5422 halted for animal/Ph1 ocular toxicity (`PMID:21908572`); **4/56 Grade 1–3 nyctalopia** (`PMID:25262379`) | Exclude Hsp90α/β; ERG & ocular histopathology before chronic IND |
| **DILI / Hepatotoxicity** | **HIGH (target class)** | **MCC950** Ph2 RA ALT/AST halt; **GDC-2394** 2× **Grade 4 DILI** (`PMID:37350225`); SNX-5422 Gr. 3 AST (3%, `PMID:21908572`) | Hepatocyte/BSEP/mitotoxicity + **GSH trapping** + HLM MetID |
| **hERG / QT Liability** | **UNASSESSED (HIGH gap)** | `0` hERG records across all `65` core2 analogs; neutral lipophilic `ALogP = 3.62` | Automated patch-clamp hERG (`IC50 > 30 µM` target); Nav1.5/Cav1.2 |
| **AMES / Genotoxicity** | **UNASSESSED (MOD gap)** | `0` AMES records; MLSMR Alert #1029 (`Ketone`); N-aryl pyrazole/benzamide | Mini-AMES (±S9) & micronucleus assay |
| **Stereochemistry / ADME / CNS** | **MOD–HIGH** | Racemic `C(1)` center; est. **CNS MPO = 3.31**; `0` PK/PPB/CYP data | Chiral separation; eutomer `fu`, HLM/RLM `CLint`, CYP3A4 TDI, MDCK-MDR1 |
| **Antiviral Activity (HIV-1)** | **MOD** | `EC50 = 2,770 nM` late-RT block (`PMID:30996769`); host-factor risk? | Confirm mechanism & lack of immune/host-kinase disruption |
| **Assay Interference** | **LOW–MOD** | `PAINS = 0`; near-UV chromophore & `ALogP = 3.62` aggregation risk | Detergent (`0.01%` Triton) + DLS + direct NLRP3 SPR/BLI/DSF |

---

## 6. Prioritized De-Risking Experiment Plan

1. **Direct biophysical NLRP3 vs Hsp90 triage (Stop/Go Gate 1):** Run chiral separation of `CHEMBL4436056` and test racemate + enantiomers in **cell-free NLRP3 NACHT SPR/BLI + DSF** (with `MCC950` control) and **Hsp90α/β/GRP94 FP/TR-FRET** (`SNX-2112` control) plus `0.01%` Triton X-100. **Stop** if NLRP3 `Kd > 5 µM` or Hsp90 selectivity `< 100×`.
2. **Orthogonal cellular specificity (Gate 2):** Human PBMC / whole-blood **nigericin- vs alum-induced IL-1β/IL-18** alongside **Hsp70 induction / HER2 degradation** and **AIM2 / NLRC4** counter-screens (note `PMID:38416826`: nigericin bypasses HSP90β dependency, providing an elegant mechanistic test!).
3. **Safety & ADME panel (Gate 3):** HLM/hepatocyte `CLint` + MetID + **GSH trapping** (ketone/enol/amide hydrolysis to `CHEMBL4596524`), human `PPB`/`fu`, CYP1A2/2C9/2C19/2D6/3A4 + TDI, **hERG patch clamp**, **Mini-AMES (±S9)**, BSEP inhibition, and HepG2/primary human hepatocyte cytotoxicity (replace single MT4 MTT assay).
4. **Medicinal-chemistry exit strategy:** If direct NLRP3 binding is confirmed, replace the `4-oxo-tetrahydroindazol-1-yl-benzamide` Hsp90-privileged core (bioisosteric ring opening / **removing the `4-CONH2` Asp93 anchor** or introducing an acidic `ARG578`-engaging motif) to simultaneously **eliminate Hsp90/ocular risk, lower `TPSA` (<90 Å² for CNS), fix chirality, and regain CoM patentability**.