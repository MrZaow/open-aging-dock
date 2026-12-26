<!-- task_key=deep_red_team:nnmt_NNMT_W1_08:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `NNMT_W1_08` (`nnmt_NNMT_W1_08`)

**Verdict: `DOWNGRADE_RISK`** (Review Round 3 | Target: Human NNMT, `CHEMBL2346486`, UniProt `P40261`, 264 aa)

> **Executive Assessment:** `NNMT_W1_08` (`6-chloro-2-(trifluoromethyl)-1H-indole-3-carboxamide`) shows **no identified exact composition-of-matter patent block** and **zero ChEMBL close analogs >= 0.70 Tanimoto**. However, it is downgraded from `PROMISING_NOVEL` due to a **critical pharmacophore mismatch** (non-basic `1H-indole` lacking the canonical `sp2` pyridine/azaindoline nitrogen required for NNMT binding and turnover activation), **direct negative SAR** from `CHEMBL5214992` (`PMID:36288465`), **unverified docking without MD** (`-9.644 kcal/mol` likely hydrophobic/π-stacking artifact), **adjacent GluN1/NMDA1 & methyltransferase off-target risk**, **lipophilicity-driven unbound `Cmax` compression**, and **unaddressed on-target `1-MNA` depletion / chronic aging safety liabilities**.

---

## 1. Chemical Identity & Physicochemical Profile

| Parameter | Value | Provenance / Notes |
| :--- | :--- | :--- |
| **Candidate ID / SMILES** | `NNMT_W1_08` / `NC(=O)c1c(C(F)(F)F)[nH]c2cc(Cl)ccc12` | Task JSON |
| **Systematic Name** | 6-chloro-2-(trifluoromethyl)-1H-indole-3-carboxamide | Verified from SMILES connectivity |
| **InChIKey** | `GZGWEBOPPWUQMS-UHFFFAOYSA-N` | NIH CACTUS resolver |
| **Formula / MW / HA** | `C10H6ClF3N2O` / `262.62 Da` (`262.6184`) / `17` HA | NIH CACTUS; exact atomic mass sum `262.615` |
| **TPSA / HBD / HBA** | `58.88 A^2` / `2` / `1` | Matched heteroatom profile to `CHEMBL379099` (indole-3-CONH2) |
| **Est. ALogP (MMP)** | `~2.86` (range `~2.6-3.1`) | `CHEMBL379099` (`ALogP=1.27`) + Hansch pi(`Cl`, +0.71) + pi(`CF3`, +0.88); RDKit unavailable locally & PubChem HTTP 429 |
| **Predicted Indole N-H pKa** | `<14.6` (acidified by `3-CONH2` + `6-Cl`) | Parent `2-(CF3)-1H-indole` (CAS `51310-54-4`): pred. `pKa 14.62 +/- 0.30`, pred. `LogP ~3.11` |
| **Nearest Commercial Core** | `6-Cl-2-(CF3)-1H-indole` (CAS `934843-27-3`) | Commercial building block; exact carboxamide absent from public registries |
| **QED / SA / Docking** | `0.8155` / `2.42` / `-9.644 kcal/mol` | Task JSON (Round 2); **MD = null** (`md_rmsd_mean_A`, `md_interaction_kcal` absent) |
| **Database Novelty** | `0` ChEMBL exact; `0` SureChEMBL; `0` EuropePMC | Confirmed API/web checks |

*Ligand efficiency check (17 HA):* hypothetical `IC50 = 10 uM` (`LE=0.40`), `1 uM` (`LE=0.48`), `0.1 uM` (`LE=0.56`), `0.05 uM` (`LE=0.59 kcal/mol/HA`). Efficiency is attractive **only if** binding survives removal of the `sp2` ring nitrogen.

---

## 2. Critical Pharmacophore & Negative-SAR Audit

