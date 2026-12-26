# OpenAgingLab Tier 1 Primary Audit — BUTANSERIN (`CHEMBL1742433`) vs 15-PGDH (`CHEMBL1293255`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unfit as either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)*  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`HPGD` / `15-PGDH`, `CHEMBL1293255`, UniProt `P15428`, 266 aa, EC 1.1.1.141)

---

## 1. Executive Summary

**Butanserin** (`R-53393`, CAS `87051-46-5`, CID `65652`) is the C4-butyl homolog of the discontinued/ex-US antihypertensive **ketanserin** (`CHEMBL51`, C2-ethyl linker, `88.7%` ChEMBL structural similarity). Although docking predicts strong binding to 15-PGDH (`-9.893 kcal/mol`, theoretical `Kd = 56.0 nM` at 298 K; unvalidated by MD), **butanserin must be rejected on clinical safety and translational feasibility**:

1. **Zero human clinical PK/safety foundation:** Despite a `max_phase = 2.0` ChEMBL metadata flag (no linked `drug_indication`, `mechanism`, or `NCT` records; `0` trials on ClinicalTrials.gov; `Drugs@FDA` HTTP 404), only two primary preclinical rat publications exist (`PMID:6148393`, `PMID:2872314`).
2. **Extreme on-target cardiovascular collapse risk:** Butanserin is **335× more potent** than ketanserin (**2.3× more potent than prazosin**) as an α1-adrenoceptor blocker in vivo (`ED50 = 0.014 mg/kg`, `PMID:6148393`), predicting severe orthostatic hypotension, syncope, and falls in elderly populations.
3. **Severe class hERG / TdP / mortality liability:** Its near-identical clinical analog **ketanserin** (`88.7%` similar, shared `4-(4-fluorobenzoyl)piperidine`–`quinazoline-2,4-dione` hERG pharmacophore) potently blocks **hERG** (`IC50 = 110 nM`, HEK293 patch clamp, `PMID:18574455`), yielding a Redfern margin of only **`2.5×–8.9×`** (`<< 30×` required). Clinically, ketanserin prolongs QT (`+30 ms`) and QTc (`+20 ms`, `PMID:2285656`), causes **Torsades de Pointes (TdP)** (`PMID:2079190`), and produced **excess mortality with K+-losing diuretics** in the 3,899-patient PACK trial (`PMID:2495049`, `PMID:9546928`).
4. **Weak, fluorescence-confounded scaffold activity vs 15-PGDH:** Butanserin itself is untested on 15-PGDH, while ketanserin and altanserin were already screened in NCGC `AID 894` (`CHEMBL1614038`) and showed only weak micromolar potency (`3.55–39.8 µM`, plus a `562.3 nM` run explicitly flagged *"Potentially fluorescent"*, `R² = 0.4322`) — **`185×–817×` above** ketanserin's unbound human `Cmax,u`.

---

## 2. Candidate Identity, Properties & Lab/OTC Access

| Parameter | Verified Value (Source) |
| :--- | :--- |
| Name / Code / INN | Butanserin / `R-53393` / `UNII: 4I933V848G` |
| IDs | `CHEMBL1742433` · PubChem `CID 65652` · DrugBank `DB19943` · `DTXSID40236109` · `BDBM81980` |
| CAS Number | **`87051-46-5`** (verified, PubChem CID `65652`) |
| InChIKey | `MLDQSYUQSLUEPG-UHFFFAOYSA-N` |
| Formula / MW | `C24H26FN3O3` / `423.49 g/mol` (monoisotopic `423.1958 Da`) |
| SMILES | `O=C(c1ccc(F)cc1)C1CCN(CCCCn2c(=O)[nH]c3ccccc3c2=O)CC1` |
| Physchem | `ALogP 3.20` (ChEMBL) / `XLogP 3.3` (PubChem); `TPSA 75.17 Å²` (ChEMBL) / `69.7 Å²` (PubChem); `HBD 1`, `HBA 5`, `RotB 7`, `QED 0.47`, `Ro5 = 0` |
| ChEMBL Provenance | Only 2 records: `CHEMBL4651402` (IMI-CARE SARS-CoV-2) and `CHEMBL5095002` (WHO INN); `0` mechanism/warning/indication rows |
| Regulatory / OTC | **Not FDA-approved** (`Drugs@FDA` 404); **not OTC**; **not a cheap generic** (`ketanserin` ATC `C02KD01` is also not FDA-approved) |
| Research Vendors | Available strictly as research reagent (`57` PubChem SIDs; e.g., `HY-105798`, `CS-0026665`, `T25185`) |

