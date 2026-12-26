<!-- task_key=deep_red_team:15pgdh_CHEMBL14342:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL14342` (Round 2)

**Verdict: `DOWNGRADE_RISK`** (downgraded from Round 1 `PROMISING_NOVEL`)  
**Target:** Human 15-hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, `UniProt:P15428`)  
**Candidate:** `CHEMBL14342` | Formula: `C20H16O5S` | MW: `368.41` | `ALogP: 4.08` | `PSA: 68.90 Å²` | `QED: 0.70` | `HBD/HBA: 1/6` | `RTB: 4` | `Ro5: 0` | `InChIKey: GGCDFMJEDCGRMB-UHFFFAOYSA-N`  
**ChEMBL Stored SMILES (minor tautomer):** `O=c1cc(-c2ccccc2)oc(O)c1SCc1ccc2c(c1)OCCO2` *(2-hydroxy-4-pyrone)*  
**Canonical Dominant Tautomer (Vara Prasad 1996):** `O=c1oc(-c2ccccc2)cc(O)c1SCc1ccc2c(c1)OCCO2` *(4-hydroxy-6-phenyl-3-[(2,3-dihydro-1,4-benzodioxin-6-ylmethyl)thio]-2H-pyran-2-one)*  
**Computational Metrics (Unconfirmed In Vitro):** Consensus docking `-10.306 kcal/mol`; MD `STABLE_BINDER`, RMSD `1.896 Å`, interaction `-32.12 kcal/mol`; Max Tanimoto vs known 15-PGDH actives `0.2568`.

---

## 1. Executive Summary

`CHEMBL14342` is **not** a clean, novel, translatable aging lead. Multi-database red-teaming exposes five converging risk layers missed in Round 1:

1. **Commercial IP & FTO Encumbrance:** `CHEMBL14342` is **1996 public-domain prior art** (Parke-Davis/Warner-Lambert; expired patent families), yielding **zero composition-of-matter (CoM) exclusivity** as a repurposing/catalog NCE. Simultaneously, **active Stanford University method-of-use (MoU) patents** (`EP3423067B1`, `WO2020252146A1`, `US11690837`) create severe FTO encroachment risk for 15-PGDH inhibition in aged muscle/tissue rejuvenation.
2. **Tautomer, Ionization & Structural-Docking Blind Spot:** ChEMBL stores the minor **2-hydroxy-4-pyrone** tautomer, whereas **4-hydroxy-2-pyrones** dominate in solution and behave as vinylogous acids (`pKa ≈ 4.5–5.5`, **98.8–99.9% anionic at pH 7.4**). Furthermore, the docked contact list (`ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`) omits the canonical SDR catalytic triad (`SER138`, `TYR151`, `LYS155`).
3. **Hidden Close-Analog Off-Target & Frequent-Hitter Risk:** A ChEMBL similarity query using the stored tautomer misses **75 records** stored as `4-hydroxy-2-pyrones`. The direct regioisomer `CHEMBL14578` (Tanimoto `0.796`) is **4.3× more potent on HIV-1 PR (`IC50 = 790 nM`)** than `CHEMBL14342` (`3,420 nM`), and the same `CHEMBL1149949` series hits `IC50 = 34 nM`. Worse, a fused 3-thio-pyrone analog (`CHEMBL1492922`) is flagged **Active in 15-PGDH qHTS (`CHEMBL1614038` / PubChem AID 894, `7.94 µM`)** alongside **33 distinct targets**—a textbook screening-interference/promiscuity warning.
4. **Class-Specific Safety Alerts (Zero Experimental Data):** 3-Aralkyl-4-hydroxy-2-pyrones are validated **warfarin-like VKORC1 anticoagulants** (`PMID:6661006`); the sole FDA-approved dihydropyrone HIV-1 PR drug, **tipranavir** (`CHEMBL222559`), carries a **Boxed Warning for fatal hepatotoxicity/DILI**; and `CHEMBL14342` contains two metabolic soft spots (benzylic thioether + 1,4-benzodioxane).
5. **High Bar vs Clinical Benchmarks & On-Target Oncology Risk:** Zero biochemical `IC50`/`Ki`, ADMET, or PK data exist for `CHEMBL14342`, while `SW033291` (`Ki = 0.1 nM`) and next-gen scaffolds (`IC50 = 0.05–0.30 nM`) plus Phase 2-ready `MF-300` (`NCT07921420`) set a sub-nanomolar potency bar. Chronic systemic 15-PGDH inhibition also carries **on-target colorectal tumor-promotion risk** (`PMID:15574495`, `PMID:16880406`).

---

## 2. FTO, Patent Landscape & Prior-Art Audit

*Note: Exact claim-scope freedom requires formal patent-counsel claim charting; status below reflects public Google Patents/Justia/ChEMBL disclosures as of Dec 2026.*

| Patent / Publication | Assignee / Source | Scope & Chemotype | Legal / FTO Status | Risk to `CHEMBL14342` |
| :--- | :--- | :--- | :--- | :--- |
| **`DOI:10.1016/0960-894X(96)00185-0`** (`CHEMBL1149949`, 1996) | Vara Prasad et al. (Parke-Davis) | Discloses exact `CHEMBL14342` (3-S-benzyl-4-hydroxy-6-phenyl-2H-pyran-2-ones) | Public domain prior art (30 yrs old) | **Kills CoM patentability** (no NCE IP without redesign) |
| **`US5808062`** (filed 1994-10-12, issued 1998-09-15); **`US5840751`** | Warner-Lambert / Parke-Davis | Pyrone & 5,6-dihydropyrone HIV-1 PR inhibitors & antiviral uses | **Expired** (~2014–2015 standard 20-yr term) | Low active block; confirms prior art |
| **`WO1995030670`** / **`US5852195`**; **`EP1203770B1`** | Pharmacia & Upjohn | Pyran-2-ones / dihydropyran-2-ones (HIV-1 PR / tipranavir family; hyperplasia) | **Expired** prior-art families | Low active block; confirms class origin |
| **`EP3423067B1`**, **`WO2020252146A1`**, **`US11690837`** | Stanford University (Helen Blau) | **MoU:** Inhibiting 15-PGDH to rejuvenate aged tissue / muscle regeneration / sarcopenia | **Active** granted/pending MoU family | **HIGH FTO RISK** (MoU may sweep any 15-PGDH inhibitor for aging/muscle!) |
| **`US9790233B2`**, **`US9789116B2`**, **`US10301320B2`**, **`US10869871B2`** | Case Western / UKRF / UT System | Thienopyridine / SDR modulators (`SW033291` family, `CHEMBL4061483`) | **Active** CoM + MoU | Low CoM overlap (Tanimoto `0.257`); review broad SDR MoU claims |
| **`US11345702B1`**, **`WO2023/009618`**, **`WO2023/009642`** | Myoforte Therapeutics / Epirium Bio | Bicyclic / pyrrolo[2,3-*b*]pyridine PGDH inhibitors (`MF-300` portfolio) | **Active** CoM + MoU (incl. intermittent dosing) | Low CoM overlap; verify MoU dosing-claim overlap |
| **`WO2024254599A1`** | Nimbus Discovery, Inc. | Novel HPGD inhibitors (wounds, bone, alopecia) | **Active** pending PCT | Low CoM overlap; competitive landscape |

**Bottom-Line IP Assessment:** Not a `PATENT_BLOCK` on the chemical matter itself (since `CHEMBL14342` is expired 1996 prior art), **but commercially uninvestable as-is** (zero CoM protection) and **exposed to Stanford's active MoU estate** for sarcopenia/tissue rejuvenation unless pivoted to a new chemotype and/or distinct non-encumbered indication.

---

## 3. Structural Chemistry, Tautomer Audit & Close-Analog SAR (`ChEMBL`)

### 3.1 Tautomer & Ionization Artifact Check
- ChEMBL stores `CHEMBL14342` as the **2-hydroxy-4-pyrone** tautomer (`InChIKey: GGCDFMJEDCGRMB-UHFFFAOYSA-N`), which shows only **74.51% Tanimoto similarity** to its own canonical **4-hydroxy-2H-pyran-2-one** tautomer in ChEMBL's fingerprint index.
- Substructure audit exposes this database split directly:
  - `O=c1ccoc(O)c1S` (`2-hydroxy-4-pyrone` 3-thio): **17 molecules** (34 activities, 13 targets)
  - `O=c1occc(O)c1S` (`4-hydroxy-2-pyrone` 3-thio): **75 molecules** (446 activities, **113 targets**)
  - `SCc1ccc2c(c1)OCCO2` (`1,4-benzodioxan-CH2-S-`): **28 molecules** (437 activities, **80 targets**)
- **Physiological Ionization (pH 7.4):** Because 4-hydroxy-2-pyrones are cyclic vinylogous acids (`pKa ≈ 4.5–5.5`), Henderson–Hasselbalch gives:
  - At `pKa = 4.5`: `[A⁻]/[HA] = 10^(7.4−4.5) = 794:1` (**99.9% anionic**)
  - At `pKa = 5.0`: `[A⁻]/[HA] = 10^(7.4−5.0) = 251:1` (**99.6% anionic**)
  - At `pKa = 5.5`: `[A⁻]/[HA] = 10^(7.4−5.5) = 79.4:1` (**98.8% anionic**)
- **Red-Team Action:** The docking (`-10.306 kcal/mol`) and MD (`-32.12 kcal/mol`) pose **must be re-run using both the canonical `4-hydroxy-2-pyrone` tautomer and its delocalized enolate anion** against newer holo structures (`8CVN` `2.4 Å`, `9PFL` `1.65 Å`, `9PFM` `1.88 Å`, `12YV` `1.9 Å`), not just `2GDZ` (`1.65 Å`, apo+`NAD+`). Note `SER138`, `TYR151`, and `LYS155` are absent from the reported contact residues.

### 3.2 Close Analogs (`≥0.55` Tanimoto), Series Potency & qHTS Promiscuity

| Compound ID | Relationship / Tanimoto | Target (ChEMBL ID) | Bioactivity (`nM`) | Key Liability / Flag |
| :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL14342`** | Parent (`100%`) | HIV-1 PR (`CHEMBL243`) | `IC50 = 3,420` (`pChEMBL 5.47`) | Only 1 public record; `0` 15-PGDH/ADMET data |
| **`CHEMBL14578`** | Regioisomer (`79.59%`, Ph ↔ benzodioxan) | HIV-1 PR (`CHEMBL243`) | `IC50 = 790` (`pChEMBL 6.10`) | **4.3× more potent** off-target HIV-1 PR! |
| **`CHEMBL14930`** | Des-dioxan (`69.57%`) | HIV-1 PR (`CHEMBL243`) | `IC50 = 1,700` (`pChEMBL 5.77`) | `2.0×` more potent HIV-1 PR |
| **`CHEMBL277060`** | 1,3-Benzodioxole (`69.23%`) | HIV-1 PR (`CHEMBL243`) | `IC50 = 490` (`pChEMBL 6.31`) | `7.0×` more potent + methylenedioxy CYP MBI risk |
| **`CHEMBL14692`** | *p*-OH (`62.00%`) | HIV-1 PR (`CHEMBL243`) | `IC50 = 690` (`pChEMBL 6.16`) | `5.0×` more potent HIV-1 PR |
| **`CHEMBL14759`** | *m*-Cl (`57.41%`) | HIV-1 PR (`CHEMBL243`) | `IC50 = 690` (`pChEMBL 6.16`) | `5.0×` more potent HIV-1 PR |
| **`CHEMBL276097`** | Same `CHEMBL1149949` series (37 cpds) | HIV-1 PR (`CHEMBL243`) | **`IC50 = 34`** (`pChEMBL 7.47`) | Validates nM aspartyl-protease pharmacophore |
| **`CHEMBL14592`** | Same `CHEMBL1149949` series | HIV-1 PR (`CHEMBL243`) | **`IC50 = 50`** (`pChEMBL 7.30`) | Series potently hits HIV-1 PR (screen BACE1/renin/CatD) |
| **`CHEMBL1492922`** | Substructure `4-OH-2-pyrone-3-S` | **15-PGDH (`CHEMBL1293255`)** + 32 other targets | **`Potency = 7,943.3`** (Active, AID `894`) | **Extreme frequent hitter** (60 acts/33 targets: `NPSR1 22.4 nM`, `RORγ 708 nM`, `HSF1 1.5 µM`, `TrxR1 5.0 µM`) |
| **`CHEMBL1380881`** | Substructure `benzodioxan-CH2-S-` | **15-PGDH (`CHEMBL1293255`)** + 12 other targets | `Potency = 19,952.6` (Inconclusive, AID `894`) | Weak/inconclusive qHTS promiscuity |
| **`CHEMBL5612954` / `5614093`** | 3-thio-4-hydroxycoumarin (`CHEMBL5608172`) | HepG2 (`CHEMBL395`) | `IC50 = 1,780` / `3,460` | Cytotoxicity caveat (different Cl-Ph heterocycle tail; `PMID:38889607`) |

