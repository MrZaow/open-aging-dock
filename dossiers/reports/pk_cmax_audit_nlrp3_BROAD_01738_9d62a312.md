<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01738 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Cmax Audit: Exatecan Mesylate (`BROAD_01738` / `DX-8951f`)

- **Candidate ID:** `nlrp3_BROAD_01738` | **Docking / MD:** Consensus `-9.504 kcal/mol` (`STABLE_BINDER`)
- **Proposed Target:** NACHT, LRR and PYD domains-containing protein 3 (**NLRP3**, `CHEMBL1741208`, UniProt `Q96P20`)
- **Canonical Pharmacology Target:** DNA topoisomerase 1 (**TOP1**, `CHEMBL1781`, UniProt `P11387`) — non-prodrug hexacyclic camptothecin poison
- **Identifiers:** Salt `CHEMBL3989759` (exatecan mesylate dihydrate, `C25H30FN3O9S`, MW `567.59 g/mol`, InChIKey `FXQZOHBMBQTBMJ-MWPGLPCQSA-N`); Free base `CHEMBL1614650` (exatecan / `DX-8951`, CAS `171335-80-1` [`PMID:11304942`], `C24H22FN3O4`, MW `435.46 g/mol`, InChIKey `ZVYVPGLRVWUPMP-FYSMJZIKSA-N`; base/dihydrate mass ratio `0.7672`)
- **Physicochemical Profile (`CHEMBL1614650`):** ALogP `2.47`, TPSA `107.44 Å²`, HBD `2`, HBA `7`, RotBonds `1`, Ro5 violations `0`, QED `0.45`
- **Regulatory Status:** **Not FDA/EMA approved** (`first_approval = None`, ChEMBL `max_phase = 3.0` for Pancreatic Neoplasms). Standalone IV development stalled after negative Phase 3 (`NCT00023972`, `PMID:16983112`). Modern clinical utility is restricted to **ADC/prodrug payloads** (e.g., deruxtecan/`DXd` analog in FDA-approved `Enhertu` `BLA761139` and `Datroway` `BLA761394`, or direct exatecan ADCs).
- **Verdict:** **`PK_SAFETY_BLOCK`** *(compounded by IV-only route, zero verified NLRP3 bioactivity, and sub-threshold chronic unbound exposure)*

---

## 1. Dosing Regimens, Oral Bioavailability (%F), and Food Effect

No FDA/EMA prescribing label, OTC dose, or approved **oral** formulation exists for exatecan mesylate (`oral = False` in ChEMBL; reviews `PMID:15377400`, `PMID:42419577`). All 16 single-agent/combination ClinicalTrials.gov studies (`DX-8951f` / exatecan mesylate) used **intravenous (IV) infusion** only. Oral bioavailability (`%F`) and food effect are **not clinically established (N/A)**. Like other camptothecins, oral delivery faces pH-dependent lactone-ring hydrolysis, poor permeability/solubility, and GI mucosal cytotoxicity (`PMID:11895891`, `PMID:42419577`).

| IV Schedule | Clinical Dose (RP2D / MTD) | 70 kg Adult (`1.8 m²` BSA) | Population / Source |
| :--- | :--- | :--- | :--- |
| Daily × 5 q3w (30 min IV) | `0.5 mg/m²/d` (MP) / `0.3 mg/m²/d` (HP) | `0.9 mg/d` / `0.54 mg/d` | Phase 1/2 solid tumors (`PMID:10963644`, `PMID:12871785`, `PMID:14586557`, `PMID:16062073`) |
| Daily × 5 q3–4w (30 min IV) | `0.9 mg/m²/d` (MTD `1.2–1.35 mg/m²/d`) | `1.62 mg/d` | Refractory leukemia (`PMID:12114413`) |
| Days 1 & 8 q3w (IV) | `2.0 mg/m²` (+ gemcitabine `1000 mg/m²`) | `3.6 mg/dose` | Phase 3 pancreatic `NCT00023972` (`PMID:16983112`) |
| Weekly × 3 of 4 wks (30 min IV) | `2.75 mg/m²` (MP) / `2.10 mg/m²` (HP) | `4.95 mg` / `3.78 mg` | Phase 1 solid tumors (`PMID:12796030`) |
| Once q3w (30 min IV) | `5.0 mg/m²` (RP2D; `6.65–7.1 mg/m²` MTD) | `9.0 mg` (`12.8 mg` MTD) | Phase 1 solid tumors (`PMID:11099328`, `PMID:11595695`) |
| 24 h CIVI q3w | `2.4 mg/m²` (MTD/RP2D) | `4.32 mg` | Phase 1 solid tumors (`PMID:11230496`) |
| 21-day CIVI | `0.15 mg/m²/d` (MTD; `0.30` >MTD) | `0.27 mg/d` | Phase 1 solid tumors (`PMID:12855627`) |

