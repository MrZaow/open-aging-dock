<!-- task_key=pk_cmax_audit:ephx2_CHEMBL2107767 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Clinical PK & Target-Engagement Audit: Paliroden (`CHEMBL2107767`) vs. sEH (`EPHX2`)

**Task:** `pk_cmax_audit:ephx2_CHEMBL2107767` | **Verdict:** **`PK_LOW_EXPOSURE`**  
**Compound:** Paliroden (`SR57667`, `SR57667B`, `SR5-7667B`, `CIL001`; CAS `188396-77-2`; PubChem `CID 11567682`; DrugBank `DB05454`; UNII `17VJ76L90T`)  
**Target:** Soluble epoxide hydrolase (`EPHX2` / sEH; `CHEMBL2409`, *H. sapiens*) | **Docking / MD:** `-11.261 kcal/mol`, `STABLE_BINDER`  
**Phase:** Ph2 oral (Sanofi, discontinued 2007); Ph1b/2a transtympanic `CIL001` (Cilcare SAS, EU CTA authorised Nov 2026)

## 1. Executive Summary

Paliroden is a never-marketed, lipophilic 4-aryl-1,2,3,6-tetrahydropyridine (`C26H24F3N`, MW `407.48`, `XLogP 6.6`, `ALogP 6.70`, `TPSA 3.24 Å²`), designed by Sanofi as a biphenyl follow-on analog of xaliproden (`SR57746A`, `CHEMBL1512580`, Tanimoto `78.4%`). In four completed Sanofi Phase 2 trials (`n = 1,637` total enrollments; `1,247` excluding `LTS5283` extension) in early Parkinson's disease (PD) and mild-to-moderate Alzheimer's disease (AD), it was dosed orally at **`4 mg/day`** (**`2 mg` capsules**, `EudraCT 2004-001330-16`).

No FDA, DailyMed, or EMA label exists (OpenFDA `drugsfda`/`label`/`event`: HTTP 404). No peer-reviewed paper (`PMID:16472201` is the sole PubMed title/abstract hit for paliroden/`SR57667B`), CT.gov entry, or EUCTR record discloses human **`%F`**, **`Cmax`**, **`AUC`**, **`t1/2`**, **`fu`**, **`Vd`**, or **`BBB Kp,uu`**. ChEMBL has **`0` bioactivity/`EPHX2` records** for `CHEMBL2107767`. By first-principles mass balance at `4 mg/day`, modeled unbound `Cmax,u = Cmax,total × fu` is **`0.003–1.4 nM` single-dose** (`0.42 nM` mid-range steady-state at `10×` accumulation), falling **70× to >3×10⁶× below `0.1–10 µM` potency benchmarks**. Active 2026–2028 trials (`RESPLAND`, `REACT`) further pivot to **single transtympanic injection**, minimizing systemic exposure. Oral dose escalation (50–1,000×) is constrained by protocol-evidenced **CYP3A4 DDI, QTcB vigilance, and MPTP-like tetrahydropyridine alerts**. Verdict: **`PK_LOW_EXPOSURE`**.

## 2. Chemical Identity, Salts & Physicochemical Profile

| Field | Paliroden Free Base | Fumarate Salt | HCl Salt | Xaliproden (Analog) |
| :--- | :--- | :--- | :--- | :--- |
| ChEMBL / CID | `CHEMBL2107767` / `11567682` | NR / `172866723` | NR / `53422027` | `CHEMBL1512580` / `128919` |
| CAS / UNII | `188396-77-2` / `17VJ76L90T` | NR / `34PAS3CUV2` | `188396-54-5` / NR | `135354-02-8` / `V8QL94KNQO` |
| InChIKey | `CNEWKIDCGDXBDE-UHFFFAOYSA-N` | `CNKDAIHKQGBZGJ-WLHGVMLRSA-N` | `QXMXNPNKFAWJTP-UHFFFAOYSA-N` | `WJJYZXPHLSLMGE-UHFFFAOYSA-N` |
| Formula / MW | `C26H24F3N` / `407.48` | `C30H28F3NO4` / `523.54` | `C26H25ClF3N` / `443.94` | `C24H22F3N` / `381.44` |
| `XLogP` / `ALogP` | `6.6` / `6.70` | Salt | Salt | `6.2` / `6.19` |
| `TPSA` / HBD / HBA | `3.24 Å²` / `0` / `1` (`4` w/ F) | `77.8 Å²` | `3.2 Å²` | `3.24 Å²` / `0` / `1` (`4` w/ F) |
| RotB / ArRings / Ro5 | `5` / `3` / `1` (QED `0.45`) | — | — | `4` / `3` / `1` (QED `0.52`) |
| Clinical Oral Dose | `4 mg/d` | `3.11 mg` FB eq./4 mg | `3.67 mg` FB eq./4 mg | `1–2 mg/d` QD (`PMID:15204012`) |

