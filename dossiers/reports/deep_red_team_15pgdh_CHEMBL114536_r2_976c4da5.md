<!-- task_key=deep_red_team:15pgdh_CHEMBL114536:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 6 Deep Red-Team Dossier — `15pgdh_CHEMBL114536` (Round 2)

- **Candidate:** `CHEMBL114536` — 5-[4-(4-benzylpiperidin-1-yl)but-1-yn-1-yl]-1H-benzotriazole (Catalog; `max_phase: null`)
- **SMILES / InChIKey:** `C(#Cc1ccc2[nH]nnc2c1)CCN1CCC(Cc2ccccc2)CC1` | `JHFZNZCHZVYZRR-UHFFFAOYSA-N`
- **Target:** Human 15-PGDH (`HPGD`, `CHEMBL1293255`, UniProt `P15428`, 266 aa)
- **Prior Verdict:** `PROMISING_NOVEL` (Round 1 consensus docking `-11.491/-11.476 kcal/mol`; MD `STABLE_BINDER`, RMSD `2.922 Å`, interaction energy `-37.16 kcal/mol`, `max_tanimoto = 0.1558`, `QED = 0.7349`)
- **Tier 6 Verdict:** **`DOWNGRADE_RISK`** (not `PATENT_BLOCK`, and **not** `CONFIRMED`)

> **Executive Assessment:** `CHEMBL114536` is **not** a composition-of-matter (COM) patent block, but it is **2000 public prior art** (`PMID:10978188`) originally engineered as a subtype-selective **GluN2B (NR1A/2B) NMDA receptor antagonist (`IC50 = 220 nM`)** — with **zero experimental 15-PGDH data**, **zero hERG/CYP/Ames/DILI/PK data across 64 analogs (`≥ 0.45` Tanimoto)**, a **ChEMBL Dundee `C#C` structural alert**, a **severe unbound-concentration (`Cmax,u`) selectivity squeeze** against its confirmed CNS off-target, **class-level hERG/α1/D2 risk**, **potential Stanford method-of-use (MoU) licensing exposure**, and **chronic on-target tumor-suppressor risk**. It should be downgraded from `PROMISING_NOVEL` to `DOWNGRADE_RISK` and gated on immediate biochemical + safety counter-screening before any translational commitment.

---

## 1. Physicochemical Profile & Target-Site Structural Critique

| Property (ChEMBL) | Value | Translational Note |
| :--- | :--- | :--- |
| Formula / MW | `C22H24N4` / `344.46 Da` | Lipinski Ro5 compliant (`0` violations) |
| ALogP / PSA | `3.65` / `44.81 Å²` | CNS-penetrant profile (low PSA + basic amine amplifies GluN2B CNS exposure) |
| HBD / HBA / RTB | `1` / `3` / `4` | Aromatic rings: `3`; heavy atoms: `26`; `QED = 0.73` (`0.7349`) |
| Ionization / Class | Tertiary 4-benzylpiperidine + 1H-benzotriazole | Canonical hERG/CNS basic amine + lipophilic aryl motif (`pKa` exp. unreported) |
| NR2B LipE | `3.01` (`pIC50 6.66 − ALogP 3.65`) | Moderate efficiency driven largely by lipophilicity |
| Docking LE *(caveat)* | `0.442 kcal/mol/HA` (`−11.491 / 26`) | Non-experimental; docking score is **not** ΔG or `Ki` |

**Active-site check (`P15428`, `PDB:2GDZ` [1.65 Å], `PDB:8CVN` [2.4 Å], `PDB:8CWL` [2.9 Å], `PDB:9PFL` [1.65 Å], `PDB:9PFM` [1.88 Å], `PDB:12YV` [1.9 Å]):**
UniProt `P15428` places the catalytic proton acceptor at **`TYR151`**, flanked by binding-site residues `12–20`, `36–37`, `63–65`, `N91`, `S138`, `Q148`, `Y151–K155`, and `V186–T188`. Reported contacts for `CHEMBL114536` (`ALA140, ASN95, GLN148, GLY184, ILE190, ILE194, LEU139, LEU191, MET143, NAD302`) engage **`GLN148`**, **`NAD302`**, and the hydrophobic substrate-exit channel — **not `TYR151`, `SER138`, or `LYS155` directly**. Non-catalytic channel/NAD-adjacent binding is plausible (cf. induced-fit pocket closing in `PMID:36774348`), but without an enzymatic `IC50`, co-crystal/cryo-EM structure, or `NAD+`-competition kinetics, potency cannot be assumed.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

