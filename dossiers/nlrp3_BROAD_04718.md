# Tier 1 Primary Audit: XL647 (Tesevatinib / KD019) vs. Human NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` longevity repurposing)*  
**Bottom Line:** XL647 (tesevatinib) is an unapproved, Phase 3 lipophilic 4-anilinoquinazoline multi-kinase inhibitor (`EGFR IC50 = 0.3 nM`; `ALogP = 5.79`; `QED = 0.44`) exhibiting **zero validated NLRP3 activity**, **unstable MD binding** (`RMSD = 3.541 Å`), **11.5–108× sub-therapeutic unbound plasma exposure** (`Cmax,u = 2.09–19.5 nM` vs. docking-predicted `Kd = 225 nM` at 310 K; `89–3,587×` shortfall in brain), **dose-dependent human QTc prolongation** (`7.9%` at `50 mg QD` up to `41.7%` at `300 mg QD`), **DILI/transaminitis**, **Grade 3 pneumonitis**, and **chronic EGFR-driven epithelial/ocular toxicity**.

---

## 1. Compound Identity, Stereochemistry & Regulatory/Access Status

| Field | Verified Value |
| :--- | :--- |
| **INN / Research Codes** | Tesevatinib (`USAN:INN`, 2014); `XL647`, `XL-647`, `EXEL-7647`, `KD019`, `KD-019`, `KD-020`, `PRIM-001`, `XL7647` |
| **Freebase IDs** | `CHEMBL3544983` · PubChem `CID 10458325` · `UNII F6XM2TN5A1` · DrugBank `DB11973` |
| **Freebase CAS** | **`781613-23-8`** *(primary PubChem PUG View; alternate synonym `651031-01-5` also maps to `CID 10458325`)* |
| **Clinical Tosylate Salt** | `CHEMBL3544982` · PubChem `CID 71301378` · `UNII GKB6T21I50` · **CAS `1000599-06-3`** · MW `663.60 g/mol` (`C31H33Cl2FN4O5S`) |
| **Formula / MW (freebase)** | `C24H25Cl2FN4O2` · `491.39 g/mol` (PubChem `491.4`) |
| **InChIKey** | `HVXKQKFEHMGHSL-GOOCMWNKSA-N` (PubChem) / `HVXKQKFEHMGHSL-QKDCVEJESA-N` (ChEMBL; pseudoasymmetric C5 descriptor variance) |
| **Physicochemical Profile** | `ALogP = 5.79` (`XLogP = 5.8`), `TPSA = 59.51 Å²`, `HBD = 1`, `HBA = 6` (`7` w/ F), `RTB = 6`, `3` aromatic rings, `33` heavy atoms, `QED = 0.44`, **1 Ro5 violation (`LogP > 5`)**, `NP-likeness = -0.72` |
| **Regulatory / OTC / Vendor** | **Not FDA/EMA approved** (Max Phase 3, terminated); **not OTC, not a cheap generic**. Research-only reagent via specialty vendors (`CID 10458325`, e.g., `HY-13314`; tosylate `CID 71301378`). |

*Note on Class Analogy:* XL647 shares the 4-anilino-6-methoxy-7-alkoxyquinazoline pharmacophore of **vandetanib** (`CHEMBL24828`), which carries a **U.S. FDA Black Box Warning** (`warning_id = 1966`, `EFO:1001482` cardiotoxicity; DailyMed `e5721cb8-4185-47b9-bbb3-1c587e558a03`) for QT prolongation/Torsades de Pointes.

---

## 2. Novelty Audit & Pathway Confounders (`NLRP3`, `CHEMBL1741208`)

