# Tier 1 Primary Audit: Pritelivir (`BROAD_03574`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Classification:** `INTERMITTENT_PULSE_ONLY` *(not `CHRONIC_DAILY_CANDIDATE`; acute profile does not meet `REJECTED_CLINICAL_SAFETY`)*  
**Regulatory Update (Critical):** Although screening metadata lists `"Phase 2"`, **pritelivir mesylate (`HOVILPRI`, NDA 221154)** received **FDA approval on 2026-10-09** (Priority Review, Type 1 NME; Asahi Kasei Therapeutics / AiCuris Anti-infective; marketed 2026-12-07) for refractory mucocutaneous HSV in immunocompromised adults.

---

## 1. Compound Identity & Novelty Check

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| Name / Synonyms | Pritelivir; AIC316; AIC090093; BAY 57-1293; `HOVILPRI` | `CHEMBL4069597`, FDA `NDA221154` |
| CAS / PubChem CID / UNII | `348086-71-5` / `CID 491941` (150 SIDs) / `07HQ1TJ4JE` | PubChem, openFDA |
| InChIKey / Formula / MW | `IVZKZONQVYTCKC-UHFFFAOYSA-N` / `C18H18N4O3S2` / `402.50 g/mol` (mesylate·H₂O: `516.62`) | PubChem, FDA Label §11 |
| SMILES | `Cc1nc(N(C)C(=O)Cc2ccc(-c3ccccn3)cc2)sc1S(N)(=O)=O` | `CHEMBL4069597` |
| Physicochemical | XLogP `2.1` (ALogP `2.37`); TPSA `143 Å²` (PubChem S-incl.) / `106.25 Å²` (ChEMBL N/O); HBD `1`, HBA `6–7`, RTB `5`, QED `0.71`, Ro5 `0` | PubChem, ChEMBL |
| Aq. Solubility | `11.5 µg/mL` at pH 7.4 (buffer pH 3.5–7 entry `100 µg/mL`; PEG 400 `78.7 mg/mL`) | `CHEMBL4354791` (`PMID:32346467`) |

**Novelty Assessment — Genuinely Novel Repurposing Hypothesis:**
- **PubMed / EuropePMC:** Broad query `(pritelivir OR AIC316 OR "BAY 57-1293") AND ("15-PGDH" OR HPGD OR "hydroxyprostaglandin" OR PGE2 OR prostaglandin)` returned 10 hits; inspection of top records (`PMID:41880294`, `38603466`, `35690957`, `25275644`) confirms **zero** link to 15-PGDH (`HPGD`) inhibition—only incidental full-text mentions of prostaglandins/antivirals. Query `pritelivir AND "SW033291"` returned **0** hits.
- **ChEMBL & PubChem BioAssay:** **0/77** ChEMBL bioactivities on `CHEMBL1293255`; **0/97** PubChem BioAssays (`CID 491941`) target 15-PGDH; **0/12** ChEMBL analogs at ≥40% similarity (`77–100%`, incl. `CHEMBL4562772`) have 15-PGDH records.
- **Scaffold Distinction:** Max Tanimoto vs. known 15-PGDH inhibitors is `0.1899`. Pritelivir is a **5-sulfamoyl-thiazole-2-acetamide**, structurally unrelated to canonical thieno[2,3-b]pyridine sulfoxides (`SW033291`, `Ki = 0.1 nM`, `PMID:28398755`; `PDB:8CVN` ligand `SWL`) or bicyclic `IC50 = 0.05 nM` modulators (`CHEMBL6115043`, `PMID:40104792`).

---

## 2. Structural Docking Audit (15-PGDH, `UniProt:P15428`)

- **Consensus Docking:** `-9.809 kcal/mol` (`conf1: -9.676`, `conf2: -9.941`; 16 contacts, 5 polar). Idealized ΔG = RT ln(Kd) yields implied `Kd ≈ 64.6 nM` (298 K; range `51.7–80.8 nM`) or `122.5 nM` (310 K)—treat strictly as an upper-bound hypothesis given typical 10–100× scoring error.
- **Experimental Pocket Validation:** Direct ≤4.5 Å contact analysis against co-crystallized human 15-PGDH structures (`PDB:2GDZ` 1.65 Å NAD⁺; `PDB:8CVN` 2.4 Å Cryo-EM `SWL`+NADH; `PDB:9PFM` 1.88 Å `SWL`+NAD⁺) shows **8/10** reported docking residues genuinely line the substrate/inhibitor pocket:
  - `8CVN` (`SWL`): **7/10** overlap (`ALA140`, `ASN95`, `GLN148`, `GLY184`, `ILE190`, `ILE210`, `LEU139`).
  - `9PFM` (`SWL`): **7/10** overlap (`ALA140`, `ASN95`, `GLN148`, `GLY184`, `ILE190`, `ILE194`, `LEU139`).
  - `2GDZ` (`NAD⁺`): **2/10** overlap (`GLY184`, `ILE190`).
  - Remaining `ALA146`/`GLN147` flank the α-helix bordering `VAL145`/`GLN148`.
