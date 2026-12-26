<!-- task_key=pk_cmax_audit:ephx2_CHEMBL5314579 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Clinical PK Audit: ZILURGISERTIB (`CHEMBL5314579`) — EPHX2 (sEH)

## Verdict: `PK_SAFETY_BLOCK`

**Regulatory Status Update:** Despite task metadata listing Phase 2, **zilurgisertib fumarate dihydrate** (**ATEBRIOZ**, `INCB000928`, `NBU-928`, CAS `2173389-57-4`, CID `138628908`, free-base MW `502.66` g/mol [ChEMBL] / `502.6` [PubChem], dihydrate salt MW `654.76`, InChIKey `KPRPFTOLWQQUAV-OCVAFRRMSA-N`) was **FDA-approved 2026-09-25** (**NDA 221198**, Priority Review, NME, Orphan; Mirum Pharmaceuticals, licensed from Incyte; DailyMed `f542e4b0-072a-42c6-80c9-5977054971e0`, Oct 2026) to reduce new heterotopic ossification (HO) in adults and adolescents ≥12 y with **fibrodysplasia ossificans progressiva (FOP)**. No EMA approval was retrieved.

**Bottom Line:** At **100 mg PO QD**, zilurgisertib achieves **sustained unbound plasma exposure** (`Cmax,u,ss = 334 nM [0.334 µM]`, `Ctrough,u,ss = 105 nM`, `t1/2 = 27.4 h`), continuously covering a 100 nM peripheral target (`3.34×` peak, `1.05×` trough). However, it receives **`PK_SAFETY_BLOCK`** for chronic aging/geroscience repurposing against **sEH/EPHX2** (`UniProt: P34913`, `CHEMBL2409`) owing to: (1) FDA weight-of-evidence (WoE) **hepatic carcinogenicity risk** with **0× safety margin** (preneoplastic basophilic foci of cellular alteration [FCA] in female rats at **1× MRHD AUC**); (2) **pregnancy contraindication & teratogenicity at 1× AUC**; (3) **obligate ALK2 suppression** (`IC50 = 18–23 nM` biochem, `50 nM` cellular; `6.7–16.7×` below `Cmax,u`) driving hepcidin suppression, TSAT rise, epistaxis, and alopecia; (4) **MATE1/MATE2-K inhibition** (avoid **metformin**); (5) limited BBB entry (rat `Kp,uu,CSF = 0.14`); and (6) **zero experimental EPHX2 potency data**.

---

## 1. Human Dosing & ADME / Pharmacokinetics Table