*SMILES:* `FC(F)(F)c1cccc(C2=CCN(CCc3ccc(-c4ccccc4)cc3)CC2)c1`. *Unit math (MW `407.48`):* `1 ng/mL = 2.4541 nM`; `100 nM = 40.75 ng/mL`; `1 µM = 407.48 ng/mL`; `10 µM = 4,074.80 ng/mL`. *(Note: `203313-25-1` is unrelated spirotetramat.)* PubChem `CID 11567682` links **162 patent IDs** (e.g., `WO-1997001536-A1`, `WO-1999025363-A1`, `EP-0837848-B1`, `WO-2023118544-A1`, `WO-2024191125-A1`, `WO-2025111482-A1`, `WO-2026128463-A1`, `US-11548928-B2`; FTO requires claim-level legal review).

## 3. Clinical PK, ADME & Safety Parameter Table

| Parameter | Human Value (Paliroden) | Verified Source | Modeled Bound / Note |
| :--- | :--- | :--- | :--- |
| Regulatory Label | None (never marketed) | OpenFDA 404 | No FDA/DailyMed/EMA label |
| Oral Regimen | **`4 mg/d` (`2 mg` capsules)** | `NCT00220272` (`EudraCT 2004-001330-16` D.3); `NCT00228150`, `NCT00285025`, `NCT00285077` | All 4 Sanofi Ph2 trials (`n=1,637` enroll.) |
| Non-Oral Regimen | Single transtympanic inj. (`0.4 mL` `REACT`) | `NCT07472907` / `CTIS 2025-524383-37-00` (`PRD14291202`); `NCT07826507` | Poloxamer gel depot; minimal plasma PK |
| Oral `%F` | Not disclosed | 0 PubMed/EuropePMC PK hits; no results posted | Plausible `20–50%` (solubility + CYP3A4) |
| Food Effect | Not disclosed | No public clinical study | Positive effect likely (`XLogP 6.6`) |
| Metabolism / CYP | **CYP3A4 implicated**; UGT unknown | `EudraCT 2004-001330-16` E.4 excludes mod./strong CYP3A4 inhibitors/inducers | Protocol-confirmed CYP3A4 DDI concern |
| Plasma `fu` | Not disclosed | No human PPB published | Predicted `0.002–0.05` (PPB `95–99.8%`) |
| `Vd` / `Vss` | Not disclosed | No IV/oral NCA published | Lipophilic amine `3–20 L/kg` (`210–1,400 L`) |
| Total `Cmax` | Not disclosed (unreported sec. endpoint) | `NCT00220272`, `NCT00285025` (`hasResults: false`) | Modeled `4 mg` SD: `0.57–57.1 ng/mL` (`1.4–140 nM`) |
| Unbound `Cmax,u` | Not disclosed | `Cmax,u = Cmax,total × fu` | Modeled SD: **`0.0028–1.40 nM`** (`0.42 nM` mid-SS) |
| `AUC` / `t1/2` | Not disclosed | `CTIS 2025-524383-37-00` samples `0–672 h` (D28) | `R_acc` q24h: `2.0×` (`24 h`), `4.9×` (`72 h`), `10.6×` (`168 h`) |
| BBB Penetration | Human `Kp,uu` unknown | `TPSA 3.24 Å²`, `HBD 0`; `PMID:16472201` (neurogenesis); xaliproden rodent BBB (`PMID:10536012`) | High passive `Kp` likely, offset by high `fu,brain` binding |
| Safety Cutoffs | No public clinical toxicity halt | `EudraCT 2004-001330-16` E.4: `QTcB >430/450 ms`, `ALT/AST >2× ULN`, `Cr >110/90 µmol/L` | Local `RESPLAND` relaxes LFTs to `ALT/AST >5× ULN` |