*(MP = minimally pretreated; HP = heavily pretreated; CIVI = continuous IV infusion.)*

---

## 2. Human Pharmacokinetic Parameter Table

> **Transparency note:** Open-access abstracts for `DX-8951f` report linear multi-compartment PK, clearance, volume, half-life, lactone ratios, and 21-day CIVI `Css`, but standalone **human plasma protein binding (`%PPB` / `fu`)** and raw tabular 30-min EOI `Cmax` values for free `DX-8951` were not directly retrievable (PubChem returned HTTP 429; paywalled JCO/CCR tables inaccessible). Where noted, FDA-labeled **DXd** (`C26H24FN3O6`, MW `493.49`, glycolamide-modified exatecan payload of `Enhertu`/`Datroway`) is presented strictly as a **separate comparator / `fu` sensitivity proxy**, never conflated with `DX-8951`.

| Parameter | Exatecan Mesylate (`DX-8951f` / Free Base `DX-8951`) | Comparator: Released `DXd` (FDA ADC Labels) | Source |
| :--- | :--- | :--- | :--- |
| Route / Formulation | IV infusion only; **no oral formulation** | IV ADC cleavage release (`5.4–6.4 mg/kg` q3w) | `PMID:10963644`, `BLA761139`, `BLA761394` |
| Oral Bioavailability (`%F`) | **Not established / N/A** (IV-only) | N/A (IV ADC) | `PMID:15377400`, `PMID:42419577` |
| Food Effect | N/A (IV-only) | N/A | Regulatory / ChEMBL |
| PK Linearity / Model | Linear, dose-proportional; 2- or 3-comp model | Linear (`3.2–8.0 mg/kg` T-DXd) | `PMID:10963644`, `PMID:16133799`, `BLA761139` |
| Systemic Clearance (`CL`) | Total: **`1.39–2.28 L/h/m²`** (`0.96 mL/min/kg` ≈ `4.0 L/h` / `70 kg`); Lactone: **`6.8 ± 2.8 L/h/m²`** | **`18 L/h`** (CV `28%`, `Enhertu`) | `PMID:11099328`, `11595695`, `12796030`, `12855627`, `12871785`, `14586557`, `18426954` |
| Volume of Distribution (`Vdss`) | **`12–20 L/m²`** (`0.44 L/kg` ≈ `30.8 L` / `70 kg`; Royce `~40 L`) | Central `Vc` (ADC): `2.7 L` (`Enhertu`) | `PMID:11230496`, `12871785`, `12942555`, `14586557`, `18426954` |
| Terminal Half-Life (`t1/2`) | **`6.7–9.5 h`** (up to `14 h` in 24 h CIVI); MRT **`7.6 h`** | Apparent `t1/2`: **`5.4–6.1 days`** (flip-flop) | `PMID:11099328`, `11230496`, `12796030`, `12871785`, `14586557`, `18426954`, `BLA761139` |
| Active Lactone Ratio | EOI (`30 min`): **`0.81 ± 0.06`**; `10 h`: **`0.15 ± 0.06`**; AUC ratio: **`0.30 ± 0.08`** (`0.16–0.43`) | Stable α-hydroxy lactone payload | `PMID:11595695` |
| Measured Human `Css` / `Cmax` | 21d CIVI MTD (`0.15 mg/m²/d`): **`Css = 6.88 ng/mL`** (CV `80.6%`, **`15.80 nM`** total); `0.30 mg/m²/d` (>MTD): **`19.41 ng/mL`** (`44.57 nM`) | `Enhertu` `5.4 mg/kg`: **`Cmax,ss = 4.7 ng/mL` (`9.52 nM`)**, `AUCss = 29 ng·d/mL`; `Datroway` `6 mg/kg`: **`2.8 ng/mL` (`5.67 nM`)** | `PMID:12855627`, `BLA761139`, `BLA761394` |
| Plasma Protein Binding (`fu`) | **Not directly retrieved** (modeled sensitivity `fu = 0.02–0.03` via DXd proxy; plus `fu = 1.0` worst-case bound) | **`97%`** bound (`fu ≈ 0.03`, `Enhertu`); **`98%`** bound (`fu ≈ 0.02`, `Datroway`); B/P ratio `0.6` | `BLA761139`, `BLA761394` |
| Metabolism (CYP / UGT) | Hepatic P450 (**`CYP3A4` & `CYP1A2`**); human urinary metabolites **UM-1** (4-hydroxymethyl) & **UM-2** (3-hydroxy); no auto-induction/inhibition | Primarily **`CYP3A4`**; **not a UGT substrate**; no CYP1A2/2B6/2C/2D6/3A inhibition or induction; itraconazole/ritonavir `~1.2×` exposure | `PMID:11193901`, `11304942`, `16133799`, `42265973`, `BLA761139` |
| Excretion | Predominantly **fecal/biliary** (preclinical); partial urinary excretion | Mainly biliary, then urinary, minor metabolism; moderate hepatic impairment increases DXd AUC **`2.5×`** (`Datroway`) | `PMID:11193901`, `42265973`, `BLA761394` |
| Transporters | Low MDR-1/P-gp cross-resistance; **very poor `BCRP/ABCG2` substrate** (minimal reversal by GF120918 in T8/MX3 cells) | Substrate of **OATP1B1, OATP1B3, MATE2-K, P-gp, MRP1, BCRP** (not an inhibitor) | `PMID:7559102`, `11193901`, `11309344`, `42832380`, `BLA761139` |
| BBB / CNS Penetration | **Human CSF / `Kp,uu` not reported.** TPSA `107.44 Å²` & HBD `2` disfavor high passive CNS uptake; primary amine ionizes at pH 7.4; pediatric CNS Phase 1 completed (`NCT00004212`), no CNS approval | Active in brain metastases/LMD (compromised BTB; `NCT05865990`) | `CHEMBL1614650`, `NCT00004212`, `NCT05865990` |

