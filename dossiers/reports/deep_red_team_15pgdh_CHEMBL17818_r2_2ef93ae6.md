<!-- task_key=deep_red_team:15pgdh_CHEMBL17818:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `15pgdh_CHEMBL17818` (`CHEMBL17818`)

**Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (15-PGDH / `HPGD`, `CHEMBL1293255`, `UniProt:P15428`)  
**Review Round:** Tier 6 `deep_red_team` (r2) | **Prior Verdict:** `PROMISING_NOVEL` → **Revised Verdict:** **`DOWNGRADE_RISK`**

---

## 1. Executive Verdict & Major Red-Team Corrections

`CHEMBL17818` (**N-[3-(naphthalen-2-ylmethoxy)phenyl]ethanesulfonamide**; PubChem `CID 13912279`; InChIKey `JJXHXICQNSSQHO-UHFFFAOYSA-N`) is **downgraded from `PROMISING_NOVEL` to `DOWNGRADE_RISK`** on four independent empirical and translational grounds:

1. **Prior "mild benign CysLT1 (42% inhib)" triage is factually mischaracterized.** The sole bioactivity record (`CHEMBL680880` / PubChem `AID 76253`, `PMID:2498516`) is **not** a 10 µM in vitro screen; it is an **in vivo guinea pig intraduodenal (i.d.) `50 mg/kg` (~146 µmol/kg) LTD4-induced bronchoconstriction assay**, confirming substantive oral/i.d. absorption and true CysLT1 antagonism in vivo.
2. **Severe pharmacological paradox in the legacy Wyeth scaffold (`Wy-48,252` / ritolukast).** Only two surgical edits separate `CHEMBL17818` from Phase 2 discontinued drug **ritolukast (`CHEMBL17344`, 0.474 ChEMBL Tanimoto)**, which hits `CysLT1` (`Ki = 35 nM`), `5-LOX` (`IC50 = 2.0–4.6 µM`), `COX/TxB2` (`IC50 = 3.3–9.1 µM`), **and suppresses `PGE2` synthesis (`IC50 = 4.3 µM`, `PMID:2454830`)**—directly opposing the therapeutic goal of 15-PGDH inhibition—while also carrying **OXPHOS uncoupling** flags in Tox21/MITOTOX screening. Its closest `>= 0.70` Tanimoto analog (`CHEMBL277748`, `0.702`) produced **`-63.0%` inhibition** (paradoxical enhancement or toxicity/artifact) at `25 mg/kg i.d.`.
3. **Zero empirical 15-PGDH potency & missing catalytic proton-acceptor contact.** `0 / 26,086` ChEMBL records on `CHEMBL1293255` involve `CHEMBL17818` or any of `162` analogs down to `0.40` Tanimoto (`max_tanimoto = 0.2344`). Docking/MD (`-9.832 kcal/mol`, RMSD `1.044 Å`) contacts `SER138_A`, `GLN148_A`, `PHE185_A`, and `NAD302_A`, but **omits `TYR151` (catalytic proton acceptor) and `LYS155`** (`UniProt:P15428`, `PDB:2GDZ`).
4. **Method-of-use FTO encirclement + unresolved SureChEMBL patent hit + metabolic/on-target safety risks.** UniChem confirms exact presence in **SureChEMBL (`SCHEMBL10751084`)**, indicating patent-text indexing requiring manual document retrieval before synthesis/filing, while active aging/sarcopenia/joint 15-PGDH **method-of-use** patents encircle the indication. Lipophilic naphthalene bioactivation (`ALogP = 4.18`, `Fsp3 = 0.158`), O-dealkylation to masked 3-aminophenol / 2-naphthoic acid, and on-target chronic `15-PGDH` tumor-suppressor loss (`PMID:16880406`) preclude unmitigated chronic dosing.

> **Why `DOWNGRADE_RISK` rather than `PATENT_BLOCK`:** Although `SCHEMBL10751084` flags prior patent indexing (plausibly expired 1980s Wyeth LTD4 disclosures), no **verified active composition-of-matter (CoM) patent number** specifically claiming `CHEMBL17818` was retrievable via SureChEMBL/Google Patents/EuropePMC APIs. We therefore cannot substantiate an absolute `PATENT_BLOCK` CoM bar; active **MoU** claims (`WO2020252146A1`, `US20240100027A1`) remain a material commercial encumberment requiring counsel review.