- **Critical Structural Red Flags:** **(1)** **No MD validation** (`md_verdict: null`). **(2)** **Catalytic triad (`SER138`, `TYR151`, `LYS155`) is absent** from the reported contacts, whereas `SW033291` relies on H-bonding to `SER138`, `TYR151`, and `GLN148` (`PMID:34641449`) and ordered water networks (`PMID:43097690`). **(3)** 15-PGDH is a **non-metal NAD⁺-dependent SDR**; pritelivir's primary aryl sulfonamide (`-SO₂NH₂`) is frequently over-rewarded by polar docking terms yet is a **validated zinc-binding warhead** driving potent off-target carbonic anhydrase inhibition.

---

## 3. Human Oral PK, Free-Concentration Math & BBB Assessment

All primary human PK values are verified from the **FDA `HOVILPRI` label (Table 2, §12.3, Oct 2026)** and `NCT05513625`, cross-checked with `CHEMBL5108063` (`PMID:36202389`).

| PK Parameter | Verified Human Value | Notes / Source |
| :--- | :--- | :--- |
| Approved Regimen | `400 mg` Day 1 load → `100 mg PO QD` | FDA §2.1 (with/without food) |
| Oral Bioavailability (`%F`) | **`72%`** (lit. `60–73%`) | FDA Table 2; `PMID:36202389` |
| `Tmax` / Food Effect | `3 h` (`2.0–4.5 h`); fed/fasted `AUC 1.16×`, `Cmax 1.33×` | High-fat meal; minimal impact |
| `Vd/F` / `CL/F` / `t1/2` | `64.1 L` (`37.3%` CV) / `1.08 L/h` (`33.4%` CV) / **`60 h`** | ~5× accumulation; SS Day 2 w/ load |
| Protein Binding (`fu`) | **`97.3%`** (**`fu = 0.027`**) | Rat `0.012`, monkey `0.0075` (`CHEMBL5108063`) |
| Blood-to-Plasma (`B/P`) | **`1.86`** (whole-blood `Cmax ≈ 21.35 µM`) | RBC CA I/II sequestration |
| First-Pass / Metabolism | **Non-enzymatic hydrolysis** → `AIC090015` (`26.3%`), `AIC090105` (`14.4%`) | Zero CYP first-pass liability |
| Excretion (`¹⁴C` mass bal.) | Urine `76.4%` (`0.6%` parent); feces `15.5%` (`6.0%` parent) | `AUC` check: `100/1.08 = 92.6` vs `91.8 µg·h/mL` |
| SS `100 mg QD` `AUC0-24` | `91.8 µg·h/mL` (`49.0%` CV) | `Cavg = 3.82 µg/mL` (`9.50 µM` total) |
| SS `100 mg QD` `Cmax` | `4.62 µg/mL` (`50.7%` CV) = **`11.48 µM` total** | **`Cmax,u = 309.9 nM` (`0.310 µM`)** |
| SS `100 mg QD` `Ctrough` | `3.14 µg/mL` (`50.9%` CV) = **`7.80 µM` total** | **`Ctrough,u = 210.6 nM` (`0.211 µM`)** |
| SD `100 mg` (`NCT05513625`) | `1,102 ng/mL` (`2.74 µM` total; `Cmax,u = 73.9 nM`) | w/ esomeprazole 40 mg: `282 ng/mL` (`-76%`) |
| SS `400 mg QD` (4× TQT) | Dose-proportional `5–400 mg QD` → `~45.9 µM` total | **`Cmax,u ≈ 1,240 nM` (`1.24 µM`)** |
| BBB / CNS Penetration | P-gp/BCRP substrate; high TPSA (`106–143 Å²`) | **CSF > HSV-1 `EC50` (~26 nM)** in human HSE (`PMID:42686916`); mouse HSE survival (`PMID:29113740`). Healthy intact-BBB `Kp,uu` unknown. |

**Free-Concentration Math (`Cmax,u = 310 nM`) vs. Hypothetical 15-PGDH Potency (`occ = Cmax,u / (Cmax,u + Ki)`):**
- If `15-PGDH IC50/Ki = 65 nM` (idealized docking): `Cmax,u/IC50 = 4.77×` → `82.7%` inhibition.
- If `100 nM`: `3.10×` → `75.6%`; `300 nM`: `1.03×` → `50.8%`; `1,000 nM`: `0.31×` → `23.7%`; `3,000 nM`: `0.10×` → `9.4%`; `10,000 nM`: `0.03×` → `3.0%`.
- **Verdict on PK Realism:** Oral absorption is **strong**—no phytosome, liposomal, or sublingual formulation is needed. However, because `Cmax,u = 310 nM` is fixed at the approved `100 mg QD` dose, **true 15-PGDH potency must be ≤300 nM** (ideally ≤50 nM to out-select hCA II) for meaningful in vivo target engagement without severe off-target exposure. Note also `1.6×` higher exposure in severe renal impairment (`eGFR 15–29 mL/min`); no adjustment needed in mild–moderate renal or Child-Pugh B hepatic impairment.