*Assay-Interference Verdict:* Although ChEMBL flags **0 PAINS** alerts for `CHEMBL14342`, the `3-thio-4-hydroxy-2-pyrone` chemotype shows classic **qHTS promiscuity** in `CHEMBL1614038` (PubChem AID `894` NADH-coupled/fluorescence readout). **Mandatory orthogonal confirmation** (SPR/ITC + LC-MS `15-keto-PGE2` turnover + detergent `0.01% Triton X-100` counter-screen) is required to rule out aggregation, redox cycling, metal chelation, or fluorescence quenching.

---

## 4. Quantitative Free-Concentration (`Cmax,u`), PK & Clinical Benchmark Audit

No clinical trials (`0` for `CHEMBL14342` or `SW033291`) and **no PK/PPB/dose data** exist for `CHEMBL14342`. We benchmark against (a) verified 15-PGDH probes/clinical candidates and (b) closely related Parke-Davis 4-hydroxy-5,6-dihydropyrones (`CHEMBL38268` in `PMID:10386921`; `CHEMBL75363` in `PMID:11428926`).

| Compound / Scenario | 15-PGDH Potency | `Cmax,total` | `PPB` (`fu`) | **`Cmax,u`** | `Cmax,u / IC50` (or `Ki`) | `T1/2` / Dose Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`SW033291` (`CHEMBL4061483`)** | `Ki = 0.1 nM` / `IC50 = 2.2 nM` | `1,500 nM` (mouse) | `99.98%` (`0.0002`) | **`0.30 nM`** | `3.0× Ki` / `0.14× IC50` | Liver `T1/2 = 1.38 hr`; `Sol = 0.3 µg/mL`; slow-off drives PD (`PMID:26068857`, `PMID:28398755`) |
| **Next-gen bicyclics (`CHEMBL6115043`)** | `IC50 = 0.05–0.30 nM` | N/R | N/R | — | — | Benchmark potency (`PMID:40104792`; e.g., `CHEMBL6170291`, `CHEMBL6151495`) |
| **`MF-300` (Epirium Bio)** | Disclosed oral inhibitor | N/R | N/R | — | — | Phase 1 `NCT07613684` (75–800 mg SAD / 75–200 mg MAD, `t1/2 = 12.2–15.9 h`, ↓PGE-MUM); Phase 2b `NCT07921420` (75/200 mg QD × 24 wk) |
| **`CHEMBL14342` (Model A: High-dose analog PK, 99% PPB)** | *Unknown* (if `1 µM` / `0.1 µM`) | `21,000 nM` *(ref: `CHEMBL38268`)* | `~99.0%` (`0.01`, warfarin-like) | **`210 nM`** | `0.21×` (`1 µM`) / `2.1×` (`0.1 µM`) | Peak-to-trough `~14×` over 8 h (`~52×`/12 h) at `T1/2 = 2.1 h`! Off-target HIV-1 PR margin: `16.3×` (`3.8×` vs `CHEMBL14578`) |
| **`CHEMBL14342` (Model B: High-dose analog PK, 99.9% PPB)** | *Unknown* (if `1 µM` / `0.1 µM`) | `21,000 nM` | `~99.9%` (`0.001`) | **`21 nM`** | `0.02×` (`1 µM`) / `0.21×` (`0.1 µM`) | Sub-therapeutic unless `Ki/IC50 ≤ 1–10 nM` |
| **`CHEMBL14342` (Model C: Target human PK, 1–2 µM)** | *Unknown* | `1,000–2,000 nM` | `99.0–99.9%` (`0.01–0.001`) | **`1–20 nM`** | Requires **`IC50 ≤ 1–10 nM`** | Anything weaker than ~`10 nM` fails `Cmax,u ≥ IC50` at viable oral doses |