- **Prior-art origin:** Disclosed in Wright et al., *J Med Chem* 2000;43(18):3408–3419 (`CHEMBL1133639`, `PMID:10978188`, `DOI:10.1021/jm000023o`, CoCensys/Pfizer). PubChem API returned `HTTP 429` during lookup (explicit data gap); ChEMBL records no patent ID for `CHEMBL114536`.
- **Legacy NMDA patent estate:** Warner-Lambert/Parke-Davis/CoCensys filings (`US6124323A`, `US6124317A`, `US6448270B1`) and citing phenylalkyne patent `US6884803B2` (priority 2001-12-10, filed 2002-12-02) are **Expired – Lifetime**. No active compound-specific COM block was identified. *Converse IP downside:* `CHEMBL114536` is unpatentable as COM (public prior art), restricting exclusivity to narrow second-medical-use claims or novel analogs.
- **Modern 15-PGDH COM landscape:** Distinct scaffolds from `CHEMBL114536` — zero overlap with its `5-alkynyl-benzotriazole-4-benzylpiperidine` core:
  - Case Western (`US9790233B2` / `WO2015065716A1`): SW033291 thienopyridine/bicyclic sulfoxides (`PMID:26068857`).
  - Myoforte/Epirium (`WO2021151014A1`, PCT ceased after national phase; granted **`US11345702B1`**, `CHEMBL5729136`): top analogs `CHEMBL5915247` (`IC50 = 0.5 nM`, `O=C(c1ccc2c(ccn2-c2cccc(Cl)c2)c1)N1CCCCC1`) and `CHEMBL5856725` (`IC50 = 0.6 nM`) use a **neutral piperidine-carboxamide**, not a basic tertiary amine or alkyne.
  - 2025 Patent Highlight (`CHEMBL6115043`, `PMID:40104792`, `DOI:10.1021/acsmedchemlett.5c00010`): `CHEMBL6170291` (`IC50 = 0.05 nM`) and `CHEMBL6151495` (`IC50 = 0.05 nM`) are **5,6-/6,6-fused imidazopyridine-benzothiazole carbinols**.
- **Active Method-of-Use (MoU) FTO Flag:** Stanford University's **`WO2020252146A1`** (priority 2019-06-11; PCT international phase ended; US pub **`US20220304992A1`**) and related **`EP3423067B1` / `GB2599292A`** cover *rejuvenating aged tissue/muscle by inhibiting 15-PGDH*. Legal claim-charting of granted US/EP claims is mandatory prior to commercializing any 15-PGDH inhibitor for sarcopenia/aging, regardless of scaffold.

---

## 3. ChEMBL Close-Analog Selectivity (`≥ 0.70` Tanimoto) & Class Off-Targets

ChEMBL returned **4 compounds ≥ 0.70 Tanimoto** (`35` at `≥ 0.55`; `64` at `≥ 0.45`). **None** has any recorded `15-PGDH`, `hERG` (`CHEMBL240`), `CYP` (`3A4/2D6/2C9/2C19/1A2`), `Ames`, or `DILI` measurement (`0/64` at `≥ 0.45`!). Notably, ChEMBL assay `CHEMBL747072` contains a curation typo (`"NR1A/2AB"` for **NR1A/2B**).