Human NNMT (`P40261`) anchors nicotinamide via `ASP197` and `SER213` (UniProt binding sites) and aligns the nucleophilic pyridine `N1` toward SAM's sulfonium methyl. The exact docking receptors **`9GVW`** (1.241 A, `SAH` + `A1IPO`: `4-methoxy-2,3-dimethyl-pyridine`, `C8H11NO`, MW `137.18`, `BZAARVXVDWLOFK-UHFFFAOYSA-N`) and **`9GVM`** (1.67 A, `SAH` + `A1IPM`: `1,4-dimethyl-6-(methylamino)pyridine-3-carboxamide`, `C9H14N3O+`, MW `180.23`, `MGBQINHGHQAWPO-UHFFFAOYSA-O`) come from Akerud et al. (*J. Biol. Chem.* 2025, 301, 108492; `PMID:40209950`, `DOI:10.1016/j.jbc.2025.108492`), demonstrating **turnover inhibition**: neutral cell-permeable pyridines undergo enzymatic N-methylation to form high-affinity charged pyridinium products complexed with `SAH`.

| Compound | Core / Key Feature | MW / ALogP / TPSA | NNMT Potency | Source |
| :--- | :--- | :--- | :--- | :--- |
| **`NNMT_W1_08`** | **Neutral `6-Cl-2-CF3-1H-indole-3-CONH2` (no `sp2` ring N)** | `262.62` / `~2.86*` / `58.88` | **Untested** (dock `-9.644`) | Task JSON |
| **`JBSNF-000088`** (`CHEMBL4206972`) | `6-OMe-nicotinamide` (turnover substrate) | `152.15` / `0.19` / `65.21` | hNNMT `IC50=1.39-2.37 uM`; mNNMT `5.0 uM`; U2OS `1.6 uM` | `PMID:29483571`, `CHEMBL5214992`, `CHEMBL4184280`, `CHEMBL5223061` |
| **Cpd 38** (`CHEMBL5220889`) | Azaindoline-5-carboxamide (`sp2` pyr-N + `sp3` indoline) | `191.23` / `0.85` / `68.01` | Biochem `IC50=43.0 nM`; K562 cell `12.0 nM` | `PMID:36288465`, `CHEMBL5214992` |
| **`CHEMBL5219823`** | `Cl`-azaindoline-5-carboxamide (`sp3` 2,3-dihydro) | `197.62` / `0.80` / `68.01` | Biochem `IC50=92.0 nM`; K562 cell `79.0 nM` | `PMID:36288465`, `CHEMBL5214992` |
| **`CHEMBL5220598`** *(Neg. control)* | Planar `Cl`-**7-azaindole**-5-CONH2 (aromatic pyrrole!) | `195.61` / `1.32` / `71.77` | **Biochem `IC50 > 10,000 nM` (>109x loss vs `CHEMBL5219823`)** | `PMID:36288465`, `CHEMBL5214992` |
| **`CHEMBL5220258`** *(Neg. control)* | Planar pyrazolo[3,4-b]pyridine-5-CONH2 | `162.15` / `0.06` / `84.66` | **Biochem `IC50 > 10,000 nM`** | `PMID:36288465`, `CHEMBL5214992` |
| **`CHEMBL4553052`** | Alkynyl bisubstrate (SAM-linked) | High MW (polar) | `Ki = 0.1905 nM` | `PMID:31589440`, `CHEMBL4414609` |
| **`CHEMBL4867273`** | Macrocyclic peptide | >1000 Da | `IC50 = 0.15 nM` | `PMID:34267879`, `CHEMBL4808207` |

*\*MMP-estimated ALogP.*