---

## 3. Novelty, Analog SAR & Structural Docking Audit

### 3.1 Literature Novelty & Direct Target Activity
- **Direct novelty (butanserin):** `0` PubMed or EuropePMC hits link butanserin (`R-53393`) to `15-PGDH`/`HPGD`. Only two ChEMBL/PubChem bioassays exist for `CHEMBL1742433` — both SARS-CoV-2 VERO-6 cytotoxicity (`AID 1671498` / `CHEMBL4651403`, `IC50 > 19,952.6 nM` and `> 20,000 nM`). No `HPGD` assay tested butanserin.
- **Close-analog precedent (scaffold is NOT novel to HPGD screens!):** Querying ChEMBL similarity (`≥70%`) against `CHEMBL1293255` uncovers **5 existing `HPGD` qHTS records (`CHEMBL1614038` / PubChem `AID 894`, linked to `AID 2407`/`2427`/`2429`, `PMID:21072165`)** for close analogs:

| Compound (`ChEMBL` / `CID`) | Sim. | Assay (`SID`) | Potency (`pChEMBL`) | Outcome & QC / Curve Diagnostics |
| :--- | :---: | :--- | :---: | :--- |
| **Butanserin** (`CHEMBL1742433` / `65652`) | `100%` | Not tested | — | Untested on 15-PGDH; SARS-CoV-2 `IC50 > 20 µM` |
| **Ketanserin** (`CHEMBL51` / `3822`) | `88.7%` | `AID 894` (`26747132`) | `562.3 nM` (`6.25`) | **`Inconclusive`**; **flagged *"Potentially fluorescent"***; `R²=0.432`, class `-1.3`, eff. `113.2%`, 1 excl. pt |
| **Ketanserin tartrate** (`CHEMBL1256709` / `16219944`) | `88.7%` | `CHEMBL1614038` | `3,548.1 nM` (`5.45`) | `Active` (single MLSCN deposit; unconfirmed orthogonally) |
| **Ketanserin** (`CHEMBL51`) | `88.7%` | `CHEMBL1614038` | `7,943.3 nM` (`5.10`) | `Active` (weak µM) |
| **Ketanserin** (`CHEMBL51` / `3822`) | `88.7%` | `AID 894` (`11113781`) | `39,810.7 nM` (`4.40`) | **`Inconclusive`**; `R²=0.838`, class `-2.4`, eff. `27.9%` (*partial, poor fit*) |
| **Altanserin** (`CHEMBL62919` / `3033677`) | `72.9%` | `AID 894` (`11114223`) | `14,125.4 nM` (`4.85`) | `Active`; `R²=0.991`, class `-2.2`, eff. `71.8%` (*partial curve, clean fit*) |
| *SW033291 (Ref., `PMID:28398755`)* | — | Biochemical | `Ki = 0.1 nM` | Reference benchmark (10⁴–10⁵× more potent than analogs) |

- **NADH Fluorescence Interference Alert:** `AID 894` measures `NAD+ → NADH` turnover by fluorescence. Ketanserin itself is intrinsically fluorescent at **`λex = 332 nm / λem = 410 nm`** (`PMID:14648608`), directly overlapping the NADH optical window. This explains the *"Potentially fluorescent"* artifact flag on the `562.3 nM` outlier (`R² = 0.432`). Excluding that artifact, the quinazoline-2,4-dione / 4-fluorobenzoylpiperidine core delivers only **weak micromolar inhibition (`3.55–39.8 µM`)** — a 35,000–400,000× potency deficit vs `SW033291` (`Ki = 0.1 nM`, `PMID:28398755`).