| ChEMBL ID | Tanimoto | Scaffold Difference | NR1A/2B `IC50` (nM) | NR1A/2A / 2C (nM) | ChEMBL Alerts | Other Data |
| :--- | :---: | :--- | :---: | :---: | :--- | :--- |
| **`CHEMBL114536`** | `1.000` | Benzotriazole–butynyl–pip | **`220`** (`pChEMBL 6.66`) | `>100,000` / `>100,000` | Dundee `C#C` (`160`) | `>455×` vs 2A/2C; no PK/hERG |
| `CHEMBL115761` | `0.815` | Benzotriazole–**propynyl**–pip | `420` (`6.38`) | `>100,000` / `>100,000` | Dundee `C#C` | 2× weaker than butynyl |
| `CHEMBL117940` | `0.700` | Benzimidazolone–butynyl–pip | `89` (`7.05`) | `39,000` / `>100,000` | Dundee `C#C` | Higher NR2B potency |
| `CHEMBL115883` | `0.700` | 2-SH-benzimidazole–butynyl–pip | `180` (`6.75`) | `75,000` / `>100,000` | Dundee `C#C` + **3× thiol** (`[SH]`) | Severe reactive alert |
| `CHEMBL324584` *(ctx)* | `0.695` | Indazole–butynyl–pip | `250` (`6.60`) | `95,000` / `>100,000` | Dundee `C#C` | Cf. 2023 `PMID:37580890` |
| `CHEMBL114514` *(ctx)* | `0.661` | Indole-5-yl–butynyl–pip | `630` | `>100,000` / `>100,000` | — | Weaker NR2B |

**Critical class α1-adrenergic, D2 & oral-activity SAR (`CHEMBL1133639`, same paper):** Although `CHEMBL114536` itself was untested on α1/D2, its des-OH-4-benzylpiperidine benzimidazolone congeners carry substantial off-target potency — and demonstrate a clear med-chem exit vector:
- `CHEMBL117260` (cmpd 46b): NR2B `5.3 nM`, **α1 `500 nM`**, **D2 `2,600 nM`**, rat 6-OHDA `MED = 10 mg/kg PO`.
- `CHEMBL19636` (3-F-benzyl): NR2B `6.1 nM`, **α1 `700 nM`**, **D2 `3,900 nM`**, `MED > 30 mg/kg PO`.
- `CHEMBL19506` (4-F-benzyl): NR2B `8.2 nM`, **α1 `1,200 nM`**, **D2 `1,700 nM`**, `MED = 30 mg/kg PO`.
- `CHEMBL326742` (**4-OH-piperidine**): NR2B `19 nM`, **α1 `55,000 nM`**, **D2 `86,000 nM`** — **`110×` lower α1** and **`33.1×` lower D2** affinity vs `CHEMBL117260` (only `3.6×` NR2B shift). Also note `CHEMBL310632` (`0.632` Tanimoto, `CHEMBL1132273`, `PMID:10395488`): NR2B `190 nM`, α1 `1,000 nM`. *Relevance:* α1 blockade drives orthostatic hypotension and falls in elderly sarcopenic cohorts. Related literature series extend to 2004 (`PMID:14980668`), H3 diamines (`PMID:19524331`), and 2023 non-glucuronidated indazole GluN2B ligands (`PMID:37580890`).

---

## 4. Quantitative PK / Free-Concentration (`Cmax,u`) Margin & Safety Audit

No human or rodent PK, PPB (`fu`), clearance, or clinical trials exist for `CHEMBL114536` (`0` hits on ClinicalTrials.gov). By comparison, clinical 15-PGDH benchmark **MF-300** (Epirium Bio) completed Phase 1 (`NCT07613684`) and entered Phase 2 for age-related sarcopenia (`NCT07921420`, `NOT_YET_RECRUITING`), while tool inhibitor `SW033291` (`PMID:26068857`, `PMID:28398755`) required frequent parenteral dosing due to rapid clearance/high PPB, driving oral redesign (`PMID:36322935`).

Because `IC50_15PGDH` is **unknown**, the table models steady-state/peak `Cmax,u` needed for **50%** (`Cmax,u = IC50`) vs **90% target engagement** (`Cmax,u = 9 × IC50`) against verified **NR2B `IC50 = 220 nM`** and the **Redfern `30×` hERG margin** (`PMID:12667944`):