---

## 2. Compound Identity, Physicochemistry & Binding-Site Audit

| Parameter | Verified Value | Source / Red-Team Assessment |
| :--- | :--- | :--- |
| ChEMBL / PubChem / SureChEMBL | `CHEMBL17818` / `CID 13912279` / `SCHEMBL10751084` | UniChem `src_id = 1, 22, 15`; Entrez `pccompound` |
| InChIKey | `JJXHXICQNSSQHO-UHFFFAOYSA-N` | Canonical match across ChEMBL, UniChem, PubChem |
| Canonical SMILES | `CCS(=O)(=O)Nc1cccc(OCc2ccc3ccccc3c2)c1` | Ethanesulfonamido–meta-phenyl–2-naphthylmethoxy ether |
| Formula / MW | `C19H19NO3S` / `341.43 Da` | `1 µg/mL = 2,928.9 nM`; `100 ng/mL = 292.9 nM` |
| `ALogP` / `XLogP` / `TPSA` | `4.18` / `4` / `55.40 Å²` | High lipophilicity → PPB likely `95–99%`, low solubility |
| `HBD` / `HBA` / `RotB` / `HA` | `1` / `3` (ChEMBL; `4` PubChem) / `6` / `24` | `0` Ro5 violations; `QED = 0.73` (`0.7316` pipeline) |
| Aromatic Rings / `Fsp3` | `3` (naphthyl + phenyl) / **`0.158`** (`3/19` C) | Flat, sp²-rich scaffold → CYP/hERG/solubility penalty |
| Structural Alert (ChEMBL) | MLSMR `Hetero_hetero` (`alert_id=1064`) | `*[N,S,O]-&!@[N,S,O][#6]` triggers on `S–N` (benign alone) |
| `NP-likeness` / Ro3 | `-1.42` / `N` | Synthetic fragment-divergent screening scaffold |
| Contact Residues (MD) | `ALA140, GLN148, GLY184, LEU139, LEU191, MET143, MET213, NAD302, PHE185, SER138` | Overlaps `UniProt:P15428` substrate pocket (`SER138, GLN148`) & `PDB:2GDZ` (`PHE185`); **lacks `TYR151` & `LYS155`** |

*Note on RDKit:* Local `rdkit` was unavailable; PAINS/Brenk/NIH SMARTS were audited manually against the verified structure and ChEMBL's `compound_structural_alert` table. Absence of classic PAINS cores holds, **but PAH/naphthalene epoxidation and benzylic O-dealkylation liabilities are invisible to PAINS filters**.

---

## 3. Patent / FTO & Liability Matrix