*Analog PK refs:* `CHEMBL38268` (mouse 25 mg/kg: `Cmax = 21,000 nM`, `T1/2 = 2.1 h`, `F = 59.2%`, `AUC = 21,049.7 ng·h/mL`, `CHEMBL1132164`); `CHEMBL75363` (`Cmax = 23,000 nM`, `T1/2 = 2.2 h`, `CHEMBL1134529`). *Note:* `ALogP 4.08` + acidic enolate strongly predicts high serum albumin binding (`fu ≤ 0.01`) and potential **drug displacement interactions** with warfarin/NSAIDs.

---

## 5. Liability, Toxicity & Translational Safety Matrix

| Liability Domain | Status for `CHEMBL14342` | Mechanistic / Class Evidence | Required Counter-Screen / Mitigation |
| :--- | :--- | :--- | :--- |
| **VKORC1 / Anticoagulation** | **UNTESTED (HIGH ALERT)** | **3-Aralkyl-4-hydroxy-2-pyrones are proven VKAs (`PMID:6661006`)**; near-matched descriptors to **warfarin** (`CHEMBL1464`: MW `308`, ALogP `3.61`, PSA `67.5 Å²`) | Human `VKORC1` biochemical assay (`IC50 > 10 µM` gate) + albumin displacement |
| **Hepatotoxicity / DILI** | **UNTESTED (HIGH ALERT)** | **Tipranavir (`CHEMBL222559`) FDA Boxed Warning** for fatal hepatitis/decompensation (`PMID:9719600`; note far higher MW `602.7`, ALogP `7.33`) | Primary human hepatocytes (ATP/ALT), `BSEP` inhibition, HLM + **GSH/KCN trapping** |
| **Metabolic Soft Spots / MBI** | **UNTESTED (MOD–HIGH)** | (1) Benzylic `-S-CH2-Ar`: **S-oxidation** (sulfoxide/sulfone) & **C–S cleavage** → free thiol; (2) **1,4-benzodioxane** (lower carbene-MBI risk than 1,3-benzodioxole `CHEMBL277060`, but still risks **catechol → *o*-quinone**) | HLM/RLM clearance + MetID (check active sulfoxide!) + **CYP1A2/2C9/2C19/2D6/3A4 IC50 & TDI** |
| **AMES / Genotoxicity** | **UNTESTED (LOW–MOD)** | No classic direct-DNA alerts (nitro, epoxide, aromatic amine), though quinone/thiol bioactivation requires experimental exclusion | Mini-AMES (±S9, TA98/TA100/TA1535/TA1537) + in vitro micronucleus |
| **hERG / QT Prolongation** | **UNTESTED (MOD)** | Acidic `pKa ≈ 4.5–5.5` lowers basic-amine hERG affinity, **but `ALogP 4.08` + 3 aryl rings** warrants caution | Automated patch-clamp **hERG (`IC50 > 30 µM` gate)**, Nav1.5, Cav1.2 |
| **Off-Target Proteases** | **CONFIRMED CLASS LIABILITY** | `CHEMBL14342` HIV-1 PR `3.42 µM`; regioisomer `CHEMBL14578` `0.79 µM`; series `34 nM` | Aspartyl-protease panel (`BACE1`, `renin`, `CatD/E`) + `11β-HSD1`/`17β-HSD` SDR panel |
| **On-Target Cancer Risk** | **TARGET-WIDE HAZARD** | `15-PGDH` is a validated **colon tumor suppressor** (`PMID:15574495`, `PMID:16880406`); chronic `PGE2` elevation risks polyp/tumor progression in elderly | **Favor pulsed/intermittent or local/topical dosing** over lifelong chronic systemic exposure (mirrors `MF-300` 24-wk Ph2b `NCT07921420`) |