---

## 3. Unbound Concentration Math (`Cmax,u`) vs Target Potency

Using MW = `435.46 g/mol` (anhydrous `DX-8951`), `AUC = Dose / CL` (exact model-independent identity), and a 1-compartment constant-rate IV infusion equation `Cmax = (Dose / (T_inf × CL)) × (1 − exp(−(CL/Vdss) × T_inf))` with verified `CL = 2.0–2.1 L/h/m²` (`1.65` for Boige MTD), `Vdss = 18.2 L/m²` (`PMID:12871785`), and `T_inf = 0.5 h`:

- **Multi-compartment caveat:** Because `DX-8951` follows 2–3-compartment distribution (`PMID:10963644`, `PMID:16133799`), initial central volume `Vc < Vdss`, so **transient EOI peaks may exceed 1-compartment estimates by `~2–3×`** during infusion/distribution before collapsing rapidly (`t1/2 ≈ 6.7–9.5 h`).
- **Active lactone caveat:** Closed-lactone fraction is `0.81` at EOI (`30 min`) and `0.30` at steady-state/AUC (`PMID:11595695`).
- **Free concentration formula:** `Cmax,u = Cmax,total × fu`. Because standalone `DX-8951` human `fu` is unretrieved, below we evaluate both the **DXd FDA-label proxy (`fu = 0.02–0.03`)** and a **non-physiological upper bound (`fu = 1.0`)** to prove that even *ignoring* protein binding fails at chronic tolerable doses.