## 4. Unbound Concentration Math (`Cmax,u` vs. Target `IC50`)

Using `Cmax,total = (F × 4 mg / Vd) × R_acc` (70 kg adult, MW `407.48`) and **`Cmax,u = Cmax,total × fu`**, with mid-range SS arithmetic: `(0.30 × 4×10⁶ ng / 700,000 mL) × 10 = 17.14 ng/mL = 42.07 nM`; **`Cmax,u = 42.07 × 0.01 = 0.4207 nM`** (`0.42%` of `100 nM`).

| Scenario (`4 mg` Oral, MW `407.48`) | `F`, `Vd`, `fu`, `R_acc` | `Cmax,total` (`ng/mL` / `nM`) | `Cmax,u` (`nM`) | `/ 100 nM` | `/ 1 µM` | `/ 10 µM` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Conservative SD (`XLogP 6.6`) | `0.20`, `1,400 L`, `0.002`, `1×` | `0.57` / `1.40` | **`0.0028`** | `0.00003` | `0.000003` | `0.0000003` |
| Mid-range SD | `0.30`, `700 L`, `0.01`, `1×` | `1.71` / `4.21` | **`0.0421`** | `0.00042` | `0.000042` | `0.0000042` |
| Mid-range SS (`t1/2 ~7 d`) | `0.30`, `700 L`, `0.01`, `10×` | `17.14` / `42.07` | **`0.4207`** | `0.00421` | `0.000421` | `0.0000421` |
| Optimistic SD | `0.50`, `210 L`, `0.05`, `1×` | `9.52` / `23.37` | **`1.1686`** | `0.01169` | `0.001169` | `0.0001169` |
| Upper-bound tissue SD | `1.00`, `70 L`, `0.01`, `1×` | `57.14` / `140.23` | **`1.4023`** | `0.01402` | `0.001402` | `0.0001402` |
| Aggressive SS bound | `1.00`, `210 L`, `0.01`, `10×` | `190.48` / `467.45` | **`4.6745`** | `0.04674` | `0.004674` | `0.0004674` |
| Extreme `3 L` plasma ceiling | `1.00`, `3 L`, `0.01`, `1×` | `1,333.3` / `3,272.1` | **`32.7214`** | `0.32721` | `0.032721` | `0.0032721` |

**Target context (`EPHX2`):** `CHEMBL2409` has 3,360 `IC50` records (page-1 `n=100`: min `1.1 nM`, median `610.0 nM`, max `500,000 nM`) and underpins neuroinflammation in PD (`PMID:29735655`, `PMID:32369955`). Reaching `Cmax,u ≥ IC50` at `4 mg/d` requires **sub-nM `EPHX2` potency (`≤0.4 nM`)**—unlikely since paliroden lacks a canonical urea/amide HBD warhead (`HBD = 0`) and has `0` measured `EPHX2` records; docking (`-11.261 kcal/mol`) likely reflects lipophilic burial (`XLogP 6.6`).

## 5. ClinicalTrials.gov, EUCTR & CTIS Trials

