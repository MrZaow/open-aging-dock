<!-- task_key=deep_red_team:15pgdh_CHEMBL119639:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL119639` (`CHEMBL119639`)

**Verdict:** `DOWNGRADE_RISK` | **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD+] (15-PGDH / HPGD; `CHEMBL1293255`, UniProt `P15428`) | **Review Round:** 3

## 1. Executive Summary & Prior-Annotation Corrections

Although `CHEMBL119639` exhibits genuine scaffold novelty against known 15-PGDH inhibitors (`max_tanimoto = 0.1644`), strong rigid docking (`-11.29 kcal/mol` consensus; `-11.926 kcal/mol` on `PDB:9PFM`), and stable MD (`STABLE_BINDER`, `1.573 A` mean RMSD [note minor discrepancy vs prior note `1.750 A`], `-37.62 kcal/mol` interaction energy), deep multi-source auditing uncovers **four major downgrade drivers**:

1. **Identity correction:** Contrary to the prior annotation (*"classe benzimidazole-imine hors serie NMDA"*), `CHEMBL119639` is **not** an aromatic benzimidazole-imine. It is a **saturated, trans-fused cyclic guanidine** — `(3aS,7aS)-N-(3,3-diphenylpropyl)-3a,4,5,6,7,7a-hexahydro-1H-benzimidazol-2-amine` (imine tautomer: `octahydrobenzimidazol-2-imine`; PubChem `CID 44344896` / `CID 136056105`; InChIKey `JWACZJYBPSHELR-SFTDATJTSA-N`; `BDBM50283430`; `SCHEMBL7326059`). Note: the pre-fetched PubChem `404` resulted from SMILES/tautomer mismatch, not absence from PubChem.
2. **Potent pre-existing off-target pharmacology (no longer an inert hit):** Its sole experimental record (`CHEMBL1159134`, Kane et al., *Bioorg. Med. Chem. Lett.* 1994, 4:351-354, DOI `10.1016/S0960-894X(01)80143-8`, Marion Merrell Dow) establishes **nanomolar functional calcium-channel antagonism** (`Kd = 131.83 nM`, `pChEMBL = 6.88`, `CHEMBL700066` / PubChem `AID 95572`) — only **3.2-fold weaker than clinical diltiazem (`CHEMBL23`, `Kd = 41.69 nM`)** in the same assay.
3. **Class-level cardiotoxicity / hERG / TdP risk:** As a lipophilic **3,3-diphenylpropyl cyclic guanidine** (`MW 333.48`, `ALogP 4.07`, `XLogP 4.1-4.4`, `TPSA 36.42 A^2`, strongly basic -> protonated +1 cation at pH 7.4), it closely mirrors **withdrawn diphenylpropyl/diphenylalkyl cationic amphiphilic blockers** such as prenylamine (`hERG IC50 = 65 nM`, withdrawn 1989) and terodiline (`hERG IC50 = 500 nM`, withdrawn 1991). **QED (`0.8652`) falsely flatters this chemotype** because it does not penalize guanidinium hERG or phospholipidosis liabilities.
4. **No CoM patentability (though NOT a blocking patent):** The exact compound is explicitly exemplified in **expired** Merrell Dow / Aventis antianginal patents (`US5106845A`, `EP0389765B1`). It is **not** `PATENT_BLOCK` for direct scaffold use, but offers **no composition-of-matter IP**, leaving only narrow method-of-use protection subject to future claim-chart review against active 15-PGDH patents (`US11345702B1`, `US9790233B2`, `US9789116B2`).

---

## 2. Chemical Structure, Protonation State & Docking Audit (`PDB:9PFM`)

- **Structure (`CHEMBL119639`):** `C22H27N3`, `MW 333.48`, `heavy_atoms = 25`, `aromatic_rings = 2`, `RTB = 5-6`, `HBD = 2`, `HBA = 1` (PubChem) / `3` (ChEMBL), `PSA = 36.42 A^2`, `ALogP = 4.07` (`XLogP = 4.1` amine tautomer `CID 44344896`; `4.4` imine tautomer `CID 136056105`), `Ro5 violations = 0`. Stereoisomer enantiomer `CID 135993073` (`(3aR,7aR)`) and flat record `CID 135778504` also exist in PubChem.
- **Tautomer / Protonation Artifact Risk:** PubChem stores the neutral form (`Charge = 0`), and ChEMBL lists `cx_most_bpka = null`. However, cyclic 2-aminobenzimidazolines/guanidines are strongly basic (expected conjugated-acid `pKa ~ 11-12`), meaning **>99.9% exists as the resonance-stabilized +1 guanidinium cation at pH 7.4**. If docking/MD used the neutral imine tautomer, the predicted `-11.29` to `-11.93 kcal/mol` affinity likely underestimates a substantial **desolvation penalty** upon burying a +1 cation into a nonpolar channel (`LEU139`, `ALA140`, `MET143`, `ILE190`, `ILE194`, `ILE210`, `LEU191`).
- **Crystallographic Pocket Overlay vs `PDB:9PFM` (1.88 A X-ray, Nimbus Therapeutics, `PMID:40864846`):**
  - Co-crystal inhibitor `SWL` directly contacts catalytic **`SER138_A` (2.72 A)**, **`TYR151_A` (2.90 A)**, **`GLN148_A` (3.06 A)**, **`PHE185_A` (3.40 A)**, and sits **3.29 A from `NAD+`**.
  - Docked `CHEMBL119639` overlaps **9/10 residues within 4.5 A of `SWL`** (`MET143_A` 2.92 A, `LEU139_A` 3.05 A, `GLN148_A` 3.06 A, `ILE194_A` 3.22 A, `ILE190_A` 3.23 A, `GLY184_A` 3.44 A, `ASN95_A` 3.50 A, `LEU191_A` 4.14 A, `ALA140_A` 4.47 A; `ILE210_A` 4.83 A) — confirming **orthosteric substrate-channel overlap**, not spurious surface docking.
  - **Key SAR gap:** It **lacks** direct H-bond engagement of the catalytic `SER138_A` / `TYR151_A` pair and `PHE185_A` stacking that anchor sub-nanomolar 15-PGDH inhibitors (`SW033291` `CHEMBL4061483`: `IC50 = 1.23-2.53 nM`, `Ki = 0.1 nM`; `CHEMBL6151495`: `IC50 = 0.05-0.30 nM`).

---

## 3. Patent / Freedom-to-Operate (FTO) & Competitive Landscape

| Patent / Source | Assignee / Origin | Key Dates & Legal Status | Structural Scope / Exemplar Match | FTO & IP Assessment |
| :--- | :--- | :--- | :--- | :--- |
| **`US5106845A`** | Merrell Dow Pharm. Inc. (curr. Aventis Pharm. Inc.) | Filed `1990-01-10`; Granted `1992-04-21`; **`Expired - Fee Related`** | Claim 1: *method for treating angina* with cyclic guanidines. **Explicitly discloses `2-(3,3-diphenylpropylamino)-trans-3a,4,5,6,7,7a-hexahydro-1H-benzimidazole`** (4 text matches) & `CHEMBL117345` | **No FTO block.** Public domain. Anticipates **CoM novelty** for `CHEMBL119639` and close homologs. |
| **`EP0389765B1`** (`EP-0389765-A1`/`B1`; fam. `AU621193B2`) | Merrell Dow Pharm. Inc. (curr. Aventis Pharm. Inc.) | Priority `1989-02-10`; Filed `1990-02-09`; Granted `1994-08-24`; **`Expired - Lifetime`** | Claim 1: **broad composition of matter** cyclic guanidines + salt/tautomer/optical isomers. **Explicitly discloses the exact `3,3-diphenylpropyl` exemplar** (4 matches) | **No FTO block.** Public domain; eliminates novel-CoM patentability in EU/US/AU. |
| **`US9790233B2`** (`CHEMBL5726509`) | Case Western Reserve Univ. / Univ. of Kentucky | Priority `2012-04-16`; Filed `2013-04-16`; **`Active`** | 15-PGDH modulators (`SW033291` class, `thieno[2,3-b]pyridine` sulfoxides; `IC50 = 1.23 nM`) | Chemically orthogonal (`Tanimoto = 0.1644`). Verify **broad method claims** (tissue regen/GI). |
| **`US9789116B2`** (`CHEMBL5726493`; `WO2015065716A1`) | Case Western Reserve Univ. / Univ. of Texas System | Priority `2013-10-15`; Filed `2014-10-15`; **`Active`** | Short-chain dehydrogenase / 15-PGDH modulators (`SW033291` `IC50 = 2.53 nM`) | Chemically orthogonal; legal review warranted for overlapping **indication claims**. |
| **`US11345702B1`** (`CHEMBL5729136`) | Myoforte Therapeutics -> **Epirium Bio Inc.** | Priority `2020-01-23`; Filed `2021-09-24`; **`Active`** | 1-arylindole-5-carboxamide-like series (`CHEMBL5915247` `0.5 nM`; `CHEMBL5856725` `0.6 nM`); MF-300 clinical family | Chemically orthogonal. **High clinical-landscape overlap:** `MF-300` Ph1 completed (`NCT07613684`, n=100, Oct 2025) & Ph2b elderly sarcopenia planned (`NCT07921420`, n=225, 75/200 mg QD x 24 wk). |
| **`CHEMBL6115043`** (`PMID:40104792`) | Patent highlight (Rong & Liang, 2025) | *ACS Med. Chem. Lett.* 2025 | 5,6- and 6,6-fused bicyclic 15-PGDH modulators (`CHEMBL6151495` `0.05 nM`) | Chemically orthogonal; underscores intense recent IP crowding in 15-PGDH. |

**FTO Conclusion:** **Clear of active CoM patent block** (`US5106845A`/`EP0389765B1` expired), so verdict is **`DOWNGRADE_RISK`**, not `PATENT_BLOCK`. However, **repurposing/method-of-use IP** is weak against prior art and must undergo counsel claim-charting against Epirium/Stanford (`PMID:33303683`) and CWRU (`PMID:26068857`) sarcopenia/aging method claims.

---

## 4. ChEMBL Close-Analog SAR, Selectivity & Structural Alerts

| Compound | Relation / Sim. | Formula / Ring | Functional Ca2+ Block `Kd` (`CHEMBL700066`) | `[3H]Nitrendipine` (`CHEMBL654396`) | Key Off-Target / Safety Flags |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL119639`** | **Candidate** | `3,3-diphenylpropyl` + `trans-hexahydro-benzimidazol-2-amine` | **`131.83 nM`** (`pChEMBL 6.88`) | `>1000 nM` (`P22002`) | **0** 15-PGDH data; **0** hERG/AMES/PK; non-DHP Ca2+ antagonist |
| **`CHEMBL117345`** | **78.05% sim.** (`>=0.70`) | `2,2-diphenylethyl` + same `trans`-bicyclic core | **`141.25 nM`** (`pChEMBL 6.85`) | `>1000 nM` | Confirms **flat, retained ~130-140 nM Ca2+ block** across linker change |
| **`CHEMBL118642`** | 51.1% sim. | `3,3-diphenylpropyl` + 6-ring THP-guanidine | **`34.67 nM`** (`pChEMBL 7.46`) | `>1000 nM` | More potent than diltiazem; strong class liability |
| **`CHEMBL431669`** | 50.0% sim. | `3,3-diphenylpropyl` + 5-ring 2-imidazoline | **`57.54 nM`** (`pChEMBL 7.24`) | `>1000 nM` | Potent Ca2+ antagonist |
| **`CHEMBL119434`** | 50.0% sim. | `3,3-diphenylpropyl` + 7-ring diazepine | **`239.88 nM`** (`pChEMBL 6.62`) | `>1000 nM` | Potent Ca2+ antagonist |
| **`CHEMBL1556966`** | 52.1% sim. | `benzoyl`-guanidine analog | Not tested (`CHEMBL1201862`) | Not tested | **Promiscuous qHTS hitter** (24 hits: luc `1.26 uM`, `RORg` `31.6 nM`, `miR-21` `185 nM`, **`ELG1` genotox qHTS `580.5 nM`** `CHEMBL1741209`) |
| **`CHEMBL23` (Diltiazem)** | Assay ref. | Benzothiazepine (`MW 414.53`, `ALogP 3.37`, `PSA 59.08`) | **`41.69 nM`** (`pChEMBL 7.38`) | `>1000 nM` | Same non-DHP pattern (`hCav1.2` `2.7-44 uM`); **`hERG IC50 = 17.3-17.4 uM`** |

