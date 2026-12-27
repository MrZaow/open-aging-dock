<!-- task_key=pk_cmax_audit:ephx2_CHEMBL485629 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 `pk_cmax_audit`: MK-0873 (`CHEMBL485629`) — `EPHX2` (sEH)

**Candidate:** `ephx2_CHEMBL485629` | **Target:** Soluble epoxide hydrolase (`EPHX2`/`sEH`; `UniProt:P34913`, `CHEMBL2409`) | **Prior:** `-11.101 kcal/mol`, `STABLE_BINDER` | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Executive Summary
MK-0873 (`CAS:500355-52-2`; `CID:9919680`; `DB13029`; `UNII:K4KAC9XCCO`) is a discontinued Merck Phase 2 **PDE4 inhibitor** (`hPDE4A/B/D IC50 = 5.1–6.7 nM`; human whole-blood LPS-TNFα `IC50 = 180–190 nM`). **No FDA/EMA label exists** (OpenFDA HTTP `404` for `"MK-0873"`, `"MK0873"`, `"500355-52-2"`), **oral human PK (`Cmax`, `AUC`, `t1/2`, `%F`, food effect) is undisclosed**, and **zero experimental EPHX2/sEH activity** exists in ChEMBL (0/32), PubChem (0/39), or PubMed/EuropePMC.

From **observed topical human PK** (`NCT01140061`: peak `12.0 ± 3.41 nM`; `NCT01235728`: trough `3.6 ± 3.1 nM`) and a **mass-balance model** at the max oral dose (`2.5 mg` PO = `5,918 nmol`), systemic unbound `Cmax,u` is **`0.09–0.45 nM` (topical)** and **`0.19–2.52 nM` (oral, modeled)**, with an extreme ceiling **`≤6.29 nM`** (`F=100%`, `Vd=0.5 L/kg`). Even that ceiling sits **`16×–3,541×` below `100 nM–10 µM`**, and **on-target PDE4 GI/emetic toxicity** (13.1% diarrhoea at `2.5 mg` QD) blocks upward titration.

## 2. Compound & Target Identity
| Property | Verified Value | Source |
| :--- | :--- | :--- |
| Codes / Registry | `MK-0873`, `MK0873`; `CHEMBL485629`; `CID:9919680`; `CAS:500355-52-2`; `UNII:K4KAC9XCCO`; `DB13029`; `HMDB0254781`; `MeSH:C532496` | ChEMBL/PubChem/FDA SRS/OLS |
| Formula / MW | `C25H18N4O3`; `422.44 Da` (exact `422.1379`); `1 nM = 0.4224 ng/mL` | ChEMBL / PubChem |
| SMILES | `O=C(NC1CC1)c1cn(-c2cccc(C#Cc3ccc[n+]([O-])c3)c2)c2ncccc2c1=O` | Pyridine *N*-oxide |
| Physicochem | `XLogP=2.5`; `ALogP=2.31`; `TPSA=87.8` (PubChem)/`90.93 Å²` (ChEMBL); `HBD=1`, `HBA=5`, `RB=5`/`3`; Ro5 `0`; `QED=0.31`; `320` patent IDs | PubChem / ChEMBL |
| Primary MoA | PDE4 inhibitor (`hPDE4A 6.7 nM`, `4A/B/D 5.1 nM`); `hERG 65.7 µM`; `CYP2C9 40–41 µM` | `PMID:18835163`, `PMID:20933411` |
| Audited Target | `EPHX2` (`HGNC:3402`; `EC 3.3.2.10`/`3.1.3.76`; cytosolic/peroxisomal); **0 wet hits** | `UniProt:P34913`, `CHEMBL2409` |

## 3. Master PK & ADME Parameter Table
*Oral human MK-0873 PK is absent from FDA/EMA labels and literature; `Boot 2008` (`PMID:18321743`) reports only **theophylline** PK.*