| Dimension | Finding / Verified Identifier | Risk Level | Red-Team Implication / Required Action |
| :--- | :--- | :---: | :--- |
| **Exact Structure Patent Indexing** | `SCHEMBL10751084` (UniChem `src_id=15`); SureChEMBL API returned HTTP 404; Google Patents / EuropePMC `SRC:PAT` returned 0 exact-string hits | **HIGH (Unresolved)** | Exact structure appears in at least one patent text (likely expired 1980s Wyeth LTD4 series linked to `PMID:2498516`), but **manual SureChEMBL/EPO/USPTO family pull** is mandatory to rule out active selection/combination patents. |
| **Core 15-PGDH Platform Patents** | `WO2013158649A1` / `US9790233B2` (Case Western); `US11345702B1` (Myoforte, 2022, `CHEMBL5729136`) | **MODERATE–HIGH** | Covers SW033291-type scaffolds & 15-PGDH modulation methods; low similarity (`0.2344`) reduces CoM overlap, not method claims. |
| **Aging / Sarcopenia / OA MoU** | `WO2020252146A1` (Stanford, Blau/Palla/Ho); `US20240100027A1` (Stanford, Blau/Bhutani) | **HIGH (MoU Block)** | Active method-of-use encirclement for aged muscle/sarcopenia and joint/OA rejuvenation via 15-PGDH inhibition → **licensing or differentiated indication required**. |
| **Clinical Competitor CoM Patents** | `WO2023009618A1` (Epirium Bio, bicyclic PGDH inhibitors); `WO2024254599A1` (Nimbus Discovery, HPGD inhibitors) | **LOW (CoM) / HIGH (Comp.)** | Distinct chemotypes (no CoM overlap expected with diarylmethoxy sulfonamide), but MF-300 is already in Phase 2b (`NCT07921420`) at `0.8 nM`. |
| **Biochemical Target Proof** | `0 / 26,086` `CHEMBL1293255` records; `0 / 162` analogs `>=0.40` Tanimoto tested on 15-PGDH | **CRITICAL** | Unvalidated in vitro. High false-positive risk from docking/MD alone; benchmark hits are `0.05–0.8 nM`. |
| **CysLT1 / Eicosanoid Off-Target** | `CHEMBL17818`: `42%` in vivo LTD4 inhib at `50 mg/kg i.d.` (`PMID:2498516`); ritolukast `PGE2 IC50 = 4.3 µM` | **HIGH** | In vivo CysLT1 activity already demonstrated; inherited `COX`/`PGE2` suppression would directly **antagonize** 15-PGDH pharmacology. |
| **AMES / Genotoxicity** | No empirical Ames data. Naphthalene → `1,2-epoxide` / `1,2-naphthoquinone` (`CYP2E1/1A2/3A4`); masked 3-aminophenol | **MODERATE** | Parent naphthalene often Ames-negative due to cytotoxicity, but **1,2-naphthoquinone causes clastogenicity / DNA adducts**; run Ames ±S9 + in vitro micronucleus. |
| **hERG / QT Liability** | No empirical hERG data. Neutral/weakly acidic sulfonamide (`pKa ~9.5–11.5`), `ALogP = 4.18`, 3 Ar rings, **no basic amine** | **MODERATE** | Lower classic hERG entrapment risk than basic methanesulfonamides (dofetilide/sotalol), **but `ALogP > 4` lipophilicity still mandates patch-clamp `hERG IC50`**. |
| **DILI / Reactive Metabolites / OXPHOS** | Ritolukast (`CHEMBL17344`) flagged as **OXPHOS uncoupler** (Tox21/MITOTOX); naphthalene GSH depletion; 2-naphthoic acyl glucuronide | **MODERATE–HIGH** | `EtSO2NH` (`pKa ~9.5–11.5`) is less protonophoric than `CF3SO2NH` (`pKa ~4–5`), reducing *not eliminating* uncoupling; GSH-trapping & HepG2/OXPHOS mandatory. |
| **On-Target Carcinogenicity (Class)** | `15-PGDH` KO: **7.6× colon tumors** in `ApcMin/+` mice, `2×` mucosal `PGE2` (`PMID:16880406`); pancreatic Kras (`PMID:30250298`) | **HIGH (Chronic)** | Prohibits naive lifelong dosing; requires **intermittent/pulse or time-bounded** regimens + polyp/cancer screening. |
| **Assay Interference** | No PAINS; `ALogP = 4.18`, 3 planar Ar rings → poor aqueous solubility & **colloidal aggregation** above `10–30 µM`; naphthalene UV fluorescence (`~320 nm`) | **MODERATE** | Add `0.01%` Triton X-100 detergent control + orthogonal SPR/DSF/LC-MS PGE2 readout (avoid NADH autofluorescence artifact at `340 nm`!). |

---

## 4. ChEMBL Close-Analog SAR & Selectivity Audit

Querying ChEMBL similarity across `CCS(=O)(=O)Nc1cccc(OCc2ccc3ccccc3c2)c1` returned **`3` compounds at `>=0.70` Tanimoto**, **`6` at `>=0.60`**, and **`162` at `>=0.40`** (only **`1` clinical compound**: Phase 2 discontinued `CHEMBL17344`, ritolukast).