- **ChEMBL Structural Alerts:** `[]` (no reactive electrophile, Michael acceptor, or classic PAINS substructure).
- **Non-PAINS Assay-Interference & ADME Flags:** Lipophilic basic guanidine (`ALogP 4.07`, `XLogP 4.1-4.4`) + two phenyl rings confers **amphiphilic surfactant/aggregation risk** in detergent-free biochemical assays (>10 uM), **non-specific plastic/glass binding**, **benzylic C-H metabolic oxidation**, **potential CYP2D6 inhibition** (basic amine + aromatic pharmacophore), and **cationic amphiphilic drug (CAD) phospholipidosis / lysosomal trapping** (`PMID:9061852`, `PMID:34326236`).

---

## 5. Liability Matrix: hERG / TdP, AMES, DILI, PK & Free-Concentration (`Cmax,u`) Math

### 5.1 Comparator Cardiotoxicity Benchmarks (Diphenylalkyl / Ca2+-Channel Class)

| Drug (`ChEMBL ID`) | `MW` / `ALogP` / `PSA` | `hERG IC50` (`CHEMBL240`) | Clinical / Regulatory Cardiac Status |
| :--- | :--- | :--- | :--- |
| **Prenylamine (`CHEMBL24072`)** | `329.49` / `5.43` / `12.03` | **`65.0 nM`** (`CHEMBL3430321`) | **Withdrawn worldwide (1989)**: polymorphic ventricular tachycardia & death |
| **Terodiline (`CHEMBL363295`)** | `281.44` / `4.99` / `12.03` | **`500.0 nM`** (`CHEMBL1137856`); alt `5,754 nM` (`CHEMBL1671772`) | **Withdrawn worldwide (1991)**: ventricular tachycardia, heart block, bradycardia |
| **Bepridil (`CHEMBL1008`)** | `366.55` / `4.83` / `15.71` | **`430-550 nM`** (`CHEMBL1137856`, `CHEMBL1135758`) | QT prolongation / TdP class hazard (`PMID:14594906`, `PMID:20142454`, `PMID:21079043`) |
| **Diltiazem (`CHEMBL23`)** | `414.53` / `3.37` / `59.08` | **`17,300-17,378 nM`** (`CHEMBL1135758`, `CHEMBL1136167`) | Approved; **31-266x cleaner on hERG** than bepridil/terodiline/prenylamine |