| Trial ID (Code) | Indication | Route / Dose | Phase / Status / N | PK / Endpoint Summary |
| :--- | :--- | :--- | :--- | :--- |
| `NCT00220272` (`ACT5288`; `EudraCT 2004-001330-16`) | Early PD | Oral `4 mg/d` (`2 mg` cap) | Ph2 / COMPLETED (2004–07) / `183` | `18F-Dopa PET`; plasma SR57667 sec. obj.; CYP3A4 & QTcB excl.; no results |
| `NCT00228150` (`EFC5287`) | Early PD | Oral `4 mg/d` | Ph2 / COMPLETED (2003–06) / `564` | Time to L-dopa/DA agonist; no results |
| `NCT00285025` (`EFC5286`) | Mild–mod. AD | Oral `4 mg/d` | Ph2 / COMPLETED (2005-03–09) / `500` | ADAS-cog/CDR; plasma SR57667 sec. obj.; no results |
| `NCT00285077` (`LTS5283`) | Mild–mod. AD | Oral `4 mg/d` | Ph2 ext. / COMPLETED (2004–06) / `390` | Long-term safety ext. of `EFC5286`; no results |
| `NCT07472907` (`RESPLAND`; `CTIS 2025-524383-37-00`) | T2D cochlear synaptopathy (dementia link) | Single transtympanic inj. (ascending vol.) | Ph1b/2a / NOT_YET_RECRUITING (EU CTA Nov 2026) / `135` CT.gov (`108` PR; `18` UK CTIS) | Plasma PK at `0, 0.5, 1, 2, 3, 4, 8, 24, 72, 168, 672 h` |
| `NCT07826507` (`REACT`) | Chronic bilateral tinnitus (18–75 y) | Single transtympanic inj. (`0.4 mL`) | Ph1b/2a / NOT_YET_RECRUITING (est. 2027-01) / `60` | Plasma `AUC, Cmax, Tmax` to D28 |

*Analog context:* Xaliproden (`1–2 mg` QD oral; 5-HT1A `Ki 2.0 nM` ChEMBL/`PMID:19508400`, BSEP `IC50 117.1 µM`) failed Ph3 AD (`NCT00103649`, `NCT00104013`), oxaliplatin neuropathy (`NCT00272051`, `NCT00305188`, terminated `NCT00603577`), and ALS (`PMID:15204012`) before 2007 discontinuation (`PMID:19814656`, `PMID:23186990`). No paliroden longevity or sEH-biomarker trials exist.

## 6. Key Safety Flags & Translational Caveats

- **CYP3A4 DDI & Hepatic:** `EudraCT 2004-001330-16` E.4 excludes strong/moderate CYP3A4 modulators (1 mo prior) and `ALT/AST >2× ULN`, signaling CYP3A4 clearance liability.
- **QTc / hERG:** Strict `QTcB >430 ms` (M) / `>450 ms` (F) exclusion aligns with basic lipophilic amine (`XLogP 6.6`) hERG risk.
- **MPTP-Like Scaffold / MAO-B Alert:** Contains a 4-aryl-1,2,3,6-tetrahydropyridine core; PubChem flags *"SR 57667 may be an irreversible MAOB inhibitor."* Bulky `N`-biphenylethyl likely reduces MPP⁺-like liability (2-y PD PET trials completed without public halt), but chronic bioactivation remains untested at high doses.
- **Discontinuation & Target Gap:** 2007 oral termination mirrored xaliproden Ph3 efficacy failures (`PMID:23186990`); zero published `EPHX2` binding data.

## 7. Verdict & Gate to Revisit

**Verdict: `PK_LOW_EXPOSURE`** — Clinical oral `4 mg/d` yields modeled `Cmax,u` of `0.003–1.4 nM` SD (`~0.42 nM` mid-SS), far below `0.1–10 µM` potency, with unpublished human `%F`/`Cmax`/`fu`/`t1/2` and ongoing development pivoting to local transtympanic delivery. **Do not advance** unless: (1) recombinant `EPHX2` `IC50` is **≤1 nM**; (2) `RESPLAND`/`REACT` release human plasma PK; and (3) hERG, CYP3A4 `fm`, `fu,p`/`fu,brain`, and MAO-B/bioactivation assays clear escalation.

**Sources:** `CHEMBL2107767`, `CHEMBL1512580`, `CHEMBL2409`; PubChem `CID 11567682`, `172866723`, `53422027`, `128919`; `DB05454`; `NCT00220272` (`EudraCT 2004-001330-16`), `NCT00228150`, `NCT00285025`, `NCT00285077`, `NCT07472907` (`CTIS 2025-524383-37-00`), `NCT07826507`; `PMID:16472201`, `PMID:23186990`, `PMID:19814656`, `PMID:15204012`, `PMID:15204011`, `PMID:14584974`, `PMID:19508400`, `PMID:10536012`, `PMID:33459662` (`PMC8150606`), `PMID:24085420`, `PMID:25291315`, `PMID:29735655`, `PMID:32369955`.