| Compound (Tanimoto) | Key Structural Change | Target / Assay (`Doc` / `PMID`) | Quantitative Result | Red-Team Flag |
| :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL17818`** (`1.000`) | Parent (`2-naphthyl`, `EtSO2NH`) | `CHEMBL2094254` LTD4 bronchoconstriction, guinea pig **in vivo** (`CHEMBL680880`, `PMID:2498516`) | **`42%` inhib at `50 mg/kg i.d.`** | Oral/i.d. bioavailable; **not** "mild in vitro" |
| **`CHEMBL428514`** (`0.795`) | Phenyl → 2-naphthyl core (`MW 391.5`, `ALogP 5.33`) | `CHEMBL2094254` LTD4 guinea pig in vivo (`CHEMBL680880`, `PMID:2498516`) | `28%` inhib at `50 mg/kg i.d.` | Excess lipophilicity (`ALogP 5.33`) erodes potency |
| **`CHEMBL277748`** (`0.702`) | `Et` → **`CF3`** triflamide (`ALogP 4.68`) | `CHEMBL2094254` LTD4 guinea pig in vivo (`CHEMBL685980`, `PMID:2498516`) | **`-63%` inhib at `25 mg/kg i.d.`** | **Paradoxical potentiation / toxicity / artifact** |
| `CHEMBL17782` (`0.673`) | `2-naphthyl` → `2-quinolinyl` | `CHEMBL2094254` LTD4 / ovalbumin guinea pig (`CHEMBL1124479`, `PMID:2498516`) | **`83%`** LTD4 / `0%` OVA (`50 mg/kg i.d.`) | Single N-atom swap doubles CysLT1 activity |
| `CHEMBL18009` (`0.640`) | `2-naphthyl` → `benzothiophen-2-yl` | `CHEMBL2094254` LTD4 / ovalbumin guinea pig (`PMID:2498516`) | `13%` LTD4 (`25`) / `4%` OVA (`50 mg/kg`) | Sensitive to heterocycle substitution |
| `CHEMBL285624` (`0.600`) | `EtSO2` → `MeO2C-CO-` oxamate | `5-LOX` / `COX` rat PMN (`CHEMBL1123502`, `PMID:3090264`) | `5-LOX IC50 = 6.9 µM`; COX `<50%` @ `10 µM` | Eicosanoid enzyme cross-reactivity in scaffold |
| **`CHEMBL17344`** (`0.474`, **Ritolukast / Wy-48,252**, Ph2) | `2-naphthyl→2-quinolinyl` + `Et→CF3` | `CysLT1` / `5-LOX` / `COX` / `PGE2` / ADMET (`PMID:2454830`, `2780767`, `2104935`, `1635053`) | **`Ki = 35 nM`** (`pKB 7.6–7.8`); `5-LOX 2.0–4.6 µM`; `COX/TxB2 3.3–9.1 µM`; **`PGE2 IC50 = 4.3 µM`**; `F = 49–102%`, `t1/2 = 0.5–17.7 h` | **Opposing PGE2 blockade**; Phase 2 discontinued; **OXPHOS uncoupler** |
| `CHEMBL5086603` (`>=0.50`) | Sub-0.60 analog | `Androgen receptor` (`CHEMBL1871`, `CHEMBL5042532`) | `IC50 = 7.9 µM` (`pChEMBL 5.10`) | Minor nuclear-receptor counter-screen note |

**Takeaway:** Across `CHEMBL1124479` (48 Wyeth compounds), `CHEMBL17818` was a **weak, unoptimized LTD4 antagonist**, eclipsed by quinolinyl/triflamide congeners (`Wy-48,252`, `Wy-48,090`: `5-LOX IC50 = 0.23 µM`). Whether the `EtSO2NH`/naphthyl pair cleanly escapes `5-LOX`/`COX`/`PGE2`-synthesis inhibition is **completely untested** and is the #1 mechanistic liability.

---

## 5. Free-Concentration (`Cmax,u`), Potency & Benchmark Math

No human PK exists for `CHEMBL17818`. Benchmark exposure/potency anchors:
- **`SW033291` (`CHEMBL4061483`)**: `Ki = 0.1 nM`, `IC50 ≈ 1.5 nM` (`PMID:26068857`, `28398755`); `RLM t1/2 ≈ 7.3 min`, `cLogP ~5.8` (`PMID:34641449`); improved analog **`SW209415`** (`10,000×` more soluble, `PMID:29472361`).
- **Lead Series (`CHEMBL6115043`, `PMID:40104792`)**: `CHEMBL6151495` / `CHEMBL6170291` achieve **`IC50 = 0.05 nM`** (A549 cellular PGE2) and **`0.22–0.30 nM`** (biochemical).
- **Clinical Leader `MF-300` (Epirium Bio)**: human **`IC50 = 0.8 nM`** (mouse `1.0`, dog `1.5`, rat `4.0 nM`), cellular **`EC50 = 135 nM`**; Phase 1 **`NCT07613684`** (completed Oct 2025, `n=100`, SAD `75–800 mg`, MAD `75–200 mg QD × 5 d`): `Tmax = 1.17–2.58 h`, **`t1/2 = 12.2–15.9 h`**, mild AEs, no SAEs → Phase 2b **`NCT07921420`** (`75/200 mg QD × 24 weeks`, sarcopenia `>=65 y`, `n=225`).

### Required Total Plasma `Cmax` & Safety Margins for `CHEMBL17818` (`MW = 341.43`, `HA = 24`, `ALogP = 4.18`)

For reversible inhibition ($f_b = C_u / (C_u + K_i)$), 50% occupancy requires $C_{\max,u} = 1\times K_i$ and 80% occupancy requires $C_{\max,u} = 4\times K_i$. Redfern cardiac safety requires **`hERG IC50 / Cmax,u >= 30`**.

| Hypothetical `Ki` | `LE` / `LipE` (`ALogP 4.18`) | Assumed `fu` | Total `Cmax` for `50%` TE | Total `Cmax` for `80%` TE | Min `hERG IC50` (`30×`, @`80%` TE) | Off-Target Risk (`CysLT1 35 nM` / `PGE2-synth 4.3 µM`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1 nM`** | `0.514` / `4.82` | `0.01–0.05` | `20–100 nM` (`6.8–34.1 ng/mL`) | `80–400 nM` (`27.3–136.6 ng/mL`) | `≥0.12 µM` | Clean (unlikely without `TYR151` contact) |
| **`10 nM`** | `0.457` / `3.82` | `0.01–0.05` | `200–1,000 nM` (`68.3–341.4 ng/mL`) | `0.8–4.0 µM` (`273–1,366 ng/mL`) | `≥1.2 µM` | Marginal vs `CysLT1` if retained |
| **`100 nM`** | `0.400` / `2.82` | `0.02` | `5.0 µM` (`1,707 ng/mL`) | **`20 µM` (`6,829 ng/mL`)** | **`≥12 µM`** | **`CysLT1` likely engaged; DILI dose risk** |
| **`1,000 nM`** | `0.343` / `1.82` | `0.01–0.02` | `50–100 µM` (`17.1–34.1 µg/mL`) | **`200–400 µM` (`68.3–136.6 µg/mL`)** | **`≥120 µM`** | **Infeasible**: saturates `5-LOX/COX/PGE2-synth` & OXPHOS |