| Regimen & Basis | `AUC` (`ng·h/mL`) | `C_total` (`ng/mL` / `nM`) | `C_u` at `fu=0.02` (`nM`) | `C_u` at `fu=0.03` (`nM`) | Active Lactone `C_u` (`fu=0.03`, `nM`) | `C_u / 100 nM` (`fu=0.03`) | `C_u / 1 μM` (`fu=0.03`) | `C_u / 10 μM` (`fu=0.03`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `0.15 mg/m²/d` 21d CIVI MTD (**measured `Css`**) | `165 / d` | `6.88` / **`15.80`** | `0.316` | **`0.474`** | `0.142` (`×0.30`) | `0.0047×` | `0.00047×` | `0.000047×` |
| `0.5 mg/m²` qdx5 MP RP2D (1-comp EOI) | `250` | `26.7` / **`61.4`** | `1.228` | **`1.842`** | `1.492` (`×0.81`) | `0.0184×` | `0.00184×` | `0.000184×` |
| `2.0 mg/m²` d1,8 q3w Ph3 (1-comp EOI) | `1,000` | `106.9` / **`245.5`** | `4.910` | **`7.365`** | `5.966` (`×0.81`) | `0.0736×` | `0.00736×` | `0.000736×` |
| `5.0 mg/m²` q3w RP2D (1-comp EOI) | `2,381` | `267.0` / **`613.0`** | `12.26` | **`18.39`** | `14.90` (`×0.81`) | `0.1839×` | `0.01839×` | `0.001839×` |
| `7.1 mg/m²` q3w MTD (1-comp EOI) | `4,303` | `381.4` / **`875.9`** | `17.52` | **`26.28`** | `21.28` (`×0.81`) | `0.2628×` | `0.02628×` | `0.002628×` |
| `Enhertu` `5.4 mg/kg` **DXd** (FDA `Cmax,ss`) | `696` | `4.7` / **`9.52`** | — | **`0.286`** | `0.286` | `0.0029×` | `0.00029×` | `0.000029×` |
| *Worst-case `fu = 1.0`: 21d CIVI MTD `Css`* | — | **`15.80 nM`** | — | `15.80` | `4.74` (`×0.30`) | `0.158×` | `0.0158×` | `0.00158×` |

**Interpretation:** Even at the **single-dose IV q3w oncology MTD (`7.1 mg/m²`)**, free peak `Cmax,u` (`~17.5–26.3 nM`, or `~52–79 nM` allowing a `3×` central-compartment distribution spike) falls below `100 nM` (`0.18–0.26×` nominal 1-comp) and `~40–60×` below `1 μM`. At the only **chronic-infusion tolerable limit (`0.15 mg/m²/d × 21d`)**, unbound `Css,u` (`~0.32–0.47 nM`, or `15.8 nM` even if `fu=1.0`) is **`210–3,100×` below `100 nM–1 μM`**. By contrast, on-target **cytotoxic TOP1 inhibition** occurs at **`0.74–23.88 nM`**!

---

## 4. On-Target / Off-Target Potency & Safety Block

- **NLRP3 Evidence:** **`0` bioactivity records** in ChEMBL for `CHEMBL1614650` or `CHEMBL3989759` vs human NLRP3 (`CHEMBL1741208`). No peer-reviewed experimental validation linking exatecan to direct NLRP3 inhibition exists. (While `PMID:42784460` [2026] reports that *camptothecin* and *topotecan* polarize human microglia toward a `CD74^high/MHC^high` state with reduced IL-6/IL-8/MCP-1 in vitro, this stems from nuclear TOP1 stress and does not justify systemic exatecan for neuroinflammation or longevity.)
- **Potent Cytotoxic TOP1 Activity (`CHEMBL5528075` / `PMID:38421819`, 72 h MTT GI50):**
  - MCF7: `0.000322 μg/mL` = **`0.74 nM`** (free base; `0.57 nM` dihydrate salt)
  - HCT-116: `0.000347 μg/mL` = **`0.80 nM`** (`0.61 nM` salt)
  - A549: `0.000914 μg/mL` = **`2.10 nM`** (`1.61 nM` salt)
  - K562: `0.0104 μg/mL` = **`23.88 nM`** (`18.32 nM` salt)
  - Mean GI50 across 32 tumor cell lines was **`~6×` more potent than SN-38** and **`~28×` more potent than topotecan** (`PMID:7559102`).
- **Minor Off-Targets (ChEMBL):** HDAC6 (`CHEMBL4808148`: `45.55%` / `-8.12%` inhibition), SARS-CoV-2 3CL-Pro (`99.68%` at `20 μM`, non-antiviral at `10 μM` in Vero-6 `-0.15%`).
- **Clinical Safety Wall (Chronic Disqualifiers):**
  - **Severe dose-limiting myelosuppression** across every schedule: Grade 3/4 neutropenia **`30%–50%`**, thrombocytopenia **`13%–23%`**, anemia **`15%–25%`**, febrile neutropenia, and **treatment-related death from septic shock** (`PMID:10963644`, `14586557`, `16983112`, `17336054`). Neutropenia and thrombocytopenia correlate linearly with `AUC` and `Cmax` (`PMID:12796030`).
  - **Non-hematologic DLTs/toxicities:** Stomatitis (leukemia DLT, `PMID:12114413`), nausea/vomiting/diarrhea, fatigue, dyspnea (`36%` Grade 2/3, `PMID:17336054`), transient hepatic transaminase elevation (`PMID:11193901`, `11595695`), and **two unexpected cases of acute pancreatitis** (`PMID:11193901`). DE-310 macromolecular prodrug additionally caused Grade 3 **hepatotoxicity with veno-occlusive disease** (`PMID:15701859`).
  - **Class Boxed Warnings (`DXd` ADCs, `BLA761139`):** Severe, life-threatening, and **fatal interstitial lung disease (ILD) / pneumonitis** and **embryo-fetal toxicity** (clastogenic/genotoxic DNA-damage mechanism).

---

## 5. ClinicalTrials.gov Audit (Aging / Inflammation / Repurposing)

Querying ClinicalTrials.gov v2 for `exatecan OR DX-8951f` returned **`43` total trials** (`16` naked exatecan mesylate / `DX-8951f` trials; `27` ADC / peptide- or polymer-conjugate trials such as `NCT05464030` Precem-TcT [`PMID:40739424`], `NCT06657222` TUB-030, `NCT06685068` GEN1286 [terminated], `NCT07638891` HDM2020, `NCT07454642` AVA6103, and `NCT07549412` PROCEADE-CRC-03).

- **Aging / Longevity / Inflammaging / NLRP3 / Non-Oncology Trials:** **`0` trials.**
- **Representative Completed Naked Exatecan Mesylate Oncology Trials:**
  - `NCT00023972` — Phase 3 Pancreatic Cancer (+ gemcitabine vs gemcitabine; `n = 349`; median OS `6.7` vs `6.2 mo`, `P = 0.52`; Gr 3/4 neutropenia `30%` vs `15%`, `PMID:16983112`)
  - `NCT00004045` (Phase 2 Prostate), `NCT00004060` (Phase 2 Ovarian/Peritoneal, `PMID:14586557`), `NCT00004046` (Phase 2 Breast, `PMID:12942555`), `NCT00005091` (Phase 2 NSCLC, `PMID:12871785`), `NCT00003951` (Phase 2 Pancreatic), `NCT00005938` (Phase 2 Biliary, `PMID:16062073`), `NCT00041236` (Phase 2 Sarcoma, `PMID:17336054`), `NCT00017212` (Phase 2 Gastric), `NCT00004108` (Phase 2 Liver), `NCT00004866` (Phase 2 Cervical), `NCT00055939` / `NCT00055952` (Pediatric/Adult Sarcoma), `NCT00004047` (Phase 1 Leukemia/MDS), `NCT00045318` (Phase 1 Renal Dysfunction), `NCT00004212` (Phase 1 Pediatric CNS/Solid Tumors).

---

## 6. Final Verdict & Translational Recommendation

**Verdict: `PK_SAFETY_BLOCK`**

1. **Insurmountable chronic safety barrier:** Unacceptable therapeutic index for non-oncology/aging indications—sub-nanomolar to low-nanomolar genotoxic TOP1 poisoning (`0.74–23.9 nM`) drives dose-limiting myelosuppression, septic deaths, GI/hepatic toxicity, pancreatitis, genotoxicity/embryo-fetal toxicity, and ILD class liability.
2. **Route & exposure failure:** IV-only, no oral formulation/`%F`, short `t1/2` (`6.7–9.5 h`), labile lactone (`30%` AUC), and `Css,u` far below `100 nM–10 μM` at the protracted CIVI MTD.
3. **Zero target validation:** Docking score (`-9.504 kcal/mol`) reflects planar pentacyclic stacking without experimental NLRP3 binding (`CHEMBL1741208`: `0` entries). **Recommendation: Terminate `nlrp3_BROAD_01738` immediately** and deprioritize all camptothecin/TOP1-poison scaffolds for chronic NLRP3/inflammaging repurposing.