**Red-Team Smoking Gun:** Out of `593` ChEMBL `CHEMBL2346486` bioactivities (`299` with `pChEMBL`), **every potent non-covalent substrate-pocket inhibitor retains a pyridine/pyrimidine `sp2` nitrogen** (`CHEMBL5220889` `12 nM`, `CHEMBL5220024` `20 nM`, `CHEMBL5221106` `23 nM`, `CHEMBL5218573` `25 nM`, `CHEMBL5220590` `38 nM`, `CHEMBL4788121` `57 nM`). Only `6` small `[nH]`-containing records exist in `CHEMBL2346486`, and the two measured indole-like azaindole/pyrazolo-pyridine analogs (`CHEMBL5220598`, `CHEMBL5220258`) are **inactive (`IC50 > 10 uM`)**. **Aromatizing `CHEMBL5219823` (`92 nM`) into `CHEMBL5220598` (`>10,000 nM`) destroys potency >109-fold even while keeping the pyridine nitrogen.** `NNMT_W1_08` loses that pyridine nitrogen altogether and introduces a bulky, electron-withdrawing `2-CF3`, eliminating both canonical nicotinamide-N1 electrostatics and enzymatic turnover activation. Without MD or crystal verification, `-9.644 kcal/mol` on `9GVW`/`9GVM` + `SAH` is a high-probability hydrophobic sandwich artifact (`LEU164`/`TYR203`/`TYR204`/`ALA168`/`ALA198`/`ALA247`).

---

## 3. Patent / Freedom-to-Operate (FTO) & Prior-Art Search

Searches covered Google Patents, WIPO/PCT, SureChEMBL, ChEMBL, UniChem, and EuropePMC for `"6-chloro-2-(trifluoromethyl)-1H-indole-3-carboxamide"`, `GZGWEBOPPWUQMS-UHFFFAOYSA-N`, `2-(trifluoromethyl)-1H-indole-3-carboxamide`, `6-chloro-2-(trifluoromethyl)` indoles, and 2019-2026 NNMT inhibitor filings.

| Patent / Prior Art | Assignee / Source | Core Scaffold & Indication | FTO Risk vs `NNMT_W1_08` |
| :--- | :--- | :--- | :--- |
| Exact Compound (`GZGWEBOPPWUQMS-UHFFFAOYSA-N`) | None identified (Google Patents, SureChEMBL, ChEMBL) | `6-Cl-2-CF3-1H-indole-3-CONH2` | **CLEAR** (no exact hit; confirm on STN/CAS/Derwent) |
| **`WO2025149628A1`** (prio. `2024-01-12`, pub. 2025) | AstraZeneca AB (`AZD4248` series) | Piperidine derivatives; NNMT; CKD/AKI/HF/MASH | **LOW** (distinct scaffold; check dependent Markush heterocycles) |
| **`WO2025129168A1`** (pub. 2025) | WIPO PCT filing | Triazolone-piperidine NNMT inhibitors; cancer/metabolic/liver | **LOW** (distinct non-indole core) |
| **`WO2022211627A1`** (`US18/553,278`) | Universiteit Leiden | NNMT inhibitors (bisubstrate/nucleoside-like); cancer/metabolic/neuro | **LOW** (structurally distinct from neutral small indole) |
| **`WO2023091768A1`** (`US20250017936A1`) | Universiteit Leiden | Cell-potent bisubstrate NNMT inhibitors | **LOW** (distinct chemotype) |
| **`WO2015196014A1`** | Veterinary parasiticidal filing | **5-aryl**-`6-Cl-2-(CF3)-1H-indole` derivatives; liver fluke anthelmintic | **LOW-MOD (adjacent core)** — non-NNMT, C5-aryl vs C3-CONH2; verify Markush C3/C5 exclusions |
| `CHEMBL42415` (`DOI:10.1016/S0960-894X(00)80444-8`, 1992) | *BMCL* 1992, 2, 1627 (`CHEMBL1126381`) | `3-carbamoyl-6-Cl-1H-indole-2-COOH` (Gly/NMDA1) | **PRIOR-ART / IP CAUTION** (different C2 substituent, non-NNMT) |

**FTO Conclusion:** No blocking NNMT composition-of-matter patent found; **do not assign `PATENT_BLOCK`**. Formal counsel review on CAS/STN Markush claims (including `WO2025149628A1`, `WO2015196014A1`, and Sanofi/Jubilant/UTMB filings) is still mandatory pre-nomination.