---

## 4. Pharmacology, Off-Target Selectivity & Discrepancy Reconciliation

| Target (`ChEMBL ID`) | Potency | `Cmax,u` (`310 nM`) / Pot. | Occ. @ `Cmax,u` / `Ctrough,u` | Source |
| :--- | :--- | :--- | :--- | :--- |
| HSV pUL5-pUL52 (primary) | `IC50 = 30 nM` (clinical `EC50` `24–26 nM`) | `10.3×` | `91.2%` / `87.5%` | FDA §12.4 (`CHEMBL4630721`) |
| **Human CA II** (`CHEMBL205`) | **`Ki = 12.8 nM`** *(see note)* | **`24.2×`** | **`96.0%` / `94.3%`** | `PMID:28272885` (`CHEMBL4007464`) |
| **Human WB CA** (erythrocyte) | **`IC50 = 65.3 nM`** (rat `115`, mouse `134`) | **`4.75×`** | **`82.6%` / `76.3%`** | `PMID:28272885` |
| Human CA XII (`CHEMBL3242`) | `Ki = 77.2 nM` | `4.01×` | `80.1%` / `73.2%` | `PMID:28272885` |
| Human CA IX (`CHEMBL3594`) | `Ki = 81.0 nM` | `3.83×` | `79.3%` / `72.2%` | `PMID:28272885` |
| Human CA I (`CHEMBL261`) | `Ki = 323 nM` | `0.96×` | `49.0%` / `39.5%` | `PMID:28272885` |
| Human CA VB / VA (`3969`/`4789`) | `Ki = 389 / 474 nM` | `0.80× / 0.65×` | `44.3% / 39.5%` | `PMID:28272885` |
| **hERG** (`CHEMBL240`) | `IC50 = 160,000 nM` (`160 µM`) | `0.002×` (`516×` margin) | `0.2%` / `0.1%` | `PMID:36202389` (`CHEMBL5108063`) |
| HEK293 / RBC hemolysis | `CC50 > 20 µM`; `HC10 > 20 µM` | `<0.016×` (`>64×` margin) | — | `CHEMBL4513161` |
| HDAC6 / SARS-CoV-2 | `≤24%` inhib; `IC50 > 20 µM` | Inactive | — | `CHEMBL4808148`, `4651402` |

*Discrepancy Note:* `CHEMBL5108063` (`PMID:36202389`) lists CA II `IC50 = 2,000 nM` (unknown origin/assay), vs. `Ki = 12.8 nM` (recombinant human CA II, stopped-flow CO₂ hydration, `PMID:28272885`). The **human whole-blood `B/P = 1.86`** in the FDA label corroborates substantial in vivo erythrocyte CA binding (`IC50 = 65.3 nM`), making chronic off-target CA engagement a **major selectivity barrier**.

---

## 5. Clinical Safety, Toxicology & Drug–Drug Interactions