| Parameter | Human Oral (Clinical) | Human Topical (Observed) | Preclinical (`CHEMBL1142499`/`1799977`) | Analog / Class Benchmark |
| :--- | :--- | :--- | :--- | :--- |
| **Dose / Regimen** | `0.75, 1.25, 2.5 mg` PO QD (`NCT00132730`, `PMID:18321743`); `1.25 mg` BID (`NCT00132769`) | `5.1 mg` patch; `0.5%` (`25 mg` BID) / `2%` cream (`100 mg` QD/BID) ×10–28 d | Rat `0.3–1.0 mg/kg`; monkey `2 mg/kg` PO (emesis) | Roflumilast `500 µg` PO QD (FDA label) |
| **`%F` (Oral)** | **Not disclosed** | N/A | **Rat `98%`, Dog `100%`, Monkey `38%`** | Roflumilast **`80%`** |
| **Food Effect** | **Not disclosed** | N/A | Not reported | Roflumilast: AUC flat; `Cmax -40%`, `Tmax +1 h` |
| **Metabolism / CYP** | Human CYP/UGT **undisclosed**; `CYP2C9 IC50=40–41 µM` | Not reported | Des-oxy `CHEMBL521509` (`CHEMBL3301361`): HLM `CLint 7.0 mL·min⁻¹·g⁻¹`, rat hep `29 µL·min⁻¹·(10⁶)⁻¹` | Roflumilast: `CYP1A2/3A4` → *N*-oxide → UGT; `70%` urine |
| **DDI** | **No theophylline DDI** at `2.5 mg` QD ×6 d (AUC GMR `0.930`, 90% CI `0.826–1.047`; *p*=0.280)* | None | — | Negligible CYP1A2 effect at `2.5 mg/d` |
| **PPB / `fu`** | **Direct PPB undisclosed**; HWB shift `26.9×–37×` → proxy **`fu ≈ 0.027–0.037`**† | Same systemic binding | Rat WB `64 nM` (`12.5×`); monkey WB `23 nM` | `CHEMBL521509`: **hPPB `98.33%` (`fu=0.0167`)**, rPPB `99.18%`; roflumilast `99%` |
| **`Cmax,total`** | **Undisclosed** (modeled `2.5 mg`: `11.1–67.6 nM`; ceiling `≤169.1 nM`) | **`5.22±2.97 nM`** (2% QD); **`9.10±1.52`** (0.5% BID); **`12.0±3.41`** (2% BID healthy); **`9.76±6.42`** (psoriasis); trough **`3.6±3.1 nM`** | Rat NOR `258 nM` (`109 ng/mL`); CTA `828 nM` (`350 ng/mL`); monkey emesis `5,100 nM` (`2.15 µg/mL`) | — |
| **`Cmax,u`** | Modeled **`0.19–2.52 nM`** (ceiling `2.82–6.29 nM`) | **`0.087–0.447 nM`** (peak); **`0.060–0.134 nM`** (trough) | Not reported as free | — |
| **`AUC` / `t1/2`** | **Undisclosed** | **Undisclosed** | `t1/2`: **Rat `2.0 h`, Dog `2.0 h`, Monkey `5.0 h`** | Roflumilast: `CL 9.6 L/h`, `t1/2 17 h` (*N*-oxide `30 h`) |
| **`Vd` / Tissue** | **Undisclosed** (modeled `1.0–2.9 L/kg`) | **Human skin biopsy: `6.5–25.1 µM`** total (`PMID:25691117`) | Rat brain: `15/258 nM` (NOR), `48/828 nM` (CTA) | Roflumilast **`Vd=2.9 L/kg`** (`203 L`/70 kg) |
| **BBB / CNS** | **No human CSF/brain data** | Negligible systemic | **Low: `Kp = 0.058` (`5.8%`, total)**; `Kp,uu` unknown | Polar *N*-oxide (`TPSA 88–91 Å²`) |

*\*`PMID:18321743` prints theophylline `AUC0–∞ = 77.7 vs 83.8 h·ng/mL` and `Cmax = 6.70 vs 7.77 ng/mL` (likely a typo for `µg/mL` at 250 mg PO); unit-invariant GMR `0.930` confirms no DDI. These are **theophylline**, not MK-0873, values.*  
*†HWB shifts reflect PPB + cellular partitioning + assay kinetics. Exact des-oxy pyridine analog `CHEMBL521509` anchors equilibrium-dialysis `fu=0.0167` (`hPPB 98.33%`), so `fu = 0.0167–0.0372` (`26.9×–37×` HWB inverse) spans a rigorous sensitivity range.*

## 4. Unbound Concentration Math & `EPHX2` Target-Engagement Ratios
Using `Cmax,u = Cmax,total × fu` across `fu = [0.0167, 0.0270, 0.0372]` and mass-balance `Cmax,total ≈ Dose × F / Vd` for `2.5 mg` PO (`5,918 nmol`, 70 kg adult, ignoring absorption-phase loss):