---

## 4. ChEMBL Close-Analog Selectivity & Off-Target Profiling

- **Exact / >= 0.70 Tanimoto:** `0` ChEMBL hits (`max_tanimoto = 0.2115` in pipeline reference set).
- **Substructure `2-CF3-1H-indole-3-CONH2`:** `0` hits. **`6-Cl-2-CF3-indole`:** `1` hit (`CHEMBL5997161`, MW `658.55`, `ALogP=9.36`, Mcl-1 `IC50 < 100 nM`, `CHEMBL5728343`).
- **>= 0.50 Tanimoto (`1` hit) & >= 0.40 Tanimoto (`25` hits):**
  - **`CHEMBL42415`** (`60.98%`, `NC(=O)c1c(C(=O)O)[nH]c2cc(Cl)ccc12`, MW `238.63`, `ALogP=1.62`): **NMDA1 glycine-site (`CHEMBL330`) `IC50 = 810.0 nM`** (`pChEMBL=6.09`, `CHEMBL1126381`).
  - **`CHEMBL280179`** (`43.75%`, `NC(=O)Cc1c(C(=O)O)[nH]c2cc(Cl)ccc12`): **NMDA (`CHEMBL1907608`) `Ki = 1,180.0 nM`** (`CHEMBL1125656`).
  - **`CHEMBL442271`** (`43.14%`, `2-CONH2-3-PhSO2-6-Cl-indole`): HIV-1 (`CHEMBL378`) `ED50 = 2.0 nM` (`CHEMBL1148796`; MT4/C8166 `TC50 > 20,000 nM`).
  - **`CHEMBL4779208`** (`46.81%`): MAP2 `IC50 > 25,119 nM`; **`CHEMBL1985792`** (`48.00%`): NCI panel `GI50 = 100,000 nM`.
- **`6-Cl-1H-indole-3-CONH2` Substructure (`59` hits) — Privileged Off-Target Clusters:**
  - **Methyltransferase flag:** `CHEMBL1603093` (N-OH 6-Cl-indole-3-CONMe2) hits histone methyltransferase **EHMT2/G9a (`CHEMBL6032`)** at `3,162.3 nM` (also GAA `19,952.6 nM`).
  - **CNS / GPCR / Metabolic / Hemostatic:** `5-HT2C` (`CHEMBL232045`, `Ki=3.98 nM`), `5-HT2A/2B`, `V1a` (`CHEMBL3416869`, `Kb=0.7 nM`), `CB1` (`CHEMBL3347291`, `EC50=1,585 nM`), `AMPK` (`CHEMBL3916186`, `EC50=10.14 nM`), `Complement D` (`CHEMBL3673916`, `IC50=28.0 nM`), `Autotaxin` (`CHEMBL6146045`, `IC50=90.3 nM`), `P2Y12` (`CHEMBL3325797`, `IC50=99.0 nM`), `Renin` (`CHEMBL1946050`, `IC50=537 nM`).
- **Implication:** Removing `2-COOH` likely attenuates classic Gly/NMDA binding (anionic carboxylate anchor in MDL/kynurenate analogs), **but does not guarantee >100x selectivity**, especially with high predicted CNS penetration (`TPSA=58.88 A^2`, `HBD=2`). Homologous SAM methyltransferases (**INMT, PNMT, GNMT, HNMT, COMT**; `PMID:36976909`, `PMID:41008295`) and **GluN1/Gly-NMDA** must be counter-screened.

---

## 5. Clinical PK, Unbound `Cmax` Math & Safety / Liability Table