| Hypothetical `15-PGDH IC50` | `Cmax,u` (50% TE) | NR2B Margin (50% TE) | Req. hERG `IC50` (30×) | `Cmax,u` (90% TE) | NR2B Margin (90% TE) | Req. hERG `IC50` (30×) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1 nM`** | `1 nM` | `220.0×` | `0.03 µM` | `9 nM` | `24.4×` | `0.27 µM` |
| **`10 nM`** | `10 nM` | `22.0×` | `0.30 µM` | `90 nM` | **`2.44×`** *(Fail)* | `2.70 µM` |
| **`50 nM`** | `50 nM` | **`4.40×`** *(Fail)* | `1.50 µM` | `450 nM` | **`0.49×`** *(CNS hit)* | `13.5 µM` |
| **`100 nM`** | `100 nM` | **`2.20×`** *(Fail)* | `3.00 µM` | `900 nM` | **`0.24×`** *(CNS hit)* | `27.0 µM` |
| **`500 nM`** | `500 nM` | **`0.44×`** *(CNS hit)* | `15.0 µM` | `4,500 nM` | **`0.05×`** | `135 µM` |
| **`1,000 nM`** | `1,000 nM` | **`0.22×`** *(CNS hit)* | `30.0 µM` | `9,000 nM` | **`0.02×`** | `270 µM` |

- **Design threshold:** To maintain **`≥ 10×` margin vs NR2B (`220 nM`)**, `IC50_15PGDH` must be **`≤ 2.44 nM`** (at 90% TE; **`≤ 0.81 nM`** for `30×`) or **`≤ 22.0 nM`** (at 50% peak TE). If `fu = 0.05` (95% PPB, representative for an `ALogP 3.65` basic amine; *illustrative assumption*), `Cmax,u = 220 nM` equals **`Cmax,total = 4,400 nM` (`1,516 ng/mL`)**, whereas at `fu = 0.02` it is **`11,000 nM` (`3,789 ng/mL`)** (`Cmax,u = 100 nM` → `689–1,722 ng/mL`). Because low PSA (`44.81 Å²`) favors CNS partitioning (`Kp,uu` unknown), brain `Cu,brain` may approach plasma `Cmax,u`, triggering dissociation/sedation/ataxia.
- **hERG / QTc class benchmarks:** Phenylethanolamine/piperidine NR2B antagonists carry severe cardiac liability: **ifenprodil** (`CHEMBL305187`) exhibits `hERG IC50 = 100.0 nM` (`CHEMBL1671772`, `PMID:21185626`; `KCNH2 AC50 = 670 nM`, `CHEMBL5291721`), and **traxoprodil / CP-101,606** (`CHEMBL17350`) exhibits `hERG IC20 = 150 nM` (HEK293 patch clamp; displacement `IC50 = 10,000 nM`, `CHEMBL1139807`, `PMID:17766106`) — clinical progression after the MDD proof-of-concept trial (`PMID:19011431`, Preskorn et al. 2008) was stopped by QTc prolongation and dissociation (active de-risking remains central in 2026, `PMID:41811034`).
- **Metabolic / Genotox / DILI / Assay risks:**
  - **Alkyne (`C#C`) MBI/TDI:** ChEMBL Dundee `alert_id 160`. Internal arylalkynes oxidize via CYPs to reactive ketenes/oxirenes causing **mechanism-based inactivation (MBI/TDI)** and protein covalent adduction/DILI (`PMID:31203694`).
  - **1H-Benzotriazole:** Parent `1H-benzotriazole` (CAS `95-14-7`) is **Ames-negative / non-genotoxic** (OECD TG 471 & TG 474; ECHA/AICIS/MAK dossiers) — distinct from `1-aminobenzotriazole` (1-ABT), a pan-CYP inactivator (`PMID:38501263`). Nevertheless, the substituted `5-alkynyl-benzotriazole` requires dedicated Ames + micronucleus + CYP TDI testing.
  - **On-target chronic risk (`15-PGDH`):** `15-PGDH` is an established *in vivo* **tumor suppressor** in colon (`PMID:16880406`, `PMID:19470469`) and lung (`PMID:18593902`) cancer. **Pulsed/intermittent or local dosing** is strongly preferable over chronic systemic inhibition in elderly/aging populations (`PMID:33303683`, `PMID:37820010`, `PMID:43176735`, `PMID:43017731`).
  - **Assay interference:** Unvalidated `NAD+/NADH`-coupled screening risks fluorescence quenching or lipophilic aggregation; orthogonal LC-MS/MS (`PGE2`/`15-keto-PGE2`) + detergent-shift controls are required (`PMID:20131845`).