- **Topical peak (`NCT01140061` D, `12.0 nM` / `5.07 ng/mL`):** `12.0 × [0.0167, 0.0270, 0.0372] =` **`0.200, 0.324, 0.447 nM`**.
- **Topical trough (`NCT01235728`, `3.6 nM` / `1.52 ng/mL`):** `3.6 × [0.0167, 0.0270, 0.0372] =` **`0.060, 0.097, 0.134 nM`**.
- **Oral `2.5 mg` lower-mid** (`F=0.38` monkey, `Vd=203 L` roflumilast-like): `5,918×0.38/203 = 11.1 nM` (`4.7 ng/mL`) → **`0.185–0.412 nM`**.
- **Oral `2.5 mg` central-high** (`F=0.80`, `Vd=70 L`): `67.6 nM` (`28.6 ng/mL`) → **`1.13–2.52 nM`** *(gives `18–33%` peak hPDE4 occupancy at `IC50=5.1 nM`, matching observed GI signal)*.
- **Extreme ceiling** (`F=1.00`, `Vd=35 L`): `169.1 nM` (`71.4 ng/mL`) → **`2.82–6.29 nM`**.

| Scenario | `Cmax,total` (nM) | `Cmax,u` (nM) | `Cmax,u / 100 nM` | `Cmax,u / 1 µM` | `Cmax,u / 10 µM` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Topical trough (`NCT01235728`, obs.) | `3.6` | `0.060–0.134` | `0.0006–0.0013` | `0.00006–0.00013` | `6×10⁻⁶–1.3×10⁻⁵` |
| Topical peak (`NCT01140061` D, obs.) | `12.0` | `0.200–0.447` | `0.0020–0.0045` | `0.00020–0.00045` | `2.0×10⁻⁵–4.5×10⁻⁵` |
| Oral `2.5 mg` lower-mid (mod.) | `11.1` | `0.185–0.412` | `0.0019–0.0041` | `0.00019–0.00041` | `1.9×10⁻⁵–4.1×10⁻⁵` |
| Oral `2.5 mg` central-high (mod.) | `67.6` | `1.13–2.52` | `0.0113–0.0252` | `0.00113–0.00252` | `1.1×10⁻⁴–2.5×10⁻⁴` |
| Oral `2.5 mg` ceiling (mod.) | `169.1` | `2.82–6.29` | `0.0282–0.0629` | `0.00282–0.00629` | `2.8×10⁻⁴–6.3×10⁻⁴` |
| *Unrealistic `fu=1.0` check (mod.)* | `11.1–67.6` | *(total)* | `0.111–0.676` | `0.011–0.068` | `0.0011–0.0068` |

Even at the extreme oral ceiling, `Cmax,u` falls **`16×–35×` below `100 nM`**, **`159×–354×` below `1 µM`**, and **`1,589×–3,541×` below `10 µM`**. Likewise, recent anti-aging hTERT repurposing (`PMID:42719222`, `PMC13553947`) required **`5–10 µM`** cellular and **`20–60 µM`** biochemical levels — **`>1,000×–10,000×` above** systemic `Cmax,u`. Local skin biopsies (`6.5–25.1 µM` total, `PMID:25691117`) are irrelevant to systemic/CNS `EPHX2`.

## 5. Clinical Trials, Safety & Aging Relevance
| NCT ID | Phase / Status | Indication (`Age`, `N`) | Regimen | Efficacy & Safety Highlights |
| :--- | :--- | :--- | :--- | :--- |
| `NCT00132730` | Ph 2 / **TERMINATED** | COPD (`42–77 yr`, `N=604`) | `0.75/1.25/2.5 mg` PO QD ×12 wk + EXT1/2 | **FEV1 null:** `-0.005/-0.037/-0.015 L` vs `-0.010 L` PBO. **Diarrhoea:** `8.0/4.7/13.1%` vs `2.0%` PBO; **nausea:** `2.0/0.7/5.9%` vs `2.0%`. SAEs `6.5–7.4%` vs `3.9%`. Site terminated: `77` (EXT1), `246` (EXT2). |
| `NCT00132769` | Ph 2 / Completed | RA (`52.3±9.2 yr`, `N=106`) | `1.25 mg` PO BID ×12 wk | **Failed:** SJC `-7.20` vs `-8.68` PBO (*p*=0.278); ACR20 `39.6%` vs `45.3%` (*p*=0.543); CRP ratio `0.84` (*p*=0.225). Diarrhoea `11.3%` vs `7.5%`; SAEs `1.9%` vs `3.8%`. |
| `NCT01140061` | Ph 1 / Completed | Healthy/psoriasis (`N=42`) | Patch `5.1 mg`; cream `0.5–2%` | Met `Cmax <20 nM` (max `12.0±3.41 nM`). No SAEs. Panel E (`200 mg/d`, `n=7`): `1` vomiting, `1` diarrhoea, `1` epigastric discomfort. |
| `NCT01235728` | Ph 1 / Completed | Psoriasis (`30–59 yr`, `N=24`) | `2%` cream BID ×28 d | TLS `%` change: `-47.4%` vs `-42.7%` vehicle; calcitriol `-57.2%` vs `-47.9%`. Trough `3.6±3.1 nM`. No SAEs. |