### 3.2 Structural Docking vs Active Site (`P15428` / `PDB 2GDZ`)
- High-resolution crystal/cryo-EM structures exist (`2GDZ`, 1.65 Å, `PMID:21072165`; `8FD8`, 3.3 Å; `8CVN`, 2.4 Å; `8CWL`, 2.9 Å; `9PFL`, 1.65 Å; `9PFM`, 1.88 Å).
- `15-PGDH` catalytic triad (`UniProt P15428`) comprises **`SER138`, `TYR151` (proton acceptor), and `LYS155`**, alongside substrate-binding `GLN148`.
- Butanserin's docked pose (`consensus -9.893 kcal/mol`; `conf1 -10.017`, `conf2 -9.768`; `17` contacts, `5` polar; `max_tanimoto 0.175`) contacts `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`. While it sits in the hydrophobic substrate/cofactor tunnel touching `GLN148` and `NAD302`, it **lacks reported direct H-bonds to catalytic `SER138`, `TYR151`, or `LYS155`** and has **no MD stability check (`md_verdict: null`)**. Docking energies likely over-reward lipophilic buried contacts (`ALogP 3.20`, 31 heavy atoms), consistent with its analogs' `3.55–39.8 µM` real potency.

---

## 4. Quantitative Human PK, Delivery & Free-Concentration Math

> **Epistemic Disclosure:** **No human PK data exist for butanserin (`R-53393`).** Below, **ketanserin (`CHEMBL51`, 88.7% similar, `MW 395.43`)** is used as the best-matched human clinical surrogate (`40 mg BID` oral regimen). Higher lipophilicity in butanserin (`ALogP 3.20` vs `2.42`) is expected to *lower* `fu` and *increase* tissue/hERG partitioning relative to ketanserin.

| PK / Safety Metric | Butanserin (`R-53393`, Direct) | Ketanserin Surrogate (`CHEMBL51`, Human) | Source |
| :--- | :--- | :--- | :--- |
| Oral absorption / `%F` | **Unknown** (no human data) | **`>98%` absorbed; `%F = 50–52.7%`** (hepatic first-pass) | `PMID:2036747`, `PMID:3161741`, `PMID:6617728` |
| `Tmax` / `Vd` / `t1/2` | **Unknown** | `Tmax 0.5–2 h`; `Vd 3–6 L/kg`; `t1/2 12.4–19.1 h` (`28 h` in renal failure) | `PMID:2036747`, `PMID:3161741`, `PMID:2378791` |
| Metabolism / Excretion | **Unknown** (expected ketone reduction) | Ketone reduction → inactive **ketanserinol** (`~1,000×` weaker, `PMID:6482982`), partly reoxidized; `<2–4%` unchanged in urine | `PMID:2036747`, `PMID:6617728` |
| PPB / `fu` (plasma) | **Unknown** (`ALogP 3.20` → likely `<0.05`) | **`94.0–95.1%` bound** (`fu = 0.049–0.060`; up to `0.094` in `PMID:6196551`); main binder albumin; `+40%` `fu` in CKD | `PMID:3178920`, `PMID:6617728`, `PMID:6196551` |
| `Cmax,total` (`40 mg`) | **Unknown** | `100–140 ng/mL` SS (`253–354 nM`); elderly SS `155.1 ng/mL` (`392 nM`); SD `193 ± 98.2 ng/mL` (`488 ± 248 nM`) | `PMID:2036747`, `PMID:3161741`, `PMID:6617728` |
| **`Cmax,u` (unbound)** | **Unknown** | **`12.4–19.2 nM`** SS (`29.3–44.2 nM` SD/upper +1 SD; `33.1 nM` if `fu=0.094`) | Calculated |
| CNS / BBB Penetration | **Unknown** (`TPSA 70–75 Å²`, lipophilic basic amine → likely crosses BBB) | 5-HT2A CNS/PET scaffold (`[18F]altanserin` crosses BBB, `PMID:11354009`; ketanserin causes somnolence/dizziness, `PMID:3071462`) | `PMID:11354009`, `PMID:3071462` |
| Primary / Off-Target Potency | **In vivo α1 `ED50 = 0.014 mg/kg`** (`335×` stronger than ketanserin; `2.3×` stronger than prazosin); `α2/α1 > 357`; potent 5-HT2 | `5-HT2A Ki = 0.4–1.3 nM`; `H1 Ki = 2.0 nM`; `5-HT2C Ki = 44–100 nM`; `ADRA1A AC50 = 59–60 nM`; `5-HT2B Ki = 180 nM`; `D2 Ki = 240 nM` | `PMID:6148393`, `PMID:2872314`, ChEMBL |
| **hERG / `KCNH2`** | **Not measured** (higher `ALogP`/C4 linker = high hERG risk alert) | **`IC50 = 110 nM`** (HEK293 patch clamp); `380 nM` (oocytes, Y652-dependent); `AC50 = 1.77 µM` (binding); `2.39–3.55 µM` (Tox21/qHTS) | `PMID:18574455`, `PMID:18690396`, `PMID:37468498` |
| Other Ion Channels / CYP | **Not measured** | `Ito EC50 = 8.3 µM`, `ISus 11.2 µM`; `CYP2C19 2.51 µM`, `CYP2C9 3.98 µM`, `CYP3A4 20.0 µM`, `CYP1A2 39.8 µM` | `PMID:7923617`, ChEMBL |
| **Clinical Cardiac Safety** | **No human trials** | **QT `+30 ms`, QTc `+20 ms`** (40 mg BID); **TdP w/ positive rechallenge**; PACK (`n=3,899`): **QTc `>500 ms`** stops & **excess deaths w/ K+-losing diuretics** | `PMID:2285656`, `PMID:2079190`, `PMID:2495049`, `PMID:9546928` |