| Parameter | Verified Value | Notes & Source |
| :--- | :--- | :--- |
| **Approved Regimen** | **100 mg PO QD** (4 × 25 mg tabs; 32.55 mg salt/tab) | With/without food; whole or crushed in water, orange juice, applesauce, or plain yogurt. Avoid grapefruit/pomelo. **50 mg QD** w/ strong CYP3A4 inhibitor. (NDA 221198 Label §§2.2–2.3) |
| **Tested Dose Range** | SAD 10–500 mg; MAD 50–400 mg QD & **300 mg BID** (10 d); MF up to **600 mg QD** | MTD not reached. (FDA Review Ref `5875172`/`5860174`; `PMID:39652202`; `NCT04455841`) |
| **Oral Bioavailability (`%F`)** | **Human abs. BA ND; est. 38%–74%** (`[14C]` 400 mg PO) | Preclinical PO/IV: **rat 68 ± 17%**, **dog 57 ± 11%**, **monkey 52%**. (FDA Review pp. 26, 130–131) |
| **Food Effect** | **None**: `AUC0-inf` GMR **1.03** (0.97–1.10); `Cmax` **0.98** (0.91–1.06) | Fasted vs. high-fat meal (`INCB00928-101`, n=12; `Tmax` 3 vs. 4 h). Crushed vs. whole: `AUC`/`Ctrough` comparable; `Cmax` +20–30%. (Label §12.3; Review pp. 26, 90–92; `PMID:39652202`) |
| **`Tmax`, SS & Linearity** | **2.1 h** (2.0–4.0 h, HV); SS by **Day 5**; `Racc` **1.7×** | SD (10–500 mg) ~proportional; MD (50–400 mg QD) slightly **supra-proportional** (exp. `Cmax` **1.209**, `AUC` **1.243**; PopPK `Km = 1,568 nM`, `Vmax = 10,824 nmol/L/h`). Calc. `Racc = 2.20×`. (Review pp. 26, 162, 173) |
| **Total `Cmax,ss` (100 mg QD)** | **893 nM** (35.4% CV; **448.9 ng/mL**) FOP adults | Ped. (12–16 y): **883 nM**. HV Day 10 geo mean: **605 nM** (36% CV). FOP ~+29% `Cmax`, +14% `AUC` vs. HV. (Label §12.3; Review pp. 25, 28, 162) |
| **Protein Binding & `fu`** | **62.6% bound (`fu = 0.374`)** ex vivo (n=28, ±9.4%) | HSA `fu ~42.7%`, AGP `~49.0%`. *Caveat:* early 4-h in vitro dialysis gave `fu = 0.148` (under-equilibrated vs. ≥6 h); FDA adopts **ex vivo `0.374`**. Blood:plasma = **1.04**. (`PMID:41360500`; Review pp. 132, 155) |
| **Unbound `Cmax,u,ss`** | **334 nM (`0.334 µM`; 167.9 ng/mL)** | `893 × 0.374 = 333.98 nM` (matches Review `0.334 µM`). w/ 4-h in vitro `fu = 0.148`: `132.2 nM`. |
| **`AUC0-24h,ss` & `Ctrough,ss`** | **`11,980 nM·h`** (30.4% CV); **`Ctrough = 282 nM`** (36.2% CV) | `Cave = 499.2 nM` (`Cave,u = 186.7 nM`); **`Ctrough,u = 282 × 0.374 = 105.5 nM`**. *(Review p. 25 Table 6 typo `1198nM h`; Label §12.3, p. 28–29 & `Dose/(CL/F) = 11,304 nM·h` confirm `11,980 nM·h`.)* |
| **`CL/F`, `Vz/F`, `t1/2`** | **`17.6 L/h`** (28.7%); **`694 L`** (35.4%); **`27.4 h`** (23%) | `ln(2)×694/17.6 = 27.33 h`. HV Day 10 mean `t1/2 = 25.4 ± 3.26 h` (22.8–31.4 h, `PMID:39652202`). Renal `CL` 3.57–4.27 L/h (16–27% of total CL). |
| **Metabolism & Mass Balance** | **CYP3A4/5 (`fm` 77–87%)**, **CYP2D6 (13–23%)**; **no UGT** | Negative UDPGA HLM glucuronidation (`DMB-19.103`). `[14C]` 400 mg (`INCB00928-107`, n=7): **87.5%** recovered — **49% feces** (10% parent, M6 13.3%, M26 7.92%, M1 5.39%, M28 4.64%), **38.5% urine** (28% parent). Plasma **89% parent**; max metabolite M6 `4.5%`. (Review pp. 133, 155, 163–164) |
| **BBB & Distribution** | Rat **`Kp,brain = 0.20`** (203 nM); **`Kp,uu,CSF = 0.14`** (54.8 nM) | Rat IV infusion + QWBA (lowest in brain, spinal cord, lens). **Melanin `Kd = 0.45 µM`**: pigmented ocular ~65× albino, retained 672 h. **Saliva:plasma ~2.7–3.1×**. (Review pp. 132–133, 162–163) |
| **Transporters & DDIs** | Sub: P-gp (minor BCRP/MRP2). Inh: **MATE1 (`2.3 µM`), MATE2-K (`9.2 µM`)** | No CYP inh (`IC50 ≥67 µM`) or ind (≤30 µM). Non-clinical P-gp (`400 µM`), BCRP (`109–190 µM`), OATP1B1 (`>50`), OATP1B3 (`120`), OCT2 (`92`), OAT1/3 (`>300`). **Itraconazole:** `Cmax` **1.28×**, `AUC` **2.13×**. **Rifampin:** `Cmax` **−56% (`2.27×↓`)**, `AUC` **−79% (`4.76×↓`)**. Efavirenz PBPK: `AUC −58–60%`. (`PMID:40462754`; Review pp. 92–93, 156–159) |
| **Renal / Hepatic / Age** | Renal `AUC` GMR: mild `0.98`, mod `1.64`, sev `1.70`, ESRD `1.47–1.68` | Hepatic sev `AUC` **+25%** (no dose adj.). PopPK age **50–80 y (Q4)** vs. 27–50 y: **`AUCss +26%`**, **`Ctrough +39%`** (`exp −0.448`). (`PMID:41360500`; Review pp. 83–86, 172–173) |