**Quantitative verdict on PK/PD:** Only if empirical **`15-PGDH IC50 <= 50 nM`** (with `LE >= 0.42`, `LipE >= 3.1`) and `fu >= 0.02` is `CHEMBL17818` competitive against the `0.05–0.8 nM` class leaders without tripping `CysLT1`, `COX/PGE2`, hERG, CYP DDI (`Cmax,u / Ki > 0.02`), or high daily-dose DILI thresholds.

---

## 6. Chronic vs Pulse Feasibility & Go / No-Go De-Risking Plan

Because `15-PGDH` acts as a colon/pancreas tumor suppressor (`PMID:16880406`, `30250298`, `35848891`), **chronic lifelong administration for aging is unsuitable without extensive carcinogenicity mitigation**. If `CHEMBL17818` survives enzymatic validation, development should mirror **bounded-duration (`≤24 week`, cf. `NCT07921420`) or intermittent/pulse dosing** (excluding adenoma/CRC/PDAC history).

**Mandatory Sequential Gate Criteria (stop immediately on any fail):**
1. **IP Gate (Week 0):** Manual SureChEMBL/USPTO/EPO pull for `SCHEMBL10751084` + FTO opinion against `WO2020252146A1` & `US20240100027A1`.
2. **Primary Target & Interference Gate (Week 1–2):** Recombinant human `15-PGDH` (`PGE2`/`NAD+`) dose-response **±`0.01%` Triton X-100** + orthogonal **LC-MS/MS `15-keto-PGE2`** (eliminating `340 nm` NADH/naphthalene fluorescence artifacts) + cellular A549 `PGE2` `EC50`. **Go threshold:** `IC50 ≤ 100 nM` (lead-worthy `≤ 20 nM`) and cellular `PGE2` **elevation** (not suppression!).
3. **Eicosanoid Counter-Screen (Week 2–3):** `CysLT1` binding (`Ki`), `5-LOX`, `COX-1/2`, and macrophage `PGE2` synthesis (`IC50 > 10 µM` required to prove absence of ritolukast-like paradoxical blockade), plus `AR` (`CHEMBL1871`).
4. **ADMET / Reactive-Metabolite / Safety Gate (Week 3–6):** Kinetic solubility, `PPB`/`fu`, `HLM`/`MLM` `t1/2` + MetID (quantify **O-dealkylation → 3-(ethanesulfonamido)phenol / 2-naphthoic acid** & **naphthalene-1,2-epoxide GSH adducts**), `CYP1A2/2C9/2C19/2D6/3A4` (±TDI), manual patch-clamp **`hERG IC50`** (`≥30× Cmax,u`), **HepG2/OXPHOS uncoupling**, **Ames ±S9**, and **in vitro micronucleus**.