### 5.2 Quantitative Unbound Exposure (`Cmax,u`) vs Target & Safety Margins

- **Diltiazem human reference (openFDA `CARDIZEM` label; `MW 414.53`):** Therapeutic total plasma `50-200 ng/mL` = **`120.6-482.5 nM`**; plasma protein binding **`70-80%`** (`f_u = 0.20-0.30`; bioavailability ~40%, `t1/2 = 3.0-4.5 h`) => **`Cmax,u = 24.1-144.8 nM`**.
  - On-target Ca2+ ratio: `Cmax,u / Kd(41.69 nM) = 0.58-3.47x` (vascular/cardiac engagement occurs directly at therapeutic free exposure).
  - Redfern hERG margin (`PMID:12667944`, provisional **`>= 30x`**): `17,300 nM / (24.1-144.8 nM) =` **`120-718x`** (safe).
- **`CHEMBL119639` hypothetical 15-PGDH potency scenarios (`MW 333.48`; `Kd,Ca2+ = 131.83 nM`; assumed `f_u = 0.05-0.15` typical of `ALogP 4.1` amines; zero measured PK):**

| Assumed 15-PGDH `IC50` | Required `Cmax,u` (50%-80% target occ.) | Est. `Cmax,total` (`f_u = 0.05-0.15`) | `Cmax,u / Kd(Ca2+)` Ratio | Min. `hERG IC50` for **30x** Redfern Margin | Translational Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`10 nM`** (best-case) | `10-40 nM` (`3.3-13.3 ng/mL`) | `67-800 nM` (`22-267 ng/mL`) | `0.08-0.30x` (only **3.3x** margin at 80%) | **`0.3-1.2 uM`** | **Marginal**; inadequate for chronic elderly dosing |
| **`100 nM`** (optimistic hit) | `100-400 nM` (`33.3-133.4 ng/mL`) | `0.67-8.0 uM` (`222-2,668 ng/mL`) | **`0.76-3.03x`** (**frank Ca2+ block!**) | **`3.0-12.0 uM`** | **FAIL** — hemodynamic/cardiac toxicity at active dose |
| **`1,000 nM`** (unoptimized hit) | `1,000-4,000 nM` (`333-1,334 ng/mL`) | `6.7-80.0 uM` | **`7.6-30.3x`** (severe AV block/hypotension) | **`30-120 uM`** | **FAIL** — non-viable |