---

## 2. Unbound Target-Engagement Ratios (`fu = 0.374`, MW `502.66`)

| Regimen / Timepoint | `Cmax,tot` (nM / ng/mL) | `Cmax,u` (nM / µM) | `/100 nM` | `/1 µM` | `/10 µM` | Est. CSF `Cu` (`Kp,uu=0.14`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **100 mg QD FOP SS (Peak)** | **893 / 448.9** | **334.0 / 0.334** | **3.34×** | **0.334×** | **0.033×** | **46.8 nM** |
| 100 mg QD FOP SS (`Cave`) | 499 / 250.9 | 186.7 / 0.187 | 1.87× | 0.187× | 0.019× | 26.1 nM |
| 100 mg QD FOP SS (`Ctrough`) | 282 / 141.8 | 105.5 / 0.105 | 1.05× | 0.105× | 0.011× | 14.8 nM |
| 100 mg QD + itraconazole | 1,143 / 574.6 | 427.5 / 0.427 | 4.27× | 0.427× | 0.043× | 59.9 nM |
| 100 mg QD + rifampin | 393 / 197.5 | 147.0 / 0.147 | 1.47× | 0.147× | 0.015× | 20.6 nM |
| 50 mg QD HV D10 (n=9) | 375 / 188.5 | 140.2 / 0.140 | 1.40× | 0.140× | 0.014× | 19.6 nM |
| 100 mg QD HV D10 (n=8) | 605 / 304.1 | 226.3 / 0.226 | 2.26× | 0.226× | 0.023× | 31.7 nM |
| 200 mg QD HV D10 (n=9) | 1,840 / 924.9 | 688.2 / 0.688 | 6.88× | 0.688× | 0.069× | 96.3 nM |
| 400 mg QD HV D10 (n=9) | 4,250 / 2,136 | 1,589.5 / 1.589 | 15.89× | 1.589× | 0.159× | 222.5 nM |
| 300 mg BID HV D10 (n=12) | 4,690 / 2,358 | 1,754.1 / 1.754 | 17.54× | 1.754× | 0.175× | 245.6 nM |
| 600 mg QD MF D15 (`NCT04455841`) | 5,410 / 2,719 | 2,023.3 / 2.023 | 20.23× | 2.023× | 0.202× | 283.3 nM |

**Experimental Potency & Selectivity vs. `Cmax,u = 334 nM`:**
- **EPHX2/sEH (`CHEMBL2409`, `P34913`):** **0** bioactivities (ChEMBL/PubChem/FDA) & **0** EuropePMC hits; computational hit (`−11.557 kcal/mol`) is **unvalidated**. (`PMID:42793211` / `PMC13605132` proposed `DB18152` computationally for IRAK4, not EPHX2.)
- **ALK2/ACVR1 (`CHEMBL5903`, PDB `9RDA`):** Biochem `IC50 = 18–23 nM` (FDA ~20 nM WT/R206H) → **`Cmax,u/IC50 = 16.7×`**, `Ctrough,u = 5.3×`; cellular BMP6 `IC50 = 50 nM` → **`6.68×`** (`Ctrough,u 2.11×`; `PMID:41256990`; Review p. 125).
- **Off-targets:** ALK1 (`CHEMBL5311`) `307–323 nM` (**`1.09×`**), ALK3 (`CHEMBL5275`) `914–923 nM` (`0.37×`), ALK6 (`CHEMBL5476`) `3,300–4,500 nM`, ALK5 (`CHEMBL4439`) `5,764–6,280 nM` (TGFβ1 cell `6.4 µM`). Best non-kinase hit (110-panel): **H3R `1.6 µM`** (`0.21×`). **hERG `>100 µM`** (`0.003×`). **MATE1 `2.3 µM`** (`0.145×`), **MATE2-K `9.2 µM`** (`0.036×`) — both >0.02 ICH M12 cutoff. Thus, any exposure ≥100 nM yields **near-complete on-target ALK2 blockade** with zero selectivity window.

---

## 3. ClinicalTrials.gov & Safety Assessment for Aging

| NCT ID | Phase / Status | Condition (N) | Key Findings |
| :--- | :--- | :--- | :--- |
| `NCT05090891` | Ph2 / **RECRUITING** | **FOP** (est. 98, 2–99 y) | Pivotal Trial 201 (N=63 ≥12 y, 100 mg QD, 24 wk DB + 292 wk OLE); new HO vol diff `−15.8 cm³` (95% CI `−32.1, −6.0`). |
| `NCT04455841` | Ph1/2 / **COMPLETED** | **MF anemia** (N=84, ≥18 y) | LIMBER-104 (50–600 mg QD / 300 mg BID ± ruxolitinib; `10.1182/blood-2025-3795`). D15 mono `Cmax` 265–5,914 nM; 16/84 deaths, 33/84 SAEs (disease-confounded). |
| `NCT04582539` | Ph1/2 / **TERMINATED** | **MDS/MM anemia** (N=22) | Stopped: *"Strategic Business Decision"*. 25–600 mg QD; D15 `Cmax` 350–2,620 nM; 3/21 deaths, 7/21 SAEs. |
| `NCT05099445` | Ph1 / **COMPLETED** | **Renal imp./HD PK** | No CT.gov results; published in `PMID:41360500` (`PMC13122279`). |

**Aging / Longevity Trials:** **None.** Label §8.5 notes insufficient adults ≥65 y to evaluate geriatric differences.

### Safety Liabilities Triggering `PK_SAFETY_BLOCK`
1. **Hepatic Carcinogenicity Risk (0× Margin):** 26-wk rat study caused Perls'+ hepatic iron accumulation, ALT `+2.6×`, Kupffer cell hyperplasia, and **preneoplastic basophilic FCA in all female rats at ≥10 mg/kg/d (`1× MRHD AUC`, NOAEL not established)** and males at 30 mg/kg/d (`8×`). FDA accepted a WoE assessment instead of 2-y bioassays, concluding plausible **hepatic tumor risk** (ALK2→hepcidin↓→iron overload→oxidative DNA damage; Label §13.1; Review pp. 51–53).
2. **Teratogenicity / Contraindication (1× AUC):** Embryofetal lethality at `14× AUC`, skeletal defects at `3×`; PPND showed VSD, lateral ventricle dilatation, ocular/bone malformations, and reduced F1 mating index at **≥1× MRHD AUC** (Label §§4, 5.1, 8.1).
3. **Human On-Target AEs (Trial 201 DB, N=32 vs. 31):** **Epistaxis 12.5% vs. 0%** (RD `+12.5%`, 95% CI `0.6–28.2%`), arthralgia 21.9% vs. 9.7%, URTI 21.9% vs. 9.7%, nausea 12.5% vs. 3.2%, rash 9.4% vs. 0%, **alopecia 6.3% vs. 0%** (hair-follicle anaphase arrest), **undetectable hepcidin shift 31.3% vs. 3.2%**, **high TSAT shift 40% vs. 14.8%** (70% OLE; mean iron/ferritin remained within normal range to Wk 100).
4. **CV, DDI & Ocular:** Dog HR `+17 BPM` (15 mg/kg, `7× Cmax`) and `+70 BPM` (50 mg/kg); human ECG study (`PMID:41127889`) noted dose-dependent HR effect but no QTcI risk (slope `0.02 ms/µM`, up to `6.7× Cmax`). **MATE1/2-K inhibition requires avoiding metformin** (Label §7.2) — a critical geriatric/geroscience conflict. High ocular melanin retention (672 h). *(Aged-rat bone strength was preserved.)*

---

## 4. Conclusion

**`PK_SAFETY_BLOCK`** — Although 100 mg PO QD sustains peripheral unbound exposure (`Cmax,u = 334 nM`, `Ctrough,u = 105 nM`, `t1/2 = 27.4 h`; limited CNS `Kp,uu,CSF = 0.14`) appropriate for FOP, the **0×-margin WoE hepatic carcinogenicity signal**, **1×-AUC teratogenicity**, **inescapable ALK2/hepcidin/iron dysregulation**, **epistaxis/alopecia**, **HR signal**, and **metformin DDI** preclude chronic preventive aging/EPHX2 repurposing — especially without validated EPHX2 potency. Biochemical sEH assay validation (`CHEMBL2409`) is required before any probe work; selective sEH inhibitors are preferred.