---

## 7. Verified Citations & Databases

- **Primary Compound & Series:** `CHEMBL17818`, `CID 13912279`, `SCHEMBL10751084`, `AID 76253` (`CHEMBL680880`, `CHEMBL685980`), `CHEMBL1124479` (`PMID:2498516`, Musser et al., *J Med Chem* 1989;32:1176–1183); `CHEMBL1123502` (`PMID:3090264`, Musser et al., *J Med Chem* 1986).
- **Ritolukast (`CHEMBL17344`):** `PMID:2454830` (Chang et al., *Eur J Pharmacol* 1988); `PMID:2780767` (Hand et al., *Prostaglandins Leukot Essent Fatty Acids* 1989); `PMID:2104935` (`CHEMBL1124940`, *J Med Chem* 1990); `PMID:1635053` (`CHEMBL1125472`, *J Med Chem* 1992); `PMID:8709092` (`CHEMBL1129361`, *J Med Chem* 1996); OXPHOS uncoupling: MITOTOX/Tox21 profiling.
- **15-PGDH Benchmarks & Biology:** `UniProt:P15428`, `PDB:2GDZ`, `CHEMBL1293255`; `PMID:26068857` (Zhang et al., *Science* 2015); `PMID:28398755` (Antczak et al., *J Med Chem* 2017); `PMID:29472361` (Desai et al., *Haematologica* 2018); `PMID:33303683` (Palla et al., *Science* 2021); `PMID:34641449` (Mallipeddi et al., *Molecules* 2021); `PMID:36322935` (Hu et al., *J Med Chem* 2022); `PMID:40104792` (Rong & Liang, *ACS Med Chem Lett* 2025, `CHEMBL6115043`); `PMID:41308124` (Singla et al., *Science* 2026); `PMID:42228536` (Nalbandian et al., *PNAS* 2026).
- **Clinical Trials & Patents:** `NCT07613684`, `NCT07921420` (Epirium Bio `MF-300`); `WO2013158649A1`, `US9790233B2`, `WO2020252146A1`, `US11345702B1` (`CHEMBL5729136`), `WO2023009618A1`, `US20240100027A1`, `WO2024254599A1`.
- **On-Target Safety:** `PMID:16880406` (Myung et al., *PNAS* 2006); `PMID:30250298` (Arima et al., *Oncogene* 2019); `PMID:35848891` (Bu et al., *Cancer Sci* 2022).