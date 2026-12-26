# Primary Audit: Brequinar (`nlrp3_BROAD_00783`)

**Target:** Human NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`, 1,036 aa)  
**Compound:** Brequinar (`CHEMBL38434`; Na salt `CHEMBL300058`) | DuP-785, NSC 368390, Bipenquinate  
**IDs:** CAS `96187-53-0` (free acid; Na salt `96201-88-6`, PubChem CID `23663964` — also tagged HCl in one PubChem entry) | CID `57030` | `C23H15F2NO2` (MW `375.37`) | InChIKey `PHEZJEYUWHETKO-UHFFFAOYSA-N`  
**SMILES:** `Cc1c(-c2ccc(-c3ccccc3F)cc2)nc2ccc(F)cc2c1C(=O)O`  
**Verdict / Regimen:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)*

## 1. Executive Summary

Brequinar is an unapproved **Phase 2** oral **hDHODH** inhibitor (`CHEMBL1966`, median `IC50 = 8.4 nM`, `Ki = 12.0 nM`). Despite stable docking in the NLRP3 NACHT/MCC950 pocket (`-9.665 kcal/mol`, MD `RMSD = 1.027 Å`), it is decisively rejected:

1. **Severe clinical toxicity:** Dose-limiting thrombocytopenia (`<25×10³/µL`), mucositis, desquamative dermatitis, febrile neutropenia, GI toxicity (incl. colonic perforation), transaminitis, and high SAE rates (`NCT03760666`, `PMID:2743343`, `PMID:2369734`), plus repeat-dose mitochondrial/renal toxicity at `0.3 µM` in human RPTEC/TERT1 cells (`PMID:39900124`).
2. **Opposing NLRP3 biology in vivo:** Zero ChEMBL NLRP3 bioactivity (`CHEMBL1741208`). Worse, topical brequinar **induces** pyoderma gangrenosum (PG)-like ulcers with NETosis, IL-1β-primed neutrophils, gut inflammation, and **NLRP3/caspase-1 inflammasome activation** in mice (`PMID:37475852`, `PMID:42604100`).
3. **No selectivity window over `hDHODH`:** At `100 mg PO QD` (`NCT04575038`), estimated `C0,u = 46–66 nM` and `Css,avg,u = 24–25 nM` (`fu = 0.0039–0.004`) already hit **`2.9–7.8× hDHODH IC50`**, driving systemic pyrimidine depletion, immunosuppression, and embryotoxicity before any unvalidated NLRP3 engagement (`Tanimoto = 0.178`).

## 2. Novelty, Structure & ChEMBL Pharmacology

### 2.1 NLRP3 Novelty & Structural Pose
- **PubMed/ChEMBL novelty:** `0` bioactivities for `CHEMBL38434`/`CHEMBL300058` vs `CHEMBL1741208`; no evidence of direct NLRP3 inhibition. Instead, brequinar-induced murine PG models show conserved **NLRP3/caspase-1** activation (`PMID:37475852`, `PMID:42604100`). While brequinar reduces DHODH-derived ESR radicals (`PMID:30663496`), DHODH blockade promotes lipid peroxidation/ferroptosis (`PMID:37875895`, `PMID:42882788`) and Nrf2/p53/UPR/inflammatory stress (`PMID:39900124`).
- **Pocket mapping:** All 10 contacts match `Q96P20`: `ALA227/228` (Walker A, `226–234`), `MET408`, `ILE411`, `THR439`, `TYR443` (NACHT, `220–536`), and `PHE575`, `ARG578`, `LEU628`, `ASP662` — the CRID3/MCC950 allosteric site in `7ALV` (`2.835 Å`, `RM5`/`ADP`, `PMID:34687713`) and `7PZC` (`3.9 Å`).

| Metric | Brequinar (`BROAD_00783`) | MCC950 (`CHEMBL5399888`) | NT-0796 (`CHEMBL5409389`) |
| :--- | :---: | :---: | :---: |
| Docking `consensus`/`conf1`/`conf2` | `-9.665` / `-9.657` / `-9.674 kcal/mol` | Crystal ref. (`7ALV`/`7PZC`) | — |
| Implied `Kd` (298 K) / LE / `LLE` | `82.3 nM` / `0.345 kcal/mol/HA` / `1.48` | SPR `Kd = 22.9 nM` (`CHEMBL6151225`) | — |
| `XLogP` / `max_tanimoto` | `5.6` / `0.1781` | Diarylsulfonylurea ref. | — |
| Contacts / Polar / MD `RMSD` / `E_int` | `12` / `3` / `1.027 Å` / `-44.83 kcal/mol` | — | — |
| Measured NLRP3 `IC50` | **None (`n=0`)** | `8.1 nM` (THP-1) | `0.32 nM` (`CHEMBL5370650`) |

*Assessment:* High lipophilicity (`XLogP = 5.6`, 4 aromatic rings) yields poor `LLE` (`1.48`) and classic docking score overestimation; MD stability alone does not overcome low scaffold similarity or opposing in vivo biology.

### 2.2 Primary & Off-Target Profile (`CHEMBL38434`, n=273; `CHEMBL300058`, n=111)

| Target / Assay | Source | Potency | Note |
| :--- | :--- | :--- | :--- |
| **hDHODH** (mitochondrial) | `CHEMBL1966` (`n=25`) | `IC50 = 0.48–39.8 nM` (med. **`8.4`**, IQR `5.0–12.0`); `Ki = 12.0 nM` | Comp. vs ubiquinone (`PMID:11329288`); `LLE = 2.48` |
| Rat DHODH / HEK-293 ISRE | `CHEMBL2383` / `CHEMBL4680118` | `IC50 = 33–367 nM` / `EC50 = 55.0 nM` | Species shift vs hDHODH |
| Human MLR / PBMC / Jurkat | `CHEMBL612558`, `CHEMBL4130632`, `CHEMBL4004863` | `IC50 = 15 nM` / `3.74–4.30 µM` / `0.20–0.93 µM` | Jurkat 30% death `45 µM`; Caco-2 `CC50 = 231 µM` |
| Tumor lines (`U-937`, `HCT-15`, `MOLM-13`, `MDA-MB-468`, `HCT-116`, `MOLT-4`, `THP-1`, `K562`, `OCI-AML2`) | `CHEMBL4715855`, `CHEMBL4699538`, `CHEMBL3864183`, `CHEMBL5584234` | `IC50`/`EC50 = 44–249 nM` | Broad antiproliferative toxicity |
| Antiviral (DENV/WNV/YFV/SARS-CoV-2/EV70/CVB3/FluA) | `CHEMBL4402534`, `CHEMBL5518183`, `PMID:33437396` | `EC50 = 29–460 nM` | Host pyrimidine depletion |
| **DHFR (CURATION TYPO)** | `CHEMBL202` (`CHEMBL4004863`, `PMID:28235702`) | Listed `1.8 nM` | Assay uses aa `31–395`, *E. coli* `pyrD` = **hDHODH**, not DHFR (187 aa) |
| ALKBH5 | `CHEMBL3621037` (`CHEMBL5584234`, `PMID:38805939`) | Listed `710 nM` | Review table entry; unverified |
| hERG / CYP / UGT / SULT | ChEMBL | **No `IC50`/`Ki` data** | `CYP1A/3A` induced in PHH (`PMID:39900124`) |

## 3. ADME, Human PK & Free-Concentration Math

| Parameter | Value | Source |
| :--- | :--- | :--- |
| MW / `XLogP` / `ALogP` / `TPSA` / `QED` | `375.37` / `5.6` / `5.85` / `50.19 Å²` / `0.488` | `CHEMBL38434`, CID `57030`; 1 Ro5 viol. (`LogP>5`), PBS pH 7.4 sol. `359 µM` (`CHEMBL4004863`) |
| `HBD` / `HBA` / `RotB` / Arom. Rings | `1` / `2` (`5` w/ F) / `3` / `4` | Weak acid; no ChEMBL structural alerts |
| Oral `%F` | Mouse **`72%`**; Rat **`~100%`**; Human: orally active, exact `%F` unpublished in checked abstracts | `CHEMBL4699538`, `PMID:8475566`, `PMID:9506007` (delivery formulation won't fix systemic tox) |
| Plasma binding (`fu`) | **`98.83–99.61%` bound** (`fu = 0.0039` plasma, `0.0117` serum; `0.4%` donor plasma) | `CHEMBL4699538`, `CHEMBL4130632`, `PMID:7987984` (HSA; `fu` `0.4%→1.6%` at `0.076–1.5 mM`) |
| `Vdss` / `CL` (human) | `Vdss = 4.4–10.6 L/m²` (mean `9.0 ± 2.9` ≈ **`16.2 L`**); IV `CLt = 19.2 mL/min/m²` (`~34.6 mL/min`) or `6.9–22.1 mL/min`; PO `CL/F = ~30 mL/min` (cancer), **`12–19 mL/min`** (+CsA) | `PMID:2632251`, `PMID:2743343`, `PMID:9506007`; nonlinear `>1,500 mg/m²`; `Vmax` `45→30 (µg/mL)/h` d1→d5 (`PMID:2369734`) |
| `t1/2` / Metabolism / Excretion | **`8.1 h`** (d×5 IV), **`12.5–25.0 h`** (q3w IV), **`13–18 h`** (PO+CsA). Renal `CL` `0.04–0.4 mL/min`; 7-d urine `0.4–8.3%`, feces `7.7–18.3%`; HLM `t1/2 > 3 h`. QD accum. `1.15–2.06×` | `PMID:2743343`, `PMID:2632251`, `PMID:9506007`, `CHEMBL4699538`; metabolites in urine/feces; no human UGT/SULT/CYP isoform data |
| CNS / BBB | **Poor / limited** (fails ongoing CNS EAE unless intracerebral); CSF abstract unavailable | `PMID:1577953`, `PMID:42119261`, `PMID:3220087` |

**Free-concentration comparison** (`Vdss = 16.2 L`, `F = 0.72–1.0` upper-bound `C0 = F·Dose/Vdss`, `Css,avg = (Dose/τ)/(CL/F)`, `fu = 0.0039–0.004`):

| Regimen | Est. Total `C0` / `Css,avg` | Unbound (`fu = 0.0039–0.004`) | Ratio vs `hDHODH` (`8.4 nM`) | Ratio vs Dock `Kd` (`82 nM`) / `1–10 µM` |
| :--- | :---: | :---: | :---: | :---: |
| `50 mg PO QD` (`NCT05166876`) | `C0`: `5.9–8.2 µM` (`2.2–3.1 µg/mL`) | `23–33 nM` | **`2.7–3.9×`** | `0.28–0.40×` / `0.002–0.03×` |
| `100 mg PO QD` (`NCT04575038`, `NCT04425252`) | `C0`: `11.8–16.4 µM`; `Css`: `6.17 µM` (`2.3 µg/mL`; `15.4 µM` +CsA) | `C0,u`: **`46–66 nM`**; `Css,u`: **`24–25 nM`** (`60–62` +CsA) | **`2.9–7.8×`** *(`fu=0.0117` → `139–192 nM`)* | `0.29–0.80×` / `0.002–0.07×` |
| `200 mg PO QD` (`NCT05166876`) | `C0`: `23.7–32.9 µM` (`8.9–12.3 µg/mL`) | `92–132 nM` | **`11–16×`** | `1.1–1.6×` / `0.009–0.13×` |
| `250 mg/m² IV` (`450 mg` MTD) | `C0`: `74.0 µM` (`27.8 µg/mL`) | `289–296 nM` | **`34–35×`** | `3.5–3.6×` / `0.03–0.30×` |
| Rat tox. threshold (`PMID:8516940`) | `42.6 µM` (`16 µg/mL`) | `166 nM` | **`20×`** | Morbidity/mortality cutoff |

Rat immunosuppressive plasma levels (`1–3 µg/mL` = `2.7–8.0 µM`, `PMID:1412717`) match `100 mg PO QD` (`Css ≈ 2.3 µg/mL`). Even `20 mg QD` (`Css,u ≈ 4.9–12.3 nM`) engages `0.6–1.5× hDHODH IC50` without covering an unvalidated NLRP3 site.

## 4. Clinical Trials & Safety Matrix

- **`NCT04575038` (CRISIS2, Ph2, completed, n=115, `100 mg PO × 5d`):** No efficacy (median Δlog10 viral load `-1.651` vs `-1.881` placebo; shedding `12` vs `8 d`); SAE 1/56 vs 0/59; nausea 2/56, rash 1/56.
- **`NCT04425252` (Ph1/2, completed, n=25, hospitalized COVID-19, `100 mg PO × 5d`):** **SAEs 3/15 (20%) vs 1/8 (12.5%)** (angina, pneumonia, dyspnea); **ALT↑ 2/15 vs 0/8; hyperglycemia 3/15 vs 0/8**; Grade 3/4 1/15 vs 1/8.
- **`NCT05166876` (Ph2, terminated — low cases, n=26, `50–200 mg × 5d ± dipyridamole`):** 0 SAEs; minor GI/rash.
- **`NCT03760666` (Ph1/2, terminated — no efficacy/COVID, n=17 R/R AML, `200–500 mg/m² PO ± ribavirin`):** **SAEs 10/17 (59%)**, 6 deaths; mucosal inflammation (2/5 C1), stomatitis, febrile neutropenia, diarrhea, bacteremia, **large intestine perforation**, thrombocytopenia, anemia, creatinine↑, AFib, brady/tachycardia.
- **Solid-tumor Ph2 (`1,200 mg/m² IV wkly`):** Grade 3/4 toxicity `36%` lung (`PMID:8384937`, n=53), `35%` GI (`PMID:8349438`, n=86), `50%` breast (`PMID:8256771`, n=34); inactive (`PMID:1450049`, `PMID:30663496`).

| Safety Axis | Assessment | Citations |
| :--- | :--- | :--- |
| Myelosuppression / Immune | **SEVERE DLT:** Platelets `<25×10³/µL`, neutropenia, lymphopenia; WBC DHODH off ≤1 wk, uridine `↓40–85%` | `PMID:2743343`, `PMID:2164443`, `NCT03760666` |
| Mucocutaneous / GI | **SEVERE DLT:** Desquamative dermatitis, mucositis, colonic perforation; murine PG ulcers/NETs | `PMID:2369734`, `NCT03760666`, `PMID:37475852` |
| Hepatic / Mitochondrial / Renal | **HIGH:** Reversible `ALT↑` (humans); RPTEC/TERT1 toxicity at `0.3 µM` (5d repeat) & impaired respiration | `PMID:39900124`, `NCT04425252` |
| Cardiac / hERG / QT | No direct hERG `IC50`; AFib/brady-/tachycardia & angina SAEs in trials (confounded) | `NCT03760666`, `NCT04425252` |
| Teratogenicity / DDI | **HIGH CLASS RISK:** Disrupts trophoblast fusion (`PMID:42291278`). D5 `Vmax` drop, CsA `CL/F ↓2×`, NSAID displacement | `PMID:2369734`, `PMID:9506007`, `PMID:2329509` |
| Regulatory / GHS | Unapproved (no BBW/FDA label; 1 FAERS). GHS Warning: `H302/312/332/315/319/335` | OpenFDA 404, CID `57030` |

## 5. Commercial Access & Recommendation

Not FDA/EMA approved (`Max Phase 2`, Drugs@FDA/OpenFDA `404`), **not OTC**, and **not a generic**. Available strictly as a research chemical (CAS `96187-53-0`; Na salt `96201-88-6`, PubChem vendors listed).

**Final Verdict: `REJECTED_CLINICAL_SAFETY`.** Brequinar's cytotoxic antimetabolite DLTs, `nM` `hDHODH` toxicity ceiling, poor `LLE`/selectivity, and **pro-inflammatory NLRP3/caspase-1/IL-1β activation in vivo** (`PMID:37475852`, `PMID:42604100`) rule out chronic or pulsed aging use. Deprioritize `hDHODH`-active 4-quinolinecarboxylic acids for NLRP3 and focus on selective MCC950/CRID3 chemotypes.