* **Aging & sEH Context:** No MK-0873 longevity/CNS trials exist (sibling Merck CNS PDE4i **MK-0952** terminated Ph 2 AD, `NCT00362024`; **MK-0359** ran Ph 2 COPD/RA/asthma `NCT00482235`/`00482417`/`00482898`). Dedicated clinical sEH/EPHX2 inhibitors already lead the field: `GSK2256294` (`NCT01762774`, `NCT02262689`, `NCT03318783`), `AR9281` (`NCT00847899`), and `EC5026` (`NCT04228302`, `NCT04908995`, `NCT06089837`, recruiting **Parkinson's Ph 1/2 `NCT07142044`**).
* **Safety Ceiling:** At `2.5 mg/d`, hERG (`65.7 µM`) and `CYP2C9` (`40–41 µM`) margins are wide and severe organ toxicity was absent; however, **PDE4 GI/emetic toxicity** (13.1% diarrhoea at `2.5 mg` QD; rat CTA malaise `Cp=828 nM`; monkey emesis `5,100 nM`) **blocks the `16×–3,500×` dose hike** required to reach `100 nM–10 µM` free exposure.

## 6. Verdict & Next Steps
**Verdict: `PK_LOW_EXPOSURE`.** Clinical systemic `Cmax,u` (`0.09–0.45 nM` topical; `0.19–2.52 nM` modeled oral `2.5 mg`; ceiling `≤6.29 nM`) plus low rat BBB (`Kp=0.058`) miss `100 nM–10 µM` EPHX2 benchmarks by 1–4+ orders of magnitude. Upward titration is independently blocked by PDE4 GI intolerance, with zero wet EPHX2 evidence and failed Phase 2 efficacy. **Recommendation:** Deprioritize unless recombinant `EPHX2` (`P34913`) shows **`IC50 ≤ 1 nM`** with `>100×` PDE4 selectivity; verify equilibrium-dialysis `fu,p` before any med-chem, or pivot to `EC5026`/`GSK2256294`.

## 7. Verified Citations
1. Guay D *et al.* *Bioorg. Med. Chem. Lett.* **2008**, 18(20):5554–5558 (`PMID:18835163`, `DOI:10.1016/j.bmcl.2008.09.009`, `CHEMBL1142499`).
2. Boot JD *et al.* *Pulm. Pharmacol. Ther.* **2008**, 21(3):573–577 (`PMID:18321743`, `DOI:10.1016/j.pupt.2008.01.009`).
3. Gallant M *et al.* *Bioorg. Med. Chem. Lett.* **2010**, 20(22):6387–6393 (`PMID:20933411`, `DOI:10.1016/j.bmcl.2010.09.087`, `CHEMBL1799977`).
4. Mitra A *et al.* *J. Pharm. Sci.* **2015**, 104(5):1701–1708 (`PMID:25691117`, `DOI:10.1002/jps.24383`).
5. Ansari M *et al.* *Front. Aging* **2026**, 7:1783019 (`PMID:42719222`, `PMC13553947`, `DOI:10.3389/fragi.2026.1783019`).
6. Crocetti L *et al.* *Molecules* **2022**, 27(15):4964 (`PMID:35956914`, `PMC9370432`, `DOI:10.3390/molecules27154964`).
7. Lusardi M *et al.* *Int. J. Mol. Sci.* **2024**, 25(15):8052 (`PMID:39125619`, `PMC11311937`, `DOI:10.3390/ijms25158052`).
8. Databases: ChEMBL (`CHEMBL485629`, `CHEMBL521509`, `CHEMBL3301361`, `CHEMBL2409`); PubChem (`CID:9919680`); `UniProt:P34913`; FDA SRS (`K4KAC9XCCO`); OpenFDA roflumilast label; ClinicalTrials.gov (`NCT00132730`, `NCT00132769`, `NCT01140061`, `NCT01235728`, `NCT00362024`, `NCT00482235`, `NCT00482417`, `NCT00482898`, `NCT01762774`, `NCT02262689`, `NCT03318783`, `NCT00847899`, `NCT04228302`, `NCT04908995`, `NCT06089837`, `NCT07142044`).