| Domain | Verified Evidence & Translational Impact |
| :--- | :--- |
| **Label Warnings / Boxed** | **No Boxed Warning, no Contraindications.** Only §5.1 warning: PPI/acid-reducing agent malabsorption. |
| **Clinical AEs (PRIOH-1)** | Phase 3 Part C (`N=51` vs `50` ICT; mean `27.1 d`, range `6–43 d`): ARs `22%` vs `54%`; d/c `2%` vs `20%`; only AE >5% was headache (`6%` vs `4%`). Phase 2 (`PMID:42751311`): TEAEs `60%` vs `100%` foscarnet. `NCT01658826` (`N=77`) & `NCT01047540`: `0` SAEs. |
| **Hepatic / DILI Signal** | **PRIOH-1 Part C:** **`ALT ≥2.5× ULN` in `4/51 (8%)` vs `1/50 (2%)`**; `AST ≥2.5× ULN` `3/51 (6%)` vs `2/50 (4%)`; `1` d/c for liver enzymes. Requires LFT monitoring for courses >2–4 weeks. |
| **hERG / Thorough QT** | `NCT05671029` (`N=64`, `400 mg QD`, 4× maint.): **`ΔΔQTcF = 0.8 ms`** (90% CI `−1.3 to 2.9 ms`; non-inferiority `<10 ms`, `p < 0.05`). hERG `IC50 = 160 µM` (`516×` margin). **Clean.** |
| **Historical Clinical Hold** | `NCT01658826` (2012–2013) **terminated** under FDA clinical hold triggered by concurrent nonclinical toxicity findings (`PMID:27997653`). Subsequent 39-week monkey study (`1,000 mg/kg/d`) showed no ocular or male reproductive lesions (FDA §13.1–13.2). |
| **Ocular Toxicity (Rodents)** | 26-wk rat (`250 mg/kg/d`) & 13-wk mouse (`≥500 mg/kg/d`): **lenticular opacity (cataracts)** & floaters/deposits (NOAEL AUC `28×` rat, `14×` mouse; none in monkeys at `1,000 mg/kg/d` × 39 wks). |
| **Genotox / Carcinogenesis** | Ames & mammalian/rodent micronucleus **negative**. **Carcinogenicity studies are still ongoing** (FDA §13.1)—critical gap alongside **on-target 15-PGDH/PGE₂ tumor-promotion risk** (`PMID:20168319`; colon neoplasia studies `NCT01403103`, `NCT01465113`). |
| **Reproductive / Fertility** | Reversible male rat sperm/fertility defects at `150–500 mg/kg/d` (NOAEL `50 mg/kg/d`, `6×` AUC; none in monkeys at `1,000 mg/kg/d`). CD1-IGS mice: maternal/fetal NOAEL `200 mg/kg/d` (`20×` AUC; fetus:maternal `0.2`; `PMID:42324402`); human placental transfer (`PMID:40334585`). |
| **CYP / Transporter DDI** | **Zero clinical CYP inhibition/induction** (bupropion, repaglinide, flurbiprofen, midazolam negative). **BCRP inhibitor:** rosuvastatin `AUC 1.37×` (`1.27–1.48`), `Cmax 1.67×` (`1.45–1.92`). **PPIs:** esomeprazole 40 mg cuts `AUC -59%` (`GMR 0.41`), `Cmax -76%` (`GMR 0.24`); avoid esomeprazole/rabeprazole, cap omeprazole/lansoprazole `≤20 mg`, pantoprazole `≤40 mg`. |

**Why `INTERMITTENT_PULSE_ONLY` (not `CHRONIC_DAILY_CANDIDATE`):** Chronic systemic 15-PGDH aging/sarcopenia dosing (`PMID:33303683`, `43017731`, `43176735`) is incompatible with: **(1)** predicted **`~94–96%` continuous hCA II inhibition** (metabolic acidosis, nephrolithiasis, electrolyte imbalance, ocular risk), **(2)** `4×` higher ALT `≥2.5× ULN` rate (`8% vs 2%`) observed after only ~27 days, **(3)** ongoing carcinogenicity studies compounded by PGE₂-driven epithelial neoplasia risk, and **(4)** HSV resistance emergence if misused broadly in HSV-positive adults. Conversely, pulsed dosing (1–4 weeks for acute tissue repair) is clinically plausible **if** 15-PGDH potency is verified.

---

## 6. Commercial, Generic & OTC Access

- **Status:** Brand-only **prescription (`Rx`) New Molecular Entity** (`HOVILPRI`, `NDC 68992-1600`; 16-tab and 32-tab cartons, 100 mg base). **Not OTC; no generic** (single openFDA NDA, launched Dec 2026). Specialty/high-cost antiviral restricted to immunocompromised refractory HSV.
- **Research Procurement:** CAS `348086-71-5` (`CID 491941`, 150 SIDs) carries active PubChem `Chemical Vendors` listings (`true`), enabling mg-scale biochemical/cellular validation prior to any translational work.

---

## 7. Prioritized Experimental De-Risking Plan

1. **In Silico Gate (`<1 week`):** Run explicit-solvent MD (≥200 ns, 3 replicates) in `PDB:8CVN` & `9PFM` with `NAD⁺` and conserved waters (`PMID:43097690`); confirm pose stability and whether `-SO₂NH₂` engages `SER138`/`TYR151`/`GLN148`.
2. **Biochemical Enzymology & Counter-Screen:** Measure recombinant human 15-PGDH `IC50`/`Ki` (vs. `SW033291` control) and orthogonal DSF/SPR, paired head-to-head with human CA II (`PMID:28272885`). **Go criterion:** `15-PGDH IC50 ≤ 100 nM` (`Cmax,u/IC50 ≥ 3×`); **kill** if `IC50 > 1 µM`.
3. **Cellular Engagement:** Quantify PGE₂ elevation and LDH viability in human primary myoblasts/macrophages (`0.03–10 µM`) plus pH-matched controls.
4. **Hit-to-Lead Escape Route:** If active but hCA II-dominant, replace primary `-SO₂NH₂` with non-zinc-binding isosteres (e.g., methyl sulfoximine, cf. `PMID:38642810`, or carboxamide/sulfone) to abolish CA II binding and RBC partitioning while testing intact-BBB `Kp,uu`.