---

## 5. Structured FTO & Liability Matrix

| Risk Domain | Severity | Evidence & Quantitative Anchor | Required Gate / Mitigation |
| :--- | :---: | :--- | :--- |
| **COM Patent / Prior Art** | `MOD` *(No block, no exclusivity)* | 2000 prior art (`PMID:10978188`); `US6884803B2` expired; `US11345702B1` & `CHEMBL6115043` distinct scaffolds | Analog redesign needed to build new COM IP |
| **MoU Patent (Aging 15-PGDH)** | `HIGH` | Stanford `WO2020252146A1` / `US20220304992A1` / `EP3423067B1` target-level claims | Formal legal claim-charting / license assessment |
| **Target Validation Gap** | `HIGH` | `0` exp. `15-PGDH` records; docking misses `TYR151`/`SER138`/`LYS155` (`P15428`) | Biochemical `IC50` (orthogonal LC-MS/MS + detergent) |
| **GluN2B (NR1A/2B) Off-Target** | `CRITICAL` | Exp. `IC50 = 220 nM` (`CHEMBL747072`); `Cmax,u` squeeze unless `15-PGDH IC50 ≤ 2.4 nM` (90% TE) | Mandatory counter-screen; peripheralize (raise PSA) |
| **hERG / QTc Cardiotoxicity** | `HIGH` | Untested (`0/64` analogs); class: ifenprodil `100 nM`, traxoprodil `IC20 150 nM` (`PMID:19011431`) | Manual patch-clamp hERG (`IC50 ≥ 10 µM` target) |
| **α1-Adrenergic / D2 Off-Target** | `HIGH` | Untested on hit; `CHEMBL117260` α1 `500 nM`, D2 `2,600 nM` (falls risk) | Radioligand panel; test `4-OH-pip` (`110×` cleaner α1) |
| **CYP MBI / TDI / DILI** | `HIGH` | Dundee `C#C` alert (`160`); arylalkyne ketene/oxirene bioactivation (`PMID:31203694`) | CYP3A4/2D6/2C9 IC50 shift (`+NADPH`), GSH trapping |
| **Ames / Genotoxicity** | `LOW–MOD` | Parent BTA (`95-14-7`) OECD 471/474 negative; derivative untested | Mini-Ames ±S9 + in vitro micronucleus |
| **On-Target Oncology (Chronic)** | `HIGH` | `15-PGDH` tumor suppressor (`PMID:16880406`, `18593902`, `19470469`) | Intermittent/pulsed or local dosing; GI surveillance |
| **PubChem / ADME Data Gap** | `MOD` | PubChem `HTTP 429`; zero `fu`, CLint, `Kp,uu`, solubility | Rat/human microsomes, PPB, MDCK-MDR1, logD |

**Go/No-Go Recommendation:** Hold progression as a lead (`DOWNGRADE_RISK`). Only advance to hit-to-lead redesign if **(1)** orthogonal human `15-PGDH IC50 ≤ 20 nM` (ideally `≤ 2.4 nM`), **(2)** `hERG IC50 / Cmax,u ≥ 30×`, **(3)** no NADPH-dependent CYP TDI (`<1.5×` shift), **(4)** peripheralization + alkyne replacement + `4-OH-piperidine`/non-basic modification eliminate NR2B/α1/D2/C#C liabilities while establishing novel COM IP, and **(5)** Stanford MoU FTO (`WO2020252146A1` family) is legally cleared.