**Clinical Landscape (`ClinicalTrials.gov` v2):** `0` trials for `NNMT_W1_08`, `JBSNF-000088`, or `5-amino-1MQ`. Only **1 active clinical small-molecule NNMT inhibitor** exists: **AstraZeneca `AZD4248`** (`NCT07024823`, Phase 1, RECRUITING, started `2025-06-09`, n=`192`, CKD/T2D; SAD/MAD PO & IV + **oral midazolam [CYP3A4] and metformin [OCT2/MATE1/2-K] DDI cohorts**). Note that endogenous **`1-MNA`** is itself an OCT2/MATE1/2-K renal biomarker, directly coupling NNMT PD to renal cation transporter DDI interpretation.

**Benchmark Free-Concentration Math (`Cmax,u` vs `IC50`):**
- **`JBSNF-000088`** (`MW=152.15`, `ALogP=0.19`): at `10 mg/kg PO` mouse, `Cmax = 3,568 ng/mL = 23.45 uM` total (`Tmax=0.5 h`, `F~40%`, `t1/2=0.5 h` IV / `0.4 h` PO, `CL=20.5-21 mL/min/kg`, `Vss=0.7 L/kg`, sol. `>200 uM`, CYP `>20 uM`, hERG `<30%` at 10-30 uM; `PMID:29483571`). Sensitivity (unreported `fu`):
  - `fu = 0.95 -> Cmax,u = 22.28 uM` (`4.5x` mNNMT `IC50=5.0 uM`; `12.4x` hNNMT `IC50=1.8 uM`)
  - `fu = 0.50 -> Cmax,u = 11.73 uM` (`2.3x` mNNMT; `6.5x` hNNMT)
- **`CHEMBL5220590`** (`PMID:36288465`, `IC50=38 nM`): `50 mg/kg PO` mouse `Cmax=126.97 uM`, `AUClast=5,115 ng*h/mL`, `t1/2=2.89 h`, `F=220%` (saturated clearance), HLM `97%` rem., **`hERG IC50 > 30 uM`**, **`CYP450 IC50 > 100 uM`**, **`P-gp ER=0.79`**. (`CHEMBL5220889`: `Cmax=58.62 uM`, `AUClast=12,054 ng*h/mL`, `CL=90 mL/min/kg`, HLM `91%` rem.)
- **`NNMT_W1_08` Projection** (`MW=262.62`, `ALogP ~2.86`, neutral lipophilic di-halogenated aromatic -> lower expected `fu` `~0.05-0.30`):
  - Total `Cmax = 1,000 ng/mL` (`3.81 uM`): at `fu = 0.05`, **`Cmax,u = 190 nM`**; at `fu = 0.15`, **`571 nM`**; at `fu = 0.30`, **`1,142 nM`**.
  - Total `Cmax = 2,626 ng/mL` (`10.0 uM`): at `fu = 0.05`, **`Cmax,u = 500 nM`**; at `fu = 0.15`, **`1,500 nM`**.
  - **Coverage Gate:** For `3x` target coverage (`Cmax,u / IC50 >= 3`), `NNMT_W1_08` must achieve **`IC50 <= 63-190 nM`** (at `Cmax=1 ug/mL`, `fu=0.05-0.15`) — unlikely if aromatic indole potency mirrors inactive `CHEMBL5220598` (`>10 uM`)! Conversely, if an active `1 uM` dose drives `Cmax,u >= 3 uM`, **hERG margin `>= 30x` demands `hERG IC50 >= 90 uM`** (challenging at `ALogP ~2.9`).

### Comprehensive FTO & Liability Matrix