- **Direct target novelty:** **Unpublished / untested.** EuropePMC abstract search `ABSTRACT:("XL647" OR "tesevatinib" OR "KD019" OR "EXEL-7647") AND ABSTRACT:("NLRP3" OR "inflammasome" OR "IL-1beta" OR "caspase-1" OR "pyroptosis")` returned **0 hits**. Broader full-text co-occurrence (`"XL647" OR "tesevatinib" OR "KD019" AND "NLRP3"`) returned **8 hits**, all broad reviews/guides/omics indices (e.g., `PMID:41461584`, `PMID:37996538`, `PMID:36531955`, `PMID:29055036`) without direct XL647–NLRP3 data. ChEMBL records for `CHEMBL3544983` × `CHEMBL1741208`: **0**.
- **Innate-immune kinase confounder warning:** Any phenotypic cellular NLRP3/IL-1β assay on XL647 would be severely confounded by potent inhibition of **`RIPK2` (`Kd = 33 nM`)**, **`RIPK3` (`366 nM`)**, **`IRAK4` (`1,174 nM`)**, **`BTK` (`1,623 nM`)**, and **Src-family kinases (`1.13–1.16 μM`)** — canonical NF-κB/inflammasome-priming regulators (`PMID:29191878`, `CHEMBL3991601`).
- **Close-analog counter-signal:** In mice, the structural analog **vandetanib** *triggers* NLRP3 inflammasome-mediated myocardial injury via redox stress (`PMID:39987774`, DOI `10.1016/j.tice.2025.102795`). Gefitinib–NLRP3 reports (`PMID:37156816`, `PMID:36467503`) involve indirect transcriptional/resistance pathways, not direct NACHT binding.

---

## 3. ChEMBL Polypharmacology & Off-Target Profile

Across **314 ChEMBL bioactivities** (`44` active `≤10 μM`), XL647 is a promiscuous ATP-competitive pan-RTK/non-RTK inhibitor. ChEMBL-curated primary mechanisms: **EGFR (`CHEMBL203`)**, **ErbB2/HER2 (`CHEMBL1824`)**, and **EphB4 (`CHEMBL5147`)** (`PMID:17575237`, `PMID:22173702`, `PMID:18413839`).

| Target (ChEMBL ID) | Assay / Metric | Potency (`nM`) | Source | Relevance |
| :--- | :--- | :--- | :--- | :--- |
| **EGFR** (`CHEMBL203`) | A431 cellular pEGFR `IC50` / Kinobeads `Kd` | **`0.3`** (`pChEMBL 9.52`) / `38` | `PMID:30973735` / `PMID:29191878` | Primary target; GI/skin/ocular tox |
| **MAPKAPK3 / MK3** (`CHEMBL4670`) | Kinobeads `Kd` | **`2.0`** | `PMID:29191878` | Potent stress-kinase off-target |
| **EphA1 / EphA7** (`CHEMBL5810`/`4602`) | Kinobeads `Kd` | `8.0` / `22` | `PMID:29191878` | Vascular/epithelial signaling |
| **RIPK2** (`CHEMBL5014`) | Kinobeads `Kd` | **`33`** | `PMID:29191878` | NOD1/2 innate immune confounder |
| **EphB4** (`CHEMBL5147`) | Kinobeads `Kd` / recombinant `IC50` | `37` / `<50` | `PMID:29191878` / `CHEMBL3882729` | Primary target |
| **ErbB2 / EphA2 / VEGFR2** (`1824`/`2068`/`279`) | Recombinant `IC50` | `<50` (VEGFR1: `50`) | `CHEMBL3882729` | HTN, proteinuria, GI/cardiac risk |
| **RET / DDR1 / BCR** (`2041`/`5319`/`5146`) | Kinobeads `Kd` | `64` / `73` / `113` | `PMID:29191878` | Broad polypharmacology |
| **RIPK3 / GAK / ABL2 / ABL1** | Kinobeads `Kd` | `366` / `615` / `628` / `921` | `PMID:29191878` | Necroptosis/trafficking off-targets |
| **Src / Lyn / HCK / IRAK4 / BTK** | Kinobeads `Kd` | `1,127` / `1,130` / `1,161` / `1,174` / `1,623` | `PMID:29191878` | Myeloid/priming confounders |
| **NEK7** (`CHEMBL4849`) | Kinobeads `Kd` | **`>30,000`** | `PMID:29191878` | No NLRP3-licensing NEK7 hit |
| **NLRP3** (`CHEMBL1741208`) | ChEMBL experimental | **None (`0` assays)** | ChEMBL | Unvalidated computational hit |