### 5.3 On-Target 15-PGDH Safety: Chronic vs Pulse Feasibility

- **Colorectal Tumorigenesis Risk (Mechanism-Based):** 15-PGDH (`HPGD`) is a validated **in vivo tumor suppressor** — `Hpgd` knockout drives a **7.6-fold increase in colon tumors** in *ApcMin* mice and breaks C57BL/6J resistance to AOM-induced adenomas/carcinomas (`PMID:16880406`; universally lost in human CRC, `PMID:15542609`).
- **Chronic Dosing Warning:** Although Epirium Bio's `MF-300` is advancing to 24-week daily dosing in elderly sarcopenia (`NCT07921420`, n=225), reviews highlight **long-term safety and tissue-specific effects** as major translational hurdles (`PMID:43176735`, `PMID:43017731`). Combining **chronic systemic 15-PGDH inhibition** with a **lipophilic, lysosomally trapped Ca2+/hERG-liable diphenylpropyl guanidine** is poorly suited to frail elderly patients (polypharmacy, reduced clearance, conduction vulnerability). **Intermittent/pulsed dosing** or **local/tissue-restricted delivery** would be safer only if PK/PD demonstrates rapid clearance — unlikely for a high-`Vd` cyclic guanidine without redesign.
- **Unprofiled Safety Gaps:** `0` PubMed/EuropePMC hits for `CHEMBL119639` / `JWACZJYBPSHELR` / `BDBM50283430` / `SCHEMBL7326059`; **`AMES`, `DILI`, `hERG`, `QT`, `CYP`, `hCav1.2`, and PK are all completely untested** (`clinical_trials_count = 0`).