| Dimension | Finding / Evidence | Risk Level | Mandatory Gate / Mitigation |
| :--- | :--- | :--- | :--- |
| **FTO / Patents** | `0` exact hits; `WO2025149628A1`, `WO2025129168A1`, `WO2022211627A1` distinct; `WO2015196014A1` 5-aryl parasiticide | **LOW** | Formal CAS/STN Markush FTO opinion before lead nomination |
| **On-Target MoA / Docking** | Missing pyridine `sp2` N; `CHEMBL5220598` 7-azaindole `IC50>10 uM` (>109x loss); MD absent | **CRITICAL** | Synthesize/buy; LC-MS/MS `1-MNA` + SPR/ITC vs `9GVW`/`9GVM` + MD >=100 ns |
| **Off-Target Selectivity** | `CHEMBL42415` (`60.98%`) NMDA1 `IC50=810 nM`; `6-Cl-indole-3-CONH2` hits EHMT2 (`3.16 uM`), 5-HT2C, V1a, CB1, AMPK | **MODERATE** | Counter-screen GluN1/Gly-NMDA, INMT, PNMT, GNMT, HNMT, COMT, EHMT2, 5-HT2C, V1a, CB1 |
| **AMES / Genotoxicity** | No nitro/aniline/PAINS/Brenk alert (prior round; RDKit unverified locally); halogenated indole epoxide potential | **LOW-MOD** | Ames TA98/TA100 +/- S9 + *in vitro* micronucleus |
| **hERG / QT** | Neutral low-MW (`262.62`) favors lower risk (cf. `CHEMBL5220590` `>30 uM`), **but `ALogP ~2.86`** unmeasured | **LOW-MOD** | Automated patch-clamp hERG up to `30 uM` (target `IC50/Cmax,u >= 30x`) |
| **DILI / Reactive Metab.** | Planar `6-Cl-2-CF3-indole`: CYP 2,3-epoxide/aryl-oxidation & TDI risk; systemic NAM spike hepatotoxicity (`PMID:42985323`, 15 g overdose) | **MODERATE** | HLM/hepatocyte CLint, CYP TDI, GSH trapping, BSEP, HepG2/PHH ATP |
| **CYP / Transporter DDI** | `AZD4248` Phase 1 (`NCT07024823`) tests midazolam & metformin; `1-MNA` uses OCT2/MATE1/2-K | **MODERATE** | CYP3A4/2D6/2C9/2C19/1A2 IC50 + OCT2/MATE1/MATE2-K + P-gp/BCRP |
| **On-Target Aging (Chronic vs Pulse)** | NNMT/`1-MNA` **protects** liver in HIRI (`PMID:40404636`); SAM/SAH methylation sink & vascular/metabolic roles (`PMID:41008588`, `PMID:42067476`) | **MODERATE-HIGH** | Prefer **intermittent/pulsed** or tissue-targeted dosing; monitor LFTs, plasma `1-MNA`, NAM, Hcy, SAM/SAH |
| **Assay Interference** | Planar di-haloarene: low aggregator MW, but possible fluorescence quenching/solubility limit >=10-30 uM | **LOW-MOD** | Orthogonal LC-MS/MS `1-MNA` + detergent (`+0.01% Triton`) + nephelometry |

---

## 6. Go / No-Go Experimental Plan

1. **Immediate Gate (Synthesis-Light Triage):** Run `>= 100 ns` explicit-solvent MD of `NNMT_W1_08` + `SAH` (assessing whether `3-CONH2` retains `ASP197`/`SER213` H-bonds without `sp2` N1) and prioritize a **bioisosteric pyridine/azaindoline redesign** (reintroducing `sp2` ring N, cf. `CHEMBL5220889` / `JBSNF-000088`).
2. **Biochemical Kill-Switch:** Measure human & mouse NNMT `IC50` via **orthogonal LC-MS/MS `1-MNA` quantification** (plus `JBSNF-000088` positive control) and SPR/ITC binding against `NNMT-SAM` vs `NNMT-SAH` (`+0.01% Triton`). **Stop immediately if `IC50 > 5 uM` or no dose-responsive `1-MNA` reduction in U2OS/K562 cells.**
3. **Selectivity & ADMET Gate (only if cell `IC50 < 1 uM`):** GluN1/Gly-NMDA, INMT/PNMT/GNMT/HNMT/COMT/EHMT2, Safety44 (5-HT2C, V1a, CB1), kinetic solubility, `fu` (rat/mouse/human), HLM/MLM, GSH trapping, CYP TDI, OCT2/MATE1/2-K, hERG QPatch, Ames +/- S9.