**PubChem NCATS/Tox21 CYP Panel (`CID 10458325`, 858 bioassay rows):** `CYP2D6` (`AID 1645840`) **Active** antagonist (`16.93 μM`); `CYP3A4` (`AID 1645841`) Inactive (`3.79 μM` fit); `CYP2C9` (`AID 1645842`) Inconclusive (`5.35 μM`); `CYP3A7` (`AID 1963596`, `AID 2282659`) Inactive; `CAR` agonist (`AID 2202728`, HepG2) Inactive (`20.59 μM`). **No hERG (`KCNH2`) IC50 is deposited in PubChem or ChEMBL** — a critical gap given strong clinical QTc prolongation.

---

## 4. Structural Docking, MD Stability & Ligand Efficiency Critique

UniProt `Q96P20` (`NLRP3_HUMAN`, `1,036 aa`) verifies all 10 docking contacts: `ALA227`/`ALA228` sit inside the **Walker A nucleotide-binding motif (`226–234`)** of the **NACHT domain (`220–536`)**; `PRO352`, `MET408`, `ILE411`, and `THR439` lie within NACHT; `ARG578`, `TYR632`, `MET661`, and `ASP662` occupy the **C-terminal NACHT/HD2 region** adjacent to LRR1 (`742–762`) — the canonical **MCC950 (`CHEMBL4288808`)** allosteric pocket (`PMID:36669831`, `PMC10121800`; `1,334` ChEMBL `IC50` entries).

- **Quantitative docking-to-affinity conversion:** Consensus score **`-9.434 kcal/mol`** (`conf1 = -9.222`, `conf2 = -9.647`) translates via $\Delta G = RT \ln K_d$ to optimistic predicted $K_d$ = **`121.6 nM` (298.15 K)** or **`225.1 nM` (310.15 K)** (`pKd,310K = 6.65`).
- **Severe ligand efficiency & MD red flags:** `LE = 9.434 / 33 = 0.286 kcal/mol/HA` (borderline) and **`LLE = pKd(310K) − ALogP = 6.65 − 5.79 = 0.86`** (`1.13` at 298 K; medicinal-chemistry target ≥5!). With only **2 polar contacts** vs. 8 apolar contacts and `max_tanimoto = 0.1942`, the score is **grease-driven hydrophobic enrichment**, not the directional sulfonylurea H-bond anchor required for selective NLRP3 locking.
- **MD confirmation failed stability threshold:** `MD_verdict = MARGINAL_BINDER`, **`RMSD_mean = 3.541 Å`**, `E_int = -31.3 kcal/mol` — indicating substantial conformational drift inside the flexible cleft and poor enthalpy per heavy atom. Real experimental `IC50` for comparable `MARGINAL_BINDER` hits typically falls in the `1–50 μM` range.

---

## 5. Quantitative Human Oral PK, Free-Concentration Math & Delivery Assessment

Because XL647 is unapproved, **human absolute oral bioavailability (`%F`), full mass-balance CYP/UGT/SULT clearance fractions, and human plasma protein binding (`fu,p`) are not publicly disclosed**. However, **direct human clinical PK** is available from `NCT01559363` (ADPKD) and `NCT02154529` (HER2+ MBC + trastuzumab), and **rapid equilibrium dialysis (RED)** unbound fractions are published in WT/TKO mice (`PMID:33785646`, `PMC8172524`):
- **Murine RED surrogate:** `fu,plasma = 0.0156` (**98.44% bound**); **`fu,brain = 0.0011` (99.89% bound)**.
- **Active BBB efflux:** Oral `Kp,brain` = `0.53` (WT) vs. `5.73` (`Mdr1a/b-/- Bcrp-/-` TKO); IP infusion `Kp,brain` = `1.16` (WT) vs. `25.10` (TKO). Resulting **`Kp,uu,brain` = `0.03–0.08` (2 h/infusion) and `0.13` (AUC)**; WT mouse `Cbrain,u = 0.78–1.59 ng/g` (`1.59–3.24 nM`).
- **Implied human elimination `t1/2`:** From daily accumulation ratios ($R_{acc} = 1 / [1 - e^{-0.693 \cdot 24 / t_{1/2}}]$), effective human $t_{1/2}$ is **`73–80 h`** (`~3.0–3.3 d`) in ADPKD (`AR_AUC = 4.92–5.33`) and **`38–62 h`** in oncology (`AR_AUC = 2.80–4.23`), aligning with `PMC5500456` reporting that long adult half-life motivated intermittent dosing.