---

## 6. Recommended Decision-Gate Roadmap

Do **not** advance `CHEMBL14342` into in vivo studies until this low-cost experimental gate passes:
1. **Re-dock / MD re-score** the canonical `4-hydroxy-2-pyrone` tautomer **and** enolate anion in holo 15-PGDH (`8CVN`, `9PFL`, `9PFM`, `12YV`).
2. **Orthogonal target validation:** Enzymatic LC-MS `15-keto-PGE2` assay (±`0.01% Triton X-100`) + SPR/ITC. **Hard Kill Gate:** `IC50 > 1 µM` (or detergent-sensitive / non-stoichiometric).
3. **Selectivity & safety triage (only if `IC50 ≤ 100 nM`):** `VKORC1`, `CYP2C9`/`3A4` (±TDI), `hERG`, `BACE1`/CatD, `HLM` MetID + GSH trapping, Mini-AMES, and **PPB (`fu`)**.
4. **IP Pivot:** Even if biochemically active, **scaffold-hop away from the 1996 3-benzylthio-4-hydroxy-2-pyrone prior art** (and clear Stanford's MoU claims with patent counsel) to gain CoM exclusivity, eliminate the benzylic thioether soft spot, and improve `VKORC1`/`DILI` safety margins.

### Key Verified References
- `CHEMBL1149949` / `DOI:10.1016/0960-894X(96)00185-0` (Vara Prasad et al., *BMCL* 1996); `PMID:8630044` (Vara Prasad et al., *BBRC* 1996)
- `PMID:26068857` (`10.1126/science.aaa2340`, Zhang et al., *Science* 2015 — SW033291)
- `PMID:28398755` (`CHEMBL4049436`, Antczak et al., *JMC* 2017); `PMID:36322935` (`CHEMBL5214995`, Hu et al., *JMC* 2022); `PMID:40104792` (`CHEMBL6115043`, Rong & Liang, *ACS MCL* 2025)
- `PMID:33303683` (`10.1126/science.abc8059`, Palla et al., *Science* 2021 — aged muscle); `PMID:42228536` (`PNAS` 2026); `PMID:43176735` (*Molecules* 2026)
- `PMID:15574495` (Yan et al., *PNAS* 2004) & `PMID:16880406` (Myung et al., *PNAS* 2006 — tumor suppressor)
- `PMID:6661006` (Rehse & Schinkel, *Arch Pharm* 1983 — 3-aralkyl-4-hydroxy-2-pyrone anticoagulants); `PMID:9719600` (Turner et al., *JMC* 1998 — tipranavir); `PMID:38889607` (`CHEMBL5608172`)
- `PMID:10386921` (`CHEMBL1132164`, *BMCL* 1999) & `PMID:11428926` (`CHEMBL1134529`, *JMC* 2001 — dihydropyrone PK)
- ClinicalTrials.gov: `NCT07613684`, `NCT07921420` (`MF-300`, Epirium Bio); PDBs (`P15428`): `2GDZ`, `8CVN`, `8CWL`, `8FD8`, `9PFL`, `9PFM`, `12YV`.