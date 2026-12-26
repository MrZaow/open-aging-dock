<!-- task_key=red_team_audit:rock2_BROAD_04703 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 4 Red-Team Audit: Xaliproden (`BROAD_04703`) vs. ROCK2 (`CHEMBL2973`)

**Verdict:** `DOWNGRADE_RISK` | **Prior Verdict:** `UNCERTAIN_NEEDS_DATA` (challenged & downgraded)
**Identity:** Xaliproden (`SR57746`, `Xaprila`; free base `CHEMBL1512580`, CAS `135354-02-8`, PubChem CID `128919`; HCl salt `SR57746A`, `CHEMBL3183486`, CAS `90494-79-4`, CID `128918`)
**SMILES:** `FC(F)(F)c1cccc(C2=CCN(CCc3ccc4ccccc4c3)CC2)c1` (`C24H22F3N`, MW `381.44 Da`; HCl `417.90 Da`)
**Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`, 1,388 aa)

---

## 1. Critique of `prior_verdict` & `prior_reason`

`prior_reason` correctly mapped `CHEMBL1512580` to xaliproden and flagged absent ROCK2 biochemical and human `%F`/`Cmax` data, **but contains two factual errors and misses five decisive disqualifiers**:

1. **MD status mismatch:** `prior_reason` claims MD is lacking, whereas the task JSON reports `STABLE_BINDER` (`RMSD mean = 1.317 Å`, interaction energy `-42.4 kcal/mol`). The issue is the *biophysical validity* of that pose, not missing MD.
2. **Dose under-statement:** `0.25–0.50 mg/day` covers only Phase 3 Alzheimer's trials (`EFC2724`/`NCT00104013`, `EFC2946`/`NCT00103649`). ALS Phase 3 (`PMID:15204012`) dosed **1 and 2 mg/day**; CIPN recovery (`NCT00603577`) dosed **1.0 mg/day**.
3. **Missed disqualifiers:** (a) no kinase hinge pharmacophore (`HBD=0`, `PSA=3.24 Å²`, `ALogP=6.19`, no `MET172` contact); (b) catastrophic `Cmax,u` vs. ATP-shifted ROCK2 `IC50` and `1.0 nM` `h5-HT1A` agonism (`PMID:19508400`); (c) **Tox21 `CYP2D6` (`AC50=0.292 µM`) and `hERG`/`KCNH2` (`AC50=1.72 µM`) hits**; (d) **AD Phase 3 cardiac & psychiatric AE imbalances** (Sanofi CSR synopses); and (e) **+300% plasma TGF-β1 induction worsening rat myocardial/intestinal radiation fibrosis** (`PMID:23936211`).

---

## 2. Novelty, Target Evidence & Pathway Confounding

* **Direct ROCK2 data:** **Zero** ROCK2 (`CHEMBL2973`) or ROCK1 assay rows exist in ChEMBL (`CHEMBL1512580`: 7 rows; `CHEMBL3183486`: 10 rows) or PubMed (`pubmed_novelty=[]`). `max_tanimoto=0.1798` reflects absence of kinase-inhibitor pharmacophores, not productive novelty. Closest ChEMBL analogs are Sanofi's lipophilic Phase 2 tetrahydropyridines `SSR-150106` (`CHEMBL4297498`, Tanimoto `0.786`, `ALogP=5.59`, `HBD=0`) and `paliroden`/`SR57667` (`CHEMBL2107767`, `0.784`, `ALogP=6.70`, `HBD=0`).
* **Overlooked phenotypic clue (`PMID:9473704`):** `SR 57746A` slows LPA-induced neurite retraction, cell rounding, and F-actin redistribution in NG108-15/PC12 cells (RhoA/ROCK-axis phenotype). However, in vitro neuroprotection requires **1–10 µM** (`PMID:10602316`: optimal `1 µM`, bell-shaped; `PMID:8742034`: `10 µM`), and ERK1/2, PKC, Akt, and survival effects are abolished by `5-HT1A` antagonists (pindobind, WAY100635) and pertussis toxin (`PMID:15698508`, `PMID:15888246`, `PMID:19508400`)—indicating **5-HT1A/Gi/o crosstalk**, not proven direct ROCK2 inhibition.
* **Aging/repurposing literature:** Oral xaliproden (`0.5, 3 mg/kg/d` × 4 mo; HED `2.8–17.0 mg/d`) reduced RPE vacuolization/ONL loss in `Sod2`-KO dry AMD mice (`PMID:27110092`, no scotopic ERG benefit). `PMID:34417821` (2022) used **topical** delivery in murine colitis; `PMID:39430310` (2024) required intraocular MOF nanoparticles (`XAL-NPMOF`), citing *"insoluble formulation, low utilization efficiency and side effects caused by systemic administration."* Paradoxically, `PMID:41876014` (2026) showed renal anti-fibrotic protection (↓TGF-β, p-Smad2/3, JNK) in `db/db` mice vs. pro-fibrotic rat radiation injury (`PMID:23936211`). Recent docking claims (`PMID:39936416`, 6.0–7.5 Å HTR1B RMSD; `PMID:42309342`, *"multiple hydrogen bonds"* on RIPK1 despite `HBD=0`) warrant skepticism.

---

## 3. SAR & Structural Audit: Hinge-Binding Failure

Verified human `ROCK2` (`O75116`) contact residues: `I98, R100, G101` (G-loop), `A119, K121` (catalytic Lys), `L123` (β3), `E170` (hinge C=O acceptor), `L221` (β7 floor), `A231, D232` (DFG-1/Asp). **`MET172` (canonical hinge NH donor) is missing.**

| Compound (`ChEMBL`) | Phase | MW | ALogP | PSA (Å²) | HBD/HBA | ROCK2 Potency | LE | LipE |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Xaliproden (`CHEMBL1512580`)** | 3 | 381.4 | **6.19** | **3.24** | **0/1** | *None (`-10.945` kcal)* | *0.391\** | *1.83\** |
| Fasudil (`CHEMBL38380`) | 3 | 291.4 | 1.22 | 62.30 | 1/4 | Ki `50.1`; Kd `78 nM` | 0.498 | 6.08 |
| Ripasudil (`CHEMBL3426621`) | 3 | 323.4 | 1.75 | 62.30 | 1/4 | IC50 `19–20`; Kd `83 nM` | 0.479 | 5.97 |
| Y-27632 (`CHEMBL559147`) | Preclin | 247.3 | 2.17 | 68.01 | 2/3 | Ki `300 nM` | 0.494 | 4.35 |
| Belumosudil (`CHEMBL2005186`) | 4 | 452.5 | 4.82 | 104.82 | 3/6 | Ki `100–105 nM` | 0.281 | 2.18 |
| Netarsudil (`CHEMBL4594250`) | 4 | 453.5 | 4.89 | 94.31 | 2/5 | Ki `1.0–4.2 nM` | 0.349 | 3.81 |

*\*Implied from docking ΔG = −10.945 kcal/mol (`Kd≈9.5 nM`, `pKd=8.02`).* Validated ROCK2 inhibitors all carry a hinge donor/acceptor heterocycle (`PSA 62–105 Å²`, `HBD 1–3`, `LipE 2.2–6.1`). Xaliproden has **zero neutral HBDs**, 1 Ro5 violation (`ALogP 6.19`), and one protonated tertiary amine (`R3NH+`). Its docking score, `1.317 Å` RMSD, and `-42.4 kcal/mol` interaction energy reflect **hydrophobic collapse + charge-assisted trapping** (cationic `R3NH+` near `D232`/`E170` with aryl packing into `I98`/`A119`/`L221`/`A231`), not canonical hinge binding.

---

## 4. Quantitative PK & Free-Concentration Math

Quantitative human `%F`, `Cmax`, `AUC`, `t1/2`, and `fu` are **undisclosed** (all 5 CT.gov studies have `hasResults: false`). Bounding `Cmax,u` from clinical doses (`MW=381.44 Da`) and basic-amine lipophilicity (`ALogP=6.19` → typical `Vd 5–10 L/kg` [`350–700 L`], `fu 0.001–0.01`):

| Oral Dose (mg/d) | `Cmax,tot` (`F=1`, `Vd=70L`) | `Cmax,tot` (`F=0.5`, `Vd=350L`) | `Cmax,u` (`fu=0.01`) | `Cmax,u` (`fu=0.001`, `350L`) | `h5-HT1A` Occup. (`fu=0.01`) | `ROCK2` `Cmax,u/IC50,cell`* |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **0.25** (AD start) | 9.4 nM | 0.94 nM | `0.0094–0.094 nM` | 0.00094 nM | 0.9–8.6% | `0.00001–0.0005×` |
| **0.50** (AD maint.) | 18.7 nM | 1.87 nM | `0.019–0.187 nM` | 0.0019 nM | 1.9–15.8% | `0.00002–0.0009×` |
| **1.00** (ALS/CIPN) | 37.5 nM | 3.75 nM | `0.037–0.375 nM` | 0.0038 nM | 3.6–27.3% | `0.00004–0.0019×` |
| **2.00** (ALS max) | 74.9 nM | 7.49 nM | `0.075–0.749 nM` | 0.0075 nM | 7.0–42.8% | `0.00008–0.0038×` |

*\*Cheng-Prusoff cellular shift on docking-implied `Ki=9.5 nM`: `1 + [ATP]/Km,ATP ≈ 21–101×` (`1 mM` cellular ATP; illustrative AGC kinase `Km,ATP 10–50 µM`) → `IC50,cell ≈ 200–960 nM`. Even the impossible plasma-only ceiling (`F=100%`, `Vd=3 L`, `2 mg`, `fu=0.01`) gives `Cmax,u=17.5 nM` (**8.8%** of `200 nM`).*

**Sanity check:** `0.5–2.0 mg/day` yields **1.9–42.8%** systemic `h5-HT1A` occupancy (`Ki=1.0 nM`; higher in CNS via basic-amine partitioning), matching observed serotonergic AEs. Reaching `50%` cellular ROCK2 inhibition requires **≥250–10,000× higher exposure**—severely saturating `5-HT1A`, `D2`/`5-HT2`/`α1` (`100–1,000 nM`, `PMID:8013540`), `CYP2D6`, and `hERG`. Preclinical efficacy doses far exceed clinical mg/kg: mouse `0.5–3 mg/kg` (HED `2.8–17.0 mg/d`, `PMID:27110092`); rat `10 mg/kg` (HED `113.5 mg/d`, `PMID:23936211`, `PMID:8413926`).

---

## 5. Off-Target, Safety, Clinical & Structural Alerts

* **Primary target:** `h5-HT1A` `pKi=9.00` (`Ki=1.0 nM`), `r5-HT1A` `pKi=8.84` (`Ki=1.45 nM`, `PMID:19508400`; `2.0±0.7 nM`, `PMID:8314196`); `[35S]GTPγS` `pEC50/Emax` `7.24/93%`.
* **ChEMBL & Tox21 off-targets:** Moderate `D2`/`5-HT2`/`α1`/SERT (`100–1,000 nM`, `PMID:8013540`); other 5-HT `IC50>650 nM` (`PMID:8314196`). Weak/artifactual qHTS hits: BSEP `IC50=117.1 µM` (`CHEMBL6020`/`CHEMBL4017441`), USP1 `20.0 µM`, APEX1 `17.8 µM`, HDAC6 `44.19%` vs `-1.32%` (substrate artifact, `CHEMBL4808148`), Ebola entry `AC50=5.62 µM` (`CHEMBL3183486`, CAD/lysosomotropic flag). **EPA Tox21 (`DTXSID5046724`) flags `CYP2D6` antagonism (`AC50=0.292 µM`, `TOX21_p450_CYP2D6_Antagonist`) and `hERG`/`KCNH2` antagonism (`AC50=1.72 µM`, `TOX21_hERG_U2OS_Antagonist`)**—HTS flags needing orthogonal confirmation, but consistent with `ALogP=6.19` basic-amine liability.
* **Phase 3 outcomes & safety (all negative/terminated):**
  * **AD (`NCT00103649`/`EFC2946`, `n=1,306`; `NCT00104013`/`EFC2724`, `n=1,455`):** Failed ADAS-cog/CDR-SB. Sanofi CSR synopses (`0.25→0.50 mg/d`, ~80% escalated): TEAEs **84.6% vs 80.9%** placebo; **serious cardiac TEAEs 3.6% vs 2.8%**; **fatal cardiac/MI 0.6% vs 0.3%**; **CV withdrawals 2.2% vs 1.0%**; **serious psychiatric TEAEs 2.8% vs 1.1%**; >5% AEs: diarrhea, agitation, insomnia, UTI, depression; echocardiography substudies conducted (serotonergic/valvular vigilance).
  * **ALS (`PMID:15204012`, `n=867` + `n=1,210`, `1–2 mg/d`):** Missed primary endpoints (DTP, VC<50%/DTP).
  * **CIPN (`NCT00272051` XENOX `n=620`; `NCT00305188` `n=879`; `NCT00603577` `n=102`, `1.0 mg/d`):** `NCT00603577` **TERMINATED** (*"development of product discontinued"*; `PMID:19814656`).
* **Fibrosis & structural alerts:** Oral `10 mg/kg/d` in rats raised circulating **TGF-β1 +300%** and worsened intestinal injury and **myocardial fibrosis** after irradiation (`PMID:23936211`). Its **4-aryl-1,2,3,6-tetrahydropyridine** core warrants screening for MAO/CYP pyridinium bioactivation (`MPP+`-like), though bulky `N-(2-naphthylethyl)`/`m-CF3` substituents deviate from MPTP toxicity (`PMID:8314196`: unchanged SN/VTA DA firing). No notable clinical DILI signal; BSEP `IC50=117.1 µM`.

---

## 6. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Validation** | Zero ROCK2 assays; `MET172` missing; `HBD=0`, `PSA=3.24 Å²` (`ALogP=6.19`) | **HIGH** | `CHEMBL1512580`/`CHEMBL2973`; `O75116` |
| **Exposure / `Cmax,u`** | Human PK undisclosed; `Cmax,u` `0.008–0.75 nM` (`2 mg/d`) vs `IC50,cell` `200–960 nM` | **CRITICAL** | PK math + `PMID:15204012` |
| **Primary Target** | `h5-HT1A` agonist (`Ki=1.0 nM`); ≥250× selectivity inversion | **CRITICAL** | `PMID:19508400`, `PMID:8314196` |
| **Cardiac / `hERG`** | Tox21 `hERG` `1.72 µM`; AD serious cardiac `3.6% vs 2.8%`, fatal MI `0.6% vs 0.3%` | **HIGH** | `DTXSID5046724`; `EFC2724`/`EFC2946` |
| **CYP / DDI / CAD** | Tox21 `CYP2D6` `0.292 µM`; CAD (`ALogP=6.19`, Ebola `5.62 µM`) | **HIGH** | Tox21; `CHEMBL3183486` |
| **Fibrosis / Aging** | +300% TGF-β1 & worsened rat cardiac/gut fibrosis (context-divergent vs DKD) | **HIGH** | `PMID:23936211` vs `PMID:41876014` |
| **CNS / Psychiatric** | Serious psychiatric TEAEs `2.8% vs 1.1%`; agitation, insomnia, diarrhea >5% | **MEDIUM** | Sanofi `EFC2724`/`EFC2946` |
| **DILI / BSEP** | No notable clinical ALT/AST signal; weak BSEP `IC50=117.1 µM` | **LOW** | `CHEMBL4017441`; clinical summaries |
| **IP / Translation** | `US5266573` expired (clear FTO); all Phase 3 failed/terminated | **LOW (FTO) / HIGH (Clin.)** | `US5266573`; `NCT00603577` |

---

## 7. Formulation Workarounds & Decision Gate

Expired Sanofi IP (`US5266573`) gives clear FTO, and `ALogP=6.19` insolubility (`PMID:39430310`) restricts viable repurposing to **localized non-systemic delivery** (intraocular depot/MOF for dry AMD/GA; topical colonic for IBD) to avoid systemic `5-HT1A`/cardiac toxicity. **Verdict: `DOWNGRADE_RISK`** for oral systemic ROCK2 aging repurposing. To definitively close the `PMID:9473704` LPA-retraction clue, a single low-cost **detergent-supplemented (`0.01%` Triton X-100) biochemical ROCK2/ROCK1 IC50 assay** (plus manual hERG patch-clamp only if `IC50<1 µM`) suffices before shelving.