---

## 6. Prioritized Go / No-Go De-Risking Plan

1. **Gate 1 — Orthogonal 15-PGDH Confirmation (Biochemical):** Test both `(3aS,7aS)` (`CID 136056105`) and `(3aR,7aR)` (`CID 135993073`) enantiomers vs `CHEMBL1293255` ± `0.01% Triton X-100`, jump-dilution reversibility, and LC-MS `PGE2 -> 15-keto-PGE2` readout (exclude aggregation/fluorescence artifacts). **Go criterion:** `IC50 <= 30 nM` (`<= 10 nM` preferred for >=10x Ca2+ window).
2. **Gate 2 — Cardiac Ion-Channel Counter-Screen (CiPA-Lite):** Manual patch-clamp **`hERG` (`CHEMBL240`)**, **`hCav1.2` (`CHEMBL1940`)**, **`hNav1.5`**, and functional guinea-pig ileum / vascular smooth-muscle Ca2+ assay reproducing `CHEMBL1159134` (`Kd = 131.83 nM`). **Go criterion:** `hCav1.2 / 15-PGDH >= 100x` AND `hERG IC50 / Cmax,u >= 30x` (target `>= 100x` for geriatric chronic safety per `PMID:12667944`).
3. **Gate 3 — Protonation-Aware Modeling + Safety ADME:** Re-dock and run MD/FEP+ in the **+1 guanidinium** state on `PDB:9PFM` to confirm desolvation penalty & catalytic `SER138`/`TYR151` vector. If Gates 1-2 pass, run **AMES** (Salmonella TA98/TA100 ± S9), **CYP inhibition (especially 2D6/3A4)**, **hepatocyte DILI/viability**, **phospholipidosis (NBD-PE)**, **PPB (`f_u`)**, and **microsomal stability**.
4. **Medicinal-Chemistry Redesign Recommendation:** Even if active, **de-risk the scaffold** by replacing the `3,3-diphenylpropyl` tail (to abolish hERG/Ca2+ block and gain novelty over expired `US5106845A`), reducing basicity (`pKa < 8.5`) and `LogP`, and adding a direct polar warhead targeting `SER138_A`/`TYR151_A`.