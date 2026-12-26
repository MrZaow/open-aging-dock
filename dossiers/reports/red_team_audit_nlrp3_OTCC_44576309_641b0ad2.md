<!-- task_key=red_team_audit:nlrp3_OTCC_44576309 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: 12-Deoxywithastramonolide (`nlrp3_OTCC_44576309`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict: `DOWNGRADE_RISK`** *(overrides `UNCERTAIN_NEEDS_DATA`; rejects `INTERMITTENT_PULSE_ONLY`)*

## 1. Challenge to Prior Assessment

Prior triage labeled **12-deoxywithastramonolide** (`OTCC_44576309`, `CHEMBL382378`, `CAS:60124-17-6`) `UNCERTAIN_NEEDS_DATA`, viewing it as a novel NLRP3 NACHT hit (`PMID:0`) manageable via intermittent OTC Ashwagandha dosing. **Four verified findings overturn that view:**

1. **Experimental SAR breaks analog transfer:** `CHEMBL382378` holds 6 assays across 3 papers, including **NF-κB/IL-6 promoter `IC50 = 90 µM`** in TNF-stimulated L929sA cells (`PMID:17150968`)—**360× weaker** than isobaric **withaferin A** (`CHEMBL517080`, `IC50 = 250 nM`). Withaferin A inflammasome data (`PMID:33574236`, `PMID:43196431`) cannot extrapolate here.
2. **Extreme unbound exposure shortfall:** Peak sustained-release human `Cmax` (`5.50 ng/mL = 11.69 nM total`, *IJBCP* Prolanza™; ref extract `0.61 ng/mL = 1.30 nM`) gives **`Cmax,u = 0.58–1.75 nM`** (`fu = 0.05–0.15`), **5,704–17,113× below** the only reported cellular IL-1β suppression dose (`10 µM`, `PMID:34252723`) and **51,339–154,018× below** its `90 µM` NF-κB `IC50`.
3. **Intrinsic DILI, mortality & EU bans defeat pulse dosing:** Unadulterated single-ingredient Ashwagandha caused acute-on-chronic liver failure (ACLF) with **3/3 deaths** (`PMID:37756041`) and cholestatic/mixed DILI (2–12 wk latency, `PMID:31991029`; LiverTox `PMID:31643854`), painless thyroiditis (`PMID:38559552`), CYP3A4 modulation (`PMID:40551718`), and warnings/bans (**Denmark/DTU**, **RIVM 2024-0029**, **ANSES 2024**, **BfR 2024**).
4. **Docking & off-target liabilities:** Rigid docking into the anionic **MCC950** cleft (`PDB:7PZC`/`7ALV`) ignores the neutral steroid core, electrophilic Ring A enone/epoxide, promiscuous docking (`AChE`, `EGFR`, `COX/LOX/iNOS`), and class-level **AIM2 activation** in M2 macrophages (`PMID:31442452`).

## 2. Chemical Identity, Isobaric Hazard & SAR

| Compound | ChEMBL ID | InChIKey | Ring A/B & Side-Chain | MW/ALogP/TPSA/QED | NF-κB `IC50` (`PMID:17150968`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **12-Deoxywithastramonolide** *(27-OH-withanolide B)* | `CHEMBL382378` | `AWVMHXZWAKRDGG-BXPVTVRASA-N` | 5α-OH, 6α,7α-epoxide, C27-OH | 470.61/3.35/96.36/0.49 | **90,000 nM** (`pChEMBL 4.05`) |
| **Withaferin A** | `CHEMBL517080` | `DBRXOUCRJQVYJQ-CKNDUULBSA-N` | **4β-OH, 5β,6β-epoxide**, C27-OH | 470.61/3.35/96.36/0.49 | **250 nM** (`pChEMBL 6.60`) |
| **Withanolide A** | `CHEMBL445041` | `DXWHOKCXBGLTMQ-SFQAJKIESA-N` | 5α-OH, 6α,7α-epoxide, C20-OH | 470.61/3.50/96.36/0.47 | **50,000 nM** (`pChEMBL 4.30`) |
| **Withanone** | `CHEMBL516703` | `FAZIYUIDUNHZRG-PCTWTJKKSA-N` | 5α-OH, 6α,7α-epoxide, C17-OH | 470.61/3.50/96.36/0.47 | N/R |
| **MCC950 (CRID3)** *(ref)* | `CHEMBL3183703` | — | Anionic diarylsulfonylurea | — | hNLRP3 `5.0–8.1 nM` |

*Stereochemistry & reactivity:* Task SMILES matches `CHEMBL382378` flat connectivity (some ChEMBL stereocenters unassigned; verify vs. reference standard). All four carry a **Ring A α,β-unsaturated ketone**, **epoxide**, and **unsaturated δ-lactone**. Across 37 analogues (`PMID:24625088`), the Ring A enone drives reactivity/cytotoxicity; lacking withaferin A's 4β-OH/5β,6β-epoxide blunts activity (`90 µM` NF-κB; **HSP90B' FC=0.0**, inactive). Because all four are **exact isomers (`C28H38O6`, 470.27 Da)**, unseparated LC-MS risks misattributing trace withaferin A—or urinary metabolite `WFNX` (`PMID:42353009`)—to `12-deoxywithastramonolide`.

## 3. Target Validation, Docking Critique & Selectivity

- **Pocket & computational artifact:** Docked residues (`ALA227/228, ARG351, ARG578, GLN624, GLU629, ILE411, ILE574, LEU628, MET661`) define the canonical **MCC950 NACHT cleft** (`UniProt:Q96P20`, 1,036 aa; `PDB:7PZC`, 3.9 Å, `PMID:35114687`; `PDB:7ALV`, 2.835 Å, `PMID:34687713`). Unlike MCC950's **anionic sulfonylurea** bridging `ARG578`/Walker A, 12-deoxywithastramonolide is **neutral**; `-9.857 kcal/mol` and MD `RMSD 1.171 Å` (`-38.36 kcal/mol`) likely reflect rigid tetracyclic vdW packing. Non-covalent MD misses Cys/GSH reactivity; `max_tanimoto = 0.1626` offers novelty without pharmacophore proof. This scaffold docks promiscuously to **AChE** (`PMID:36480442`), **EGFR** (`PMID:41249824`), and **COX-1/2, LOX-1, iNOS** (`PMID:34252723`).
- **ChEMBL & inflammasome gap:** `CHEMBL382378` has **0 assays** on hNLRP3 (`CHEMBL1741208`, 1,334 IC50s), mNLRP3 (`CHEMBL3779755`), hERG (`CHEMBL240`), or CYPs (`CHEMBL3356/3397/3622/289/340`). Existing entries are HUVEC sprouting at `5 µM` (`PMID:16513346`), NF-κB `IC50=90 µM` / IKKβ blot at `2.8 µg/mL` (`PMID:17150968`), and NCI-H929 `IC50>10 µM` / HSP90B' inactive (`PMID:24625088`). In `PMID:34252723` (*Datura stramonium*, D23), `10 µM` cut LPS-induced IL-1β (~95%) and IL-6 (~29%) in J774A.1 (~90% viability to `200 µM`); `20 mg/kg PO` reduced paw edema (17%), vascular permeability (36%), and writhing (32%)—**but lacked nigericin/ATP trigger, ASC-speck, caspase-1, or direct binding**, while non-specific **BSA denaturation (`9.49 µM`)** and **RBC stabilization (`8.16 µM`)** confound readout.
- **AIM2 paradox:** Withaferin A suppresses NLRP3 in acute hepatitis (`PMID:33574236`; lit. `IC50 ~0.21–0.29 µM`) yet **induces AIM2, caspase-1, and AIM2/ASC colocalization in M2 THP-1 macrophages** (`PMID:31442452`)—a paradoxical pro-inflammatory risk.

## 4. Quantitative PK, Free-Exposure Math & Delivery

Pure-compound human `%F`, `fu`, and clearance are **unmeasured**. Across 20 PK studies (`PMID:39599622`), human withanolides span **`0.1–49.5 ng/mL` total**, and urinary recovery after 240–480 mg Shoden® is **`<3%`** (`PMID:42353009`), indicating low `%F` or high first-pass clearance.

*Math (`MW=470.61`; analog sensitivity `fu=0.05–0.15`, anchored to WFA ADMET PPB ~84.6% / `fu~0.047–0.154` & high rat PPB for withanolide A):*

| Scenario / Source | `Cmax,tot` (ng/mL) | `Cmax,tot` (nM) | `Cmax,u` (`fu=0.15`) | `Cmax,u` (`fu=0.05`) | vs. `10 µM` IL-1β | vs. `90 µM` NF-κB |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Ref extract, human (*IJBCP*) | 0.61 | 1.30 | 0.19 nM | 0.06 nM | 52,600–166,700× low | 474,000–1.5M× low |
| Prolanza™ SR avg (*IJBCP*) | 2.67 | 5.67 | 0.85 nM | 0.28 nM | 11,800–35,700× low | 106,000–321,000× low |
| **Prolanza™ SR peak** (~11× rel. F) | **5.50** | **11.69** | **1.75 nM** | **0.58 nM** | **5,704–17,113× low** | **51,339–154,018× low** |
| Rat `50 mg/kg PO` (`PMID:37481788`) | 5.68 | 12.07 | 1.81 nM | 0.60 nM | 5,525–16,667× low | 49,724–150,000× low |
| Rat `500 mg/kg PO` (lit.) | 57.54 | 122.27 | 18.34 nM | 6.11 nM | 545–1,637× low | 4,907–14,730× low |
| Mouse extract (`RIVM 2024-0029`) | ~100 | 212.49 | 31.87 nM | 10.62 nM | 314–942× low | 2,824–8,475× low |

Even at WFA's `250 nM` potency, Prolanza™ `Cmax,u` (`0.58–1.75 nM`) is **`143–428×` short** (needs `0.78–2.35 µg/mL` total); reaching `10 µM` free needs **`31.4–94.1 µg/mL`** (`5,704–17,113×` higher). **Zenroot™** (`PMID:40748423`, n=20) quantified *total* 4-analyte withanolides, not pure compound. Older-adult PK trials stalled: **`NCT07008300`** (`WITHDRAWN`, n=0) and **`NCT06171724`** (`TERMINATED`, n=11). Despite rodent BBB detection (`PMID:37481788`; `TPSA 96.36 Å²`, `HBD 2`), SR/LNP delivery (~3–15× lift) cannot bridge a **`143–17,113×`** gap without raising toxicity.

## 5. Safety, DDI & Regulatory Status

- **DILI/ACLF:** LiverTox (`PMID:31643854`) flags liver injury. Iceland/DILIN (`PMID:31991029`, n=5, 2–12 wk latency) reported unadulterated cholestatic/mixed jaundice. India's single-ingredient HILI series (`PMID:37756041`, n=8, zero adulteration) documented **3/8 ACLF with 3/3 deaths**. CYP bioactivation/GSH depletion drives risk (`PMID:41502355`); WFA kills **HepG2/Hep3B (`127.5 nM`)** and **MRC5 (`148.7 nM`)** (`CHEMBL517080`). AI/QSAR (`PMID:41368179`) favors root over leaf, matching leaf cytotoxicity (`PMID:40551718`), yet pure-compound GLP tox is absent.
- **Endocrine, CYP & hERG:** **Painless thyroiditis/thyrotoxicosis** (`PMID:38559552`), HPT stimulation, and abortifacient/teratogenic flags (`PMID:40887707`, `PMID:41454545`). Zero pure hERG/CYP `IC50`; **70% ethanolic root extract modulates CYP3A4 in primary human hepatocytes** (`PMID:40551718`; `PMID:36313313`).
- **Regulation (2023–2026):** **Denmark** banned supplements (DTU); **RIVM `2024-0029`** advised against use; **ANSES (Apr 2024)** & **BfR (Sep 2024)** warned against pregnancy, liver, thyroid, cardiac, and chronic exposure (`PMID:42835472`). **Idiosyncratic 2–12 wk latency DILI invalidates `INTERMITTENT_PULSE_ONLY`.**

## 6. Benchmarks & Patent/FTO

Clinical NLRP3 inhibitors vastly outperform: **MCC950** (`CHEMBL3183703`, `IC50 5.0–8.1 nM`; Ph2 halted for DILI), **VTX3232** (**Ph2a**, `>3× IC90` plasma/CSF, ~78% hsCRP drop), **NT-0796** (**Ph1b/2a**, whole-blood `IC50 6.8 nM`, CSF IL-1β/IL-6 drop), **DFV890** (**Ph2**, `NCT05552469`), and **dapansutrile** (**Ph2**, `NCT07157735`). Google Patents lists **no NLRP3 claims** for pure `12-deoxywithastramonolide`—only extract compositions (`US12201641B2`, `US12263201B2`).

## 7. Red-Team Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Engagement** | 0 NLRP3 `IC50`/`Ki`; neutral steroid lacks MCC950 anion; MD artifact risk | **CRITICAL** | `CHEMBL1741208`, `PDB:7PZC`/`7ALV` |
| **Unbound Exposure** | `Cmax,u 0.58–1.75 nM`: `5,704–17,113×` below IL-1β & `51k–154k×` below NF-κB | **CRITICAL** | *IJBCP*, `PMID:39599622`, `PMID:42353009` |
| **SAR / Isobaric Risk** | `360×` weaker than WFA (`90 µM` vs `250 nM`); `C28H38O6` conflation | **HIGH** | `CHEMBL382378`, `PMID:17150968`, `PMID:24625088` |
| **Hepatotoxicity / DILI** | Unadulterated DILI & **3/3 ACLF deaths**; no pure-compound GLP tox | **CRITICAL** | `PMID:37756041`, `PMID:31991029`, `PMID:31643854` |
| **Endocrine & Bans** | Thyrotoxicosis, abortifacient flags; **Denmark ban**, RIVM/ANSES/BfR | **HIGH** | `PMID:38559552`, `PMID:40887707`, `RIVM 2024-0029` |
| **Selectivity / AIM2** | Promiscuous docking; WFA activates **AIM2/ASC** in M2 cells; enone/epoxide | **HIGH** | `PMID:31442452`, `PMID:36480442`, `PMID:41249824` |
| **hERG / CYP / Trials** | No pure hERG/CYP `IC50`; root CYP3A4 modulation; PK trials halted | **MOD–HIGH** | `CHEMBL240`, `PMID:40551718`, `NCT07008300` |
| **Competition & FTO** | Outclassed by Ph1b/2a inhibitors; weak extract-only IP | **HIGH** | `NCT05552469`, `NCT07157735`, `US12201641B2` |

## 8. Kill/Go Counter-Screen Gate

**Deprioritize (`DOWNGRADE_RISK`).** Reject OTC Ashwagandha ("pulse" or chronic) for NLRP3 aging indications. Revisit only if **certified `12-deoxywithastramonolide` (>98%, <0.1% WFA)** clears: (1) SPR/DSF/MST vs. hNLRP3 NACHT `Kd ≤ 1 µM` (±GSH adduct check); (2) LPS+nigericin NLRP3 `IL-1β IC50 ≤ 0.5 µM` with `≥10×` selectivity vs. **AIM2/NLRC4** (zero M2 AIM2 induction); (3) primary human hepatocyte `TC50/IC50 > 50×`, BSEP, CYP3A4 TDI/induction, and hERG `IC50 > 10 µM`; (4) human `CLint`/`fu`/Caco-2 projecting oral `Cmax,u/IC50 ≥ 1` below hepatic toxicity thresholds.