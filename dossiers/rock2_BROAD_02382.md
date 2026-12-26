# Primary Audit: KD025 (Belumosudil / SLx-2119) — ROCK2 (`CHEMBL2973`)

**ID:** `rock2_BROAD_02382` | **Verdict:** `UNCERTAIN_NEEDS_DATA` *(non-novel FDA-approved ROCK2 inhibitor; unvalidated for aging)* | **Regimen Fit:** `INTERMITTENT_PULSE_ONLY` *(tentative; FDA-approved daily dosing is restricted to refractory cGVHD, not broad preventive aging)*

---

## 1. Executive Summary & Metadata Correction

BroadHub lists KD025 (`BROAD_02382`) as `"phase": "Phase 2"`. In reality, **KD025 is belumosudil (SLx-2119)** — the canonical, first-in-class, **FDA-approved (Phase 4)** selective ROCK2 inhibitor marketed as **Rezurock®** (belumosudil mesylate; `NDA 214783`, approved July 16, 2021; Kadmon/Sanofi) for chronic graft-versus-host disease (cGVHD) after ≥2 prior systemic lines (`PMID:34463931`, `PMID:35135839`). **Novelty against ROCK2 is zero** (`max_tanimoto = 0.2527` reflects reference-set diversity, not novelty).

Docking/MD metrics fit a known ATP-competitive hinge binder: consensus **−9.971 kcal/mol** (`-9.725`/`-10.218`), MD `STABLE_BINDER` (RMSD `1.017 Å`, interaction `−47.66 kcal/mol`), contacting ROCK2 (`UniProt:O75116`, kinase domain 92–354) P-loop (`ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `GLY104_A`, `GLU105_A`), hinge (`GLU170_A`), and DFG (`ALA231_A`, `ASP232_A`). **Structural caveat:** none of the 23 ROCK2 PDB entries contain belumosudil; its sole PDB co-crystal is with off-target **CK2α** (`PDB:7Z39`, 1.60 Å, `UniProt:P68400`, `PMID:36189718`).

| Property | Verified Value | Source |
| :--- | :--- | :--- |
| Free Base / CAS | `CHEMBL2005186` / `CID:11950170` / `CAS:911417-87-3` / `UNII:834YJF89WO` | ChEMBL, PubChem |
| Mesylate Salt | `CHEMBL4802130` / `CID:146025939` / `CAS:2109704-99-4` (242.5 mg ≡ 200 mg base) | `NDA 214783`, PubChem |
| InChIKey / Formula | `GKHIVNAUVKXIIY-UHFFFAOYSA-N` / `C26H24N6O2` (salt `C27H28N6O5S`) | PubChem, ChEMBL |
| MW / XLogP / TPSA | `452.52` (salt `548.63`) / `4.8` (`ALogP 4.82`) / `104.8–105 Å²` | PubChem, ChEMBL |
| HBD/HBA/RTB/QED | `3`/`6`/`7`/`0.33` (task `0.327`), 0 Ro5 violations, 5 aromatic rings | ChEMBL, PubChem |

*Note:* `CHEMBL5415229` (`C26H26N6O2`, MW `454.53`) is a distinct dihydro curation record, not belumosudil.

---

## 2. Novelty, Aging Evidence & Clinical Trials

Published as a selective ROCK2 inhibitor since 2008 (`PMID:18832915`). Of **46** ClinicalTrials.gov records matching `belumosudil OR KD025 OR SLx-2119`, ≥5 are **name-collision artifacts** testing NKG2D CAR-T cells coded `"KD-025"` (`NCT04270461`, `NCT05131763`, `NCT04550663`, `NCT06509490`, `NCT05382377`).

- **Aging/healthspan preclinical data (no lifespan/ITP study exists):** Reverses age-induced cerebral endothelial dysfunction in 22-mo mice (`PMID:29531174`); modulates age-related mesenteric myogenic tone (`PMID:30198176`, `PMID:41248480`); suppresses M2-macrophage neovascularization in AMD (`PMID:25704819`); induces beige fat programs matching lean-aging `ROCK2+/-`/`+/KD` mice (`PMID:31914704`); promotes FUNDC1/PFKP chondrocyte mitophagy in OA (`PMID:37838829`); alleviates hypertensive cardiac/aortic fibrosis and renal injury without lowering BP (`PMID:42836284`); reduces microvascular obstruction (not infarct size) in rat myocardial I/R (`PMID:41704339`); protects in focal stroke (`PMID:24466563`) and BBB disruption (`PMID:30014540`, `PMID:28510599`); rebalances Th17/Treg (`PMID:25385601`, `PMID:26983850`, `PMID:42477845`). **CNS caution:** impairs pro-repair microglial repopulation after TBI (`PMID:38211634`). Schizophrenia (`PMID:41922796`) and NAc microdialysis (`PMID:42041096`) show central activity at high doses, but human CNS exposure is unknown. (`PMID:42766659` studies host MUC13-ROCK2, not KD025.)
- **Clinical readouts:**
  - **cGVHD (Approved):** ROCKstar (`NCT03640481`, `PMID:34265047`): best ORR 74% (200 mg QD) / 77% (BID); FDA C7D1 ORR 75% (N=65, 6% CR, 69% PR; median DOR 1.9 mo, 62% event-free ≥12 mo; `PMID:35135839`). Tissue collagen/IL-17/TGF-β1 fell in oral biopsies (`PMID:40311075`). Real-world vs. BAT (`PMID:40875591`, 6-mo ORR 38.7% vs. 26.8%, P=0.031); French (`PMID:40169928`), German-Swiss (`PMID:39809902`), China Ph2 (`PMID:38532458`), Japan Ph3 (85.7% ORR, `PMID:40024700`). BOS lung ORR 32% (0% score 3; `PMID:36083121`). Ph3 CLAD recruiting (`NCT06082037`).
  - **IPF (`NCT02688647`, Ph2, N=76, 400 mg QD vs. BSC):** **Negative descriptive signal** — Wk 24 ΔFVC −115.8 mL (SD 330.3) vs. −71.2 mL (BSC, SD 254.2); ΔFVC% −2.82% vs. −2.00%.
  - **dcSSc (`NCT03919799`, Ph2, terminated N=36, `PMID:40088930`):** Halted for slow enrollment (not safety); CRISS ≥60% missed (QD P=0.9472; BID P=0.3078); ΔmRSS −9.2 vs. −8.6 placebo (P=0.7710).
  - **Psoriasis (`NCT02317627`, `NCT02852967`):** Ph2a PASI50 46% (`PMID:28389592`), stalled before Ph3.

---

## 3. ChEMBL Pharmacology, CK2α Off-Target & SAR

| Target (`ChEMBL`/`UniProt`) | Potency | ROCK2 Ratio | Evidence |
| :--- | :--- | :--- | :--- |
| **ROCK2** (`CHEMBL2973`/`O75116`) | `IC50 ≈100 nM` (label); `Ki 40–105 nM`; `Kd 65 nM`; HTRF `119.5 nM` | 1× | FDA label, `CHEMBL4665758`, `CHEMBL5390280`, `CHEMBL5725228` |
| **ROCK1** (`CHEMBL3231`) | `IC50 ≈3 µM` (label); `Ki 500–501 nM`; HTRF `3,259.5 nM` | **5–30×** | FDA label, `CHEMBL1201862`, `CHEMBL5390280` (`PMID:37943013`)* |
| **CK2α** (`CHEMBL3629`/`P68400`) | **`IC50 50 nM`**, **`Ki 100 nM`**, **`Kd 128 nM`** | **0.5–1×** | `CHEMBL1201862`, `PMID:34443331`, **`PDB:7Z39`** (`PMID:36189718`) |
| **BLK** (`CHEMBL2250`) | `Ki 1,000 nM` | ~10× | `CHEMBL1201862` |
| **DYRK1A / STK3** | `Ki 2,512 nM` | ~25× | `CHEMBL1201862` |
| **CLK4 / STK17A** | `Ki 3,162 nM` | ~32× | `CHEMBL1201862` |
| **AURKB / CLK2** | `Ki 5,012 nM` | ~50× | `CHEMBL1201862` |
| DDR1 / HDAC6 / 3CLpro | 30.7%@25 µM / ≤4.8% / inactive | >250× | `CHEMBL6109164`, `CHEMBL4808148`, `CHEMBL4495564` |

*\*Anomaly:* Two review-mined ChEMBL rows report ROCK1 `IC50 24 nM` (`CHEMBL6103568`, `PMID:39832444`) and `Ki 40 nM` (`CHEMBL4270539`, `PMID:29969256`), contradicting the FDA label and primary assays (likely curation swaps).

**CK2α target-deconvolution alert:** Belumosudil is **equipotent on CK2α** (`IC50 50 nM`, `Kd 128 nM`, verified in `PDB:7Z39`). Both **anti-adipogenesis** (`PMID:34443331`) and **β-cell glucolipotoxicity protection** (`PMID:38211571`) are **CK2α-mediated, not ROCK2-mediated**. Newer analogs offer superior isoform selectivity: `A31` (`IC50 3.7 nM`, 19×; `A32–35` up to 216× vs. KD025 via Phe103; `PMID:37943013`) and `7u` (`IC50 36.8 nM`, >250×; `PMID:39126868`).

---

## 4. Human Oral PK, Delivery & Free-Concentration Math

| PK Parameter (200 mg PO) | Verified Value | Source |
| :--- | :--- | :--- |
| Oral `%F` (absolute) | **63.7%–64%** (CV 17%; `[14C]` IV microtracer) | FDA label, `NCT03907540`, `PMID:35231159` |
| Food Effect (high-fat) | `Cmax` **2.2×** (`2,100` vs `821 ng/mL` SD), `AUC` **~1.8–2.0×**, `Tmax` +0.5 h | FDA label, `NCT02557139`, `PMID:35238174` |
| SS `Cmax` / `AUC0-24` (cGVHD) | **`2,390 ng/mL`** (`5,282 nM`, CV 44%) / **`22,700 h·ng/mL`** (`50.2 µM·h`, CV 48%) | FDA label (`Tmax` 1.26–2.53 h; accum 1.4×) |
| `Vss` / `CL` / `t1/2` | `184 L` / `9.83 L/h` / **`19 h`** in cGVHD (`5.3 h` single-dose HV) | FDA label, `NCT03907540` |
| Protein Binding | **99.9% HSA**, **98.6% AAG** (in vitro) | FDA label |
| Metabolism / Excretion | CYP3A4 > 2C8/2D6/UGT1A9; **85% feces** (30% parent), **<5% urine** | FDA label, `PMID:35231159` |
| `KD025m2` (fed SD) | `Cmax 412 ng/mL` (19.6%), `AUC0-last 1,320 h·ng/mL` (**13.5%** parent) | `NCT02557139`, `PMID:35230741` |
| Hepatic (Child-Pugh C) | Total `AUC` **4.2×**, **free `Cmax` 5.4×**, **free `AUC` 16×** (avoid B/C) | `NCT04166942`, `PMID:40614122` |
| BBB / Delivery | `TPSA 105 Å²`, **P-gp substrate**; human CSF `Kp,uu` unknown | FDA label, PubChem |

**Free-concentration math (200 mg QD fed SS, `MW = 452.52 g/mol`):**
- Total `Cmax` = `2,390 ÷ 452.52 × 1,000` = **`5,282 nM` (5.28 µM)**; `Cavg,ss` = **`2,090 nM`**.
- At HSA binding `99.9%` (`fu = 0.001`): **`Cmax,u = 5.28 nM`**, **`Cavg,u = 2.09 nM`**.
- **Ratios vs. potency:** `Cmax,u / ROCK2 IC50(100 nM)` = **`0.053×`** (~19× below IC50); `/ Ki(40 nM)` = **`0.132×`**; `/ Kd(65 nM)` = **`0.081×`**; `/ CK2α IC50(50 nM)` = **`0.106×`**; `/ ROCK1 IC50(3 µM)` = **`0.0018×`**. *(If AAG-only `fu = 0.014`: `Cmax,u = 73.9 nM`, `0.74×` IC50. Exact whole-plasma `fu` and `KD025m2` potency remain unreported in retrieved abstracts.)*
- **Delivery:** Tablets achieve 64% `%F` **only with food and normal gastric pH** (rabeprazole −80% AUC, omeprazole −47%). Oral suspension (`NCT04735822`, `PMID:38345529`) cuts food effect to +19% AUC; liposomal/phytosome formulation is unnecessary.

---

## 5. Safety, DDIs & Geriatric Risk

| Domain | Verified Finding | Source |
| :--- | :--- | :--- |
| Boxed / Contraind. | **None / None** | FDA `NDA 214783` |
| hERG / QTc | **Negative TQT:** ΔΔQTcF >10 ms excluded at 200 & 1,000 mg (≤`12,080 ng/mL`) | `PMID:35881051`, FDA label |
| Genotox / Carcinog. | Ames/HPBL/rat MN **neg.**; 6-mo Tg.rasH2 (15/30 mg/kg/d) **neg.** *(no 2-yr assay)* | FDA label |
| DILI / Hepatic | Transient AST/ALT↑; **no acute DILI** in LiverTox; cGVHD Gr 3–4 GGT **11%**, ALT **2%**; FAERS `ROR 5.64` | `PMID:39110823`, FDA label, `PMID:43104938` |
| Repro / Fertility | **Teratogenic:** rabbit **0.08×**, rat **1.4×** human AUC; rat/dog sperm degen. at **~1×** AUC (incomplete rat recovery) | FDA label Sec 5.1, 8.1, 13.1 |
| Infections / Heme | Infections **53%** (16% Gr 3–4), Gr 3–4 lymphopenia **13%**; FAERS IgG↓ `ROR 5.75`, RSV `ROR 4.02` | FDA label, `PMID:43104938` |
| Other / FAERS | Hemorrhage **23%** (5% Gr 3–4), HTN **21%** (7%), nausea 42%, diarrhea 35%, 18% DC; `3,361` FAERS (`1,679` serious, `303` death, cGVHD-confounded) | FDA label, openFDA |
| **Critical DDIs** | **Rosuvastatin (BCRP/OATP1B1): AUC 4.6×, Cmax 3.6×**; **Sirolimus C/D +160%** (57% supratherapeutic); **Tacrolimus +113%**; **Dabigatran 2×**; UGT1A1 (−40% ralt-gluc.); **Rabeprazole −80%**, **Rifampin −72%** | FDA label, `PMID:35230741`, `PMID:40145677`, `PMID:37355201` |

DEREK alerts flagged 2 forced-degradation products (`PMID:39391480`); mice showed prolonged tail bleeding without ICH expansion (`PMID:29928660`). **Geroscience warning:** co-dosing with **rosuvastatin** or **rapamycin/sirolimus** produces major exposure spikes; healthy-aging long-term safety is unestablished (`PMID:35135839`).

---

## 6. Access, IP & Final Audit Conclusion

- **CAS & Access:** `911417-87-3` (free base) / `2109704-99-4` (mesylate); lab vendors widely stock KD025. **Rx-only orphan specialty drug — NOT OTC, NO generic** (`2,627` PubChem patent xrefs, e.g., `US-11198680-B2`). Approved in US (2021) and Japan (`PMID:40024700`, 2024); **no EMA approval** as of 2025 despite EU orphan status (`PMID:39809902`). CADTH required price reduction (`PMID:38648309`); US payer model (`PMID:35674411`).
- **Verdict: `UNCERTAIN_NEEDS_DATA`** *(non-novel FDA-approved control; lacks black-box/TQT/DILI toxicity to justify `REJECTED_CLINICAL_SAFETY`, yet blocked by zero novelty, CK2α confounding, negative IPF/dcSSc readouts, reproductive/infection/DDI hazards, and zero lifespan data).* **Regimen fit: `INTERMITTENT_PULSE_ONLY`** *(tentative).*
- **Key gaps:** (1) total whole-plasma `fu` and `KD025m2` potency (`Cmax,u 5.3 nM` vs `IC50 100 nM` paradox); (2) human CNS `Kp,uu`; (3) ROCK2-vs-CK2α deconvolution; (4) mammalian lifespan study without rapamycin/statin DDIs; (5) favor 2nd-gen CK2-sparing ROCK2 scaffolds (`A31`/`7u`).