### Free-Concentration Exposure Math (Surrogate Ketanserin `40 mg BID` SS, `fu = 0.049`)
- **Unbound plasma peak:** `Cmax,u = 12.4–17.3 nM` (adults, `100–140 ng/mL`) and **`19.2 nM`** (elderly, `155.1 ng/mL`; `PMID:3161741`). Healthy SD (`193 ± 98.2 ng/mL`, `fu = 0.060`) reaches **`29.3–44.2 nM`**.
- **hERG Redfern Margin (`hERG IC50 110 nM / Cmax,u`):** **`5.7×–8.9×`** at steady state (`2.5×–3.8×` SD/upper +1 SD; `3.3×` if `fu = 0.094`) — **violating the regulatory `≥30×` safety threshold by 3–12×**.
- **15-PGDH Target-Coverage Gap (`Analog Potency / Cmax,u`):**
  - vs `ketanserin tartrate` (`3,548 nM`): **`185×–205×` shortfall** (vs `17.3–19.2 nM` `Cmax,u`).
  - vs `ketanserin` (`7,943 nM`): **`414×–459×` shortfall**.
  - vs `altanserin` (`14,125 nM`): **`736×–817×` shortfall**.
  - vs fluorescence-flagged outlier (`562 nM`): still **`29×–33×` shortfall** (and even vs unvalidated docking `Kd = 56.0 nM`, **`2.9×–4.5×` below `Cmax,u`** while exhausting the hERG margin!).
- **Delivery note:** Poor bioavailability is *not* the failure mode (`ketanserin` absorbs `>98%` orally with `~50%` `%F`). Sublingual/liposomal/phytosome bypass of hepatic first-pass would *worsen* peak `Cmax,u` and amplify hERG/TdP and α1-hypotensive toxicity without closing the `200×–800×` selectivity gap.

---

## 5. On-Target 15-PGDH Geroprotection vs Cancer Safety

Although 15-PGDH inhibition shows compelling preclinical regenerative/geroprotective biology — tissue repair (`PMID:26068857`), aged muscle rejuvenation (`PMID:33303683`), BBB/neuroprotection (`PMID:40397680`), and localized ocular therapy (`PMID:42748895`) — **15-PGDH is a potent in vivo colon tumor suppressor** (`Hpgd` KO raises intestinal tumors **`7.6-fold`** in *Min* mice and sensitizes C57BL/6J mice to AOM-induced adenomas/carcinomas by doubling PGE2, `PMID:16880406`). Thus, even *clean* 15-PGDH inhibitors generally warrant **intermittent pulse or localized regimens**, not chronic systemic dosing.

**Final Decision — `REJECTED_CLINICAL_SAFETY`:** Butanserin combines (i) **zero human PK/safety validation** (abandoned Janssen `R-53393`), (ii) **extreme directly measured α1-blockade (`335×` > ketanserin; severe orthostasis/fall hazard)**, (iii) **severe class hERG/QTc/TdP/PACK mortality liability** (`Redfern margin 2.5×–8.9×`), and (iv) **weak/fluorescence-confounded analog 15-PGDH potency (`185×–817×` above `Cmax,u`)**. Do **not** advance to MD simulation or wet-lab repurposing; if retaining the `15-PGDH` aging program, prioritize structurally distinct, hERG-clean, non-adrenergic scaffolds (or topical/localized `SW033291`-like chemotypes) for intermittent pulsing.