| Regimen / Trial (Timepoint) | Mean `Cmax` (`ng/mL`) | Total `Cmax` (`nM`) | `AUC0-24` (`h·ng/mL`) | `AR_AUC` (Implied `t1/2`) | Est. `Cmax,u` (`nM`, `fu=0.0156`) | `Cmax,u / EGFR IC50` (`0.3 nM`) | `Cmax,u / Pred Kd,310K` (`225 nM`) | Est. `Cbrain,u` (`nM`, `Kp,uu 0.03–0.13`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `50 mg QD` ADPKD (`NCT01559363` D14)* | `65.9` | `134.1` | `1,430` | `5.26` (`78.9 h`) | **`2.09`** (`Ctrough,u 1.73`) | **`7.0×`** | `0.009×` (**108× below**) | `0.06–0.27` (**828–3,587× below**) |
| `100 mg QD` ADPKD (`NCT01559363` D14) | `116.0` | `236.1` | `2,700` | `5.33` (`80.1 h`) | **`3.68`** (`Ctrough,u 2.87`) | **`12.3×`** | `0.016×` (**61× below**) | `0.11–0.48` (**470–2,038× below**) |
| `150 mg QD` ADPKD (`NCT01559363` D14) | `205.0` | `417.2` | `4,200` | `4.92` (`73.2 h`) | **`6.51`** (`Ctrough,u 5.21`) | **`21.7×`** | `0.029×` (**35× below**) | `0.20–0.85` (**266–1,153× below**) |
| `150 mg M/Th` ADPKD (`NCT01559363` D25) | `84.0` | `170.9` | `1,740` | n/a | **`2.67`** (`Ctrough,u 1.07`) | **`8.9×`** | `0.012×` (**84× below**) | `0.08–0.35` (**649–2,814× below**) |
| `150 mg MWF` ADPKD (`NCT01559363` D12) | `102.0` | `207.6` | `2,280` | n/a | **`3.24`** (`Ctrough,u 1.70`) | **`10.8×`** | `0.014×` (**70× below**) | `0.10–0.42` (**535–2,317× below**) |
| `150 mg QD + trast.` (`NCT02154529` C2D1) | `276.0` | `561.7` | `5,120` | `4.04` (`58.5 h`) | **`8.76`** | **`29.2×`** | `0.039×` (**26× below**) | `0.26–1.14` (**198–856× below**) |
| `250 mg QD + trast.` (`NCT02154529` C2D1) | `614.0` | `1,249.5` | `13,000` | `4.23` (`61.7 h`) | **`19.49`** | **`65.0×`** | `0.087×` (**11.5× below**) | `0.58–2.53` (**89–385× below**) |
| `300 mg QD + trast.` (`NCT02154529` C2D1) | `394.0` | `801.8` | `8,200` | `2.80` (`37.7 h`) | **`12.51`** | **`41.7×`** | `0.056×` (**18.0× below**) | `0.38–1.63` (**138–600× below**) |

*\*`50 mg QD` was the Phase 2 chronic ADPKD dose (`NCT03203642`); `Tmax` ranged `3.6–16.4 h`. Concentrations converted using freebase MW `491.39 g/mol`.*

**Oral Absorption & Delivery Verdict:** Poor oral absorption is **NOT** the bottleneck (conventional tablets reach `134–1,250 nM` total `Cmax` with strong multi-day accumulation). **Liposomal/phytosome or sublingual formulations would NOT rescue XL647** — they cannot alter plasma/brain nonspecific binding (`fu,b = 0.0011`), BBB P-gp/BCRP efflux, or the `>100–1,000×` **selectivity inversion** favoring toxic EGFR/MK3/cardiac engagement over NLRP3.

---

## 6. Clinical Trials & Quantitative Human Safety Profile

Across **14 genuine XL647/tesevatinib trials** on ClinicalTrials.gov v2 (excluding unrelated keyword hit `NCT03854994`), **no indication succeeded**: Phase 3 `NCT01487174` (NSCLC vs. erlotinib) terminated for slow enrollment (`n=8`); Phase 2 NSCLC post-erlotinib (`NCT00522145`, `PMID:22011666`) failed (`3%` ORR, `67%` PD in T790M+); Phase 2 GBM (`NCT02844439`) yielded `2.5%` ORR / `2.3 mo` mPFS; Phase 1/2 HER2+ MBC (`NCT02154529`) terminated for lack of response; and **placebo-controlled Phase 2 ADPKD (`NCT03203642`, `50 mg QD`, up to 25.3 mo)** showed **no htTKV benefit at EOS** (`+0.0604` vs. `+0.0589 mL/m`) and **steeper Month 12 eGFR loss** (`-6.80` vs. `-2.18 mL/min/1.73m²`).

| Trial (Indication, Dose, `n`) | SAEs / Deaths | QT Prolongation | GI / Epithelial Tox | Hepatic / Renal / Pulmonary / Ocular / Other Key AEs |
| :--- | :---: | :---: | :--- | :--- |
| **`NCT03203642`** (ADPKD Ph2, `50 mg QD` vs. PBO, `n=38 vs. 40`) | **`15.8%`** (`6/38`) vs. `5.0%` (`2/40`); `0` deaths | **`7.9%`** (`3/38`) vs. `0%` (`0/40`) | Diarrhea **`55.3%`** vs. `32.5%` (haemorrhagic `5.3%` vs. `0%`); rash `23.7%` vs. `15.0%`; alopecia **`15.8%`** vs. `2.5%` | Vision blurred `7.9%` vs. `2.5%`; retinal haemorrhage **`5.3%`** vs. `0%`; retinal detachment SAE `1/38`; CAD SAE `1/38`; sinus bradycardia `5.3%` vs. `0%` |
| **`NCT01559363`** (ADPKD Ph1b/2a, `50–150 mg QD`, M/Th, MWF; `n=69`; **MTD `100 mg QD`**) | `4.3%` (`3/69`); `0` deaths | **`8.7%`** (`6/69`); **`25.0%` (`2/8`) ≥485 ms at `100 mg QD`** (`PMC5500456`) | Diarrhea `42.0%` overall (`50.0%` M/Th, `42.9%` MWF); rash/acneiform high | ALT ↑ **`15.9%`**, AST ↑ `10.1%`, creatinine ↑ **`18.8%`**, HTN `14.5%`, proteinuria `8.7%`, syncope `4.3%`, ventricular extrasystoles `4.3%`, angioedema SAE `1/69` |
| **`NCT02616393`** (NSCLC BM/LM Ph2, `300 mg QD`, `n=36`) | `58.3%` (`21/36`); `18` deaths (mostly disease) | **`41.7%`** (`15/36`) | Diarrhea **`66.7%`**, rash `30.6%`, acneiform `13.9%` | **DILI SAE `2.8%` (`1/36`)**; hypokalemia **`16.7%`** (`1` SAE; TdP cofactor); ALT `11.1%`, AST `8.3%`, HTN `13.9%`, bradycardia `8.3%`, AKI SAE `5.6%` |
| **`NCT02844439`** (rGBM Ph2, `n=40`) | `30.0%` (`12/40`); `28` deaths | **`17.5%`** (`7/40`) | Diarrhea **`77.5%`**, acneiform `42.5%`, rash `32.5%` | ALT ↑ **`20.0%`**, AST ↑ **`20.0%`**, hypokalemia `10.0%`, blurred vision `7.5%`, HTN `7.5%` |
| **`NCT02154529`** (HER2+ MBC + trast., `150–350 mg QD`, `n=17`) | `41.2%` (`7/17`); `8` deaths | `5.9%` (`1/17` at `350 mg`) | Diarrhea **`82.4%`** (SAE `17.6%`); acneiform `52.9%` | **Cardiac arrest SAE `1/17`**; **bilirubin ↑ SAE `1/17` + transaminase ↑ SAE `1/17`** (`300 mg`); hypokalemia `11.8%`; AKI `11.8%` |
| **`NCT00336765` / `NCT00086528`** (Solid tumors Ph1, `PMID:30030583`, `n=31/42`) | MTD: `300 mg QD` cont. / `350 mg` 5/14d | Common AE (`XL647-002`) | Rash, diarrhea, nausea, fatigue, dysgeusia | **DLT: Grade 3 pneumonitis (`1/6` at `300 mg QD`)** |

*Cardiovascular Context:* TKI-associated QTc prolongation (`>450 ms`) correlates with elevated heart failure hazard (`HR = 2.12–2.94`, `PMID:37208762`). The combination of **QTc prolongation (`7.9–41.7%`) + diarrhea-induced hypokalemia (`10–17%`) + vandetanib-class Black Box liability** is disqualifying for healthy-aging populations.

---

## 7. Regimen Fit Classification & Final Recommendation

- **`CHRONIC_DAILY_CANDIDATE`:** **NO.** Even at the lowest tested chronic dose (`50 mg QD`, `NCT03203642`), placebo-controlled toxicity was unacceptable for healthy aging (`QT prol 7.9% vs 0%`, `diarrhea 55.3%` incl. haemorrhagic, `alopecia 15.8%`, `retinal haemorrhage 5.3%`, steeper eGFR dip) while unbound exposure missed predicted NLRP3 `Kd` by `>100×`.
- **`INTERMITTENT_PULSE_ONLY`:** **NO.** Due to its **`~3-day` effective half-life**, bi-weekly (`M/Th`) and tri-weekly (`MWF`) `150 mg` schedules in `NCT01559363` still maintained continuous systemic EGFR exposure (`Cmax,u = 2.67–3.24 nM`, `Ctrough,u = 1.07–1.70 nM`, `43–50%` diarrhea, and `7–10%` QT prolongation) with zero NLRP3 window.
- **`REJECTED_CLINICAL_SAFETY`:** **FINAL VERDICT.** Do not advance XL647/tesevatinib into wet-lab aging/NLRP3 studies or longevity repurposing. Only a fundamentally different, non-kinase, non-hERG chemotype (e.g., selective MCC950-pocket scaffolds without lipophilic basic quinazoline liabilities) warrants NLRP3 investment.

---

## 8. Verified References

- **ChEMBL / PubChem / UniProt:** `CHEMBL3544983`, `CHEMBL3544982`, `CHEMBL1741208`, `CHEMBL4288808` (MCC950), `CHEMBL24828` (vandetanib BBW `warning_id=1966`), `CHEMBL3882729`, PubChem `CID 10458325` (`AID 1645840`, `1645841`, `1645842`, `1963596`, `2202728`, `2282659`), `CID 71301378`, UniProt `Q96P20`.
- **PubMed / EuropePMC:** `PMID:30030583` (`10.1007/s00280-018-3646-0`), `PMID:33785646`/`PMC8172524` (`10.1158/1535-7163.mct-20-0640`), `PMID:29191878` (`10.1126/science.aan4368`, `CHEMBL3991601`), `PMID:30973735` (`10.1021/acs.jmedchem.9b00350`, `CHEMBL4393671`), `PMID:17575237` (`10.1158/1078-0432.ccr-06-2590`), `PMID:18413839` (`10.1158/1078-0432.ccr-07-4367`), `PMID:22173702`/`PMC3261336`, `PMID:22722787`, `PMID:22011666`, `PMID:28729967`/`PMC5500456` (`10.5527/wjn.v6.i4.188`), `PMID:36669831`/`PMC10121800` (`10.1124/pharmrev.122.000629`), `PMID:37208762` (`10.1186/s40959-023-00178-x`), `PMID:39987774` (`10.1016/j.tice.2025.102795`), `PMID:37156816`, `PMID:36467503`.
- **ClinicalTrials.gov v2:** `NCT01487174`, `NCT00522145`, `NCT00364780`, `NCT02616393`, `NCT02844439`, `NCT02154529`, `NCT01559363`, `NCT02616055`, `NCT03203642`, `NCT03096080`, `NCT00086528`, `NCT00336765`, `NCT00704392`, `NCT02205463`.