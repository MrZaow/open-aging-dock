<!-- task_key=deep_red_team:maob_CHEMBL118660:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `maob_CHEMBL118660` (Round 2)

**Verdict:** **`DOWNGRADE_RISK`** (downgraded from Round 1 `PROMISING_NOVEL`; **not** a confirmed patent block, **not** ready for advancement without experimental counter-screens)

---

## 1. Executive Summary & Identity

`CHEMBL118660` (`2-chloro-N-[4-(1,2,3,4-tetrahydroquinoline-1-carbonyl)phenyl]benzamide`; InChIKey `YNDPBCATUFBWKN-UHFFFAOYSA-N`; SMILES `O=C(Nc1ccc(C(=O)N2CCCc3ccccc32)cc1)c1ccccc1Cl`; `C23H19ClN2O2`; `MW = 390.87 Da`; `ALogP = 5.19`; `TPSA = 49.41 Å²`; `HBD = 1`, `HBA = 2`, `RTB = 3`, `3 aromatic rings`, `QED = 0.67 [0.669]`, `1 Ro5 violation`; catalog CID `2981363` per prior review; PubChem REST returned HTTP 429 on retry) is **not** a novel MAO-B chemotype in a translational sense. Although its pipeline `max_tanimoto` against known **MAO-B** ligands is `0.2687`, ChEMBL similarity screening reveals it is a **classic Otsuka vaptan-series vasopressin V2R/V1aR antagonist** (`CHEMBL1129629`, Ogawa et al., *J Med Chem* 1996, 39:3547–3555, `PMID:8784453`, `DOI:10.1021/jm960133o`) sitting at **`49.2%` Tanimoto to mozavaptan (`CHEMBL420762`, Phase 4)**, **`43.7%` to conivaptan (`CHEMBL1755`, Phase 4)**, and **`40.3%` to tolvaptan (`CHEMBL344159`, Phase 4)**.

Four independent red-team findings drive the **`DOWNGRADE_RISK`** verdict:
1. **Zero target validation & docking bias risk:** 0 MAO-B (`CHEMBL2039`, `P27338`) or MAO-A (`CHEMBL1951`, `P21397`) bioactivity records exist for `CHEMBL118660` or **any of its 68 ChEMBL analogs (`>= 55%` Tanimoto)**; 0 PubMed/EuropePMC hits on the compound itself; 0 ClinicalTrials.gov records; no MD stability data (`md_verdict: null`). Its `-12.29 kcal/mol` docking score reflects a neutral, hydrophobic diaryl bis-amide (`ALogP 5.19`, `CNS MPO 3.53/6.0`) filling the MAO-B aromatic cage rather than validated pharmacology.
2. **Obligate on-scaffold vasopressin/oxytocin off-target risk — amplified in humans:** `CHEMBL118660` shows rat `V2R IC50 = 420.0 nM` (`pChEMBL = 6.38`) and `V1aR IC50 = 1,600.0 nM` (`pChEMBL = 5.80`). Close analog `CHEMBL119793` (`71.7%` Tanimoto) demonstrates a **`2.5–6.7×` rat→human potency shift** at V2R (`18.0 nM` rat → `2.68–7.2 nM` human `Ki`), a **`6.9×` shift** at V1aR (`56.0 nM` → `8.1 nM` human `Ki`), and **human oxytocin receptor (`OXTR`, `P30559`) `Ki = 30.0 nM`** (`CHEMBL2169837`, `PMID:22984902`). Extrapolated human `V2R Ki` for `CHEMBL118660` (~`63–168 nM`) overlaps unbound exposure needed for reversible MAO-B inhibition.
3. **Class-level idiosyncratic DILI / hepatotoxicity liability:** Structural neighbor **tolvaptan** (`NDA204441`, `JYNARQUE`) carries an **FDA Boxed Warning and mandatory REMS** for serious, potentially fatal acute liver failure, driven by intrahepatic accumulation (~`33×` in human hepatocytes), bile-acid transporter inhibition (`BSEP`, `NTCP`, `MRP4`), and its long-lived `CYP3A4` metabolite `DM-4103` (`PMID:26507107`, `PMID:39495155`). Unlike tolvaptan, `CHEMBL118660` also lacks a steric ortho-methyl on the central phenyl ring, leaving an unhindered `p`-amidobenzanilide vulnerable to hydrolysis/aniline liberation.
4. **Chronic-dosing mismatch & CYP3A4 DDI exposure:** Reversible MAO-B blockade requires chronic sustained occupancy (not pulse dosing), maximizing cumulative V2R aquaresis, hypernatremia/hypovolemia, CYP3A4-mediated DDI spikes (`3.5–5.4×`), and DILI risk in elderly populations.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

| Dimension | Findings / Verified Identifiers | FTO / IP Impact |
| :--- | :--- | :--- |
| **Exact compound disclosure (prior art)** | `CHEMBL118660` / `YNDPBCATUFBWKN-UHFFFAOYSA-N` is explicitly disclosed in Ogawa et al. (1996), *J Med Chem* 39:3547–3555 (`PMID:8784453`, `CHEMBL1129629`). Zero exact PubMed/EuropePMC hits for `YNDPBCATUFBWKN`, `CHEMBL118660`, or the IUPAC name. | **Public-domain prior art.** No new composition-of-matter (CoM) patent possible; only novel analogs or validated method-of-use (MoU) claims could be pursued. |
| **Foundational Otsuka vaptan patents** | `WO1991005549` (PCT/JP1990/001340), `EP0450097` / `EP0470514`, **`US5258510`** (*Benzoheterocyclic compounds*, granted Nov 2, 1993; **expired Nov 2, 2012**, no PTE for Samsca), **`US5753677`** (**expired May 19, 2015** for Samsca; **May 19, 2020** for Jynarque). | **Expired CoM family.** Core bicyclic benzoheterocycle–benzoyl–benzamide vaptan claims have lapsed into the public domain. |
| **MAO-B / Parkinson's / aging IP** | Zero indexed patent documents or EuropePMC/Google Patents hits link `2-chloro-N-[4-(1,2,3,4-tetrahydroquinoline-1-carbonyl)phenyl]benzamide` or `CHEMBL118660` to `MAO-B`, Parkinson's disease, or longevity. Recent tetrahydroquinoline MAO-B filings focus on propargyl/cyclopropyl amines or HDAC/ChE multi-target hybrids rather than neutral vaptan bis-amides. | **No active exact-compound `PATENT_BLOCK` identified.** However, formal Markush clearance in CAS SciFinder / Derwent / Orbit / PatSnap is still mandatory prior to wet-lab spend (PubChem patent xrefs unavailable due to HTTP 429). |
| **Secondary MoU / formulation caveat** | Separate downstream method-of-use or formulation patents exist for branded tolvaptan (`JYNARQUE`/`SAMSCA`) in ADPKD/hyponatremia, unrelated to `MAO-B` catalysis. | Low blocking risk for CNS/MAO-B if kept distinct from renal/aquaretic claims; avoid vaptan-indication overlap. |

**FTO Conclusion:** **`NO CONFIRMED PATENT BLOCK`** — foundational CoM patents are expired, and prior art blocks CoM exclusivity on `CHEMBL118660` itself. Any future patentable asset would require scaffold hopping away from the vaptan bis-amide core.

---

## 3. ChEMBL Close-Analog SAR & Selectivity (`>= 0.70` Tanimoto + Benchmark Context)

ChEMBL returned **14 compounds at `>= 70%` Tanimoto** (all but `CHEMBL5001203` derive from Otsuka's `CHEMBL1129629` paper; `68` total analogs at `>= 55%` Tanimoto). **Zero** analogs carry `MAO-B`, `MAO-A`, `hERG`, or `BSEP` data; the sole non-vasopressin/non-HTS target hit at `>= 55%` is `CHEMBL404311` (`55.2%`, human 11β-HSD1 `IC50 = 1,584.9 nM`, `CHEMBL1144041`), plus noisy PubChem HTS records (including 1 luciferase-active analog `CHEMBL1331739` at `57.4%`).

| ChEMBL ID | Tanimoto | Key Modification vs `CHEMBL118660` | MW / ALogP / PSA | Rat V2R IC50 (nM) | Rat V1aR IC50 (nM) | Human GPCR Data (`Ki`, nM) | Source Doc |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **`CHEMBL118660`** | **100.0%** | **6-ring THQ, `2-Cl`** | **390.87 / 5.19 / 49.41** | **420.0** | **1,600.0** | **Not tested** | `CHEMBL1129629` |
| `CHEMBL118387` | 93.6% | 7-ring THB, `2-Cl` (+1 `CH2`) | 404.90 / 5.58 / 49.41 | **29.0** (14.5×↑) | **45.0** (35.6×↑) | Not tested | `CHEMBL1129629` |
| `CHEMBL119087` | 80.8% | 6-ring THQ, `2,4-diCl` | 425.32 / 5.84 / 49.41 | 250.0 | >100,000 | Not tested | `CHEMBL1129629` |
| `CHEMBL5001203` | 76.9% | Regioisomer (*N*-benzoyl-THQ) | 390.87 / 5.19 / 49.41 | NT | NT | *P. falciparum* −15% @2µM | `CHEMBL4888484` |
| `CHEMBL331164` | 76.5% | 6-ring THQ, `2-Me` | 370.45 / 4.84 / 49.41 | 200.0 | 1,400.0 | Not tested | `CHEMBL1129629` |
| `CHEMBL119551` | 76.0% | 6-ring THQ, `4-Cl` | 390.87 / 5.19 / 49.41 | 1,900.0 | 5,100.0 | Not tested | `CHEMBL1129629` |
| `CHEMBL333139` | 73.5% | 6-ring THQ, unsub. `Ph` | 356.43 / 4.53 / 49.41 | 980.0 | 1,600.0 | Not tested | `CHEMBL1129629` |
| `CHEMBL119651` | 73.1% | 6-ring THQ, `3,5-diCl` | 425.32 / 5.84 / 49.41 | **82.0** | 9,400.0 | Not tested | `CHEMBL1129629` |
| `CHEMBL119442` | 72.2% | 6-ring THQ, `2-OMe` | 386.45 / 4.54 / 58.64 | 2,100.0 | 1,910.0 | Not tested | `CHEMBL1129629` |
| **`CHEMBL119793`** | **71.7%** | **7-ring THB, `2-Me`** | **384.48 / 5.23 / 49.41** | **18.0** | **56.0** | **hV2R `2.68–7.2`; hV1aR `8.1`; hOXTR `30.0`** | `CHEMBL1129629`, `CHEMBL2169837` |
| `CHEMBL331956` | 71.4% | 6-ring THQ, `MeCO` (truncated) | 294.35 / 3.24 / 49.41 | >100,000 | 74,000.0 | HTS inactive (EHMT2/Polι/HepG2) | `CHEMBL1129629`, `CHEMBL1201862` |
| `CHEMBL333055` | 70.9% | 6-ring THQ, `2-NO2` | 401.42 / 4.44 / 92.55 | 530.0 | 2,700.0 | Not tested | `CHEMBL1129629` |
| `CHEMBL119806` | 70.4% | 8-ring benzazocine, `2-Me` | 398.51 / 5.62 / 49.41 | **28.0** | 410.0 | Not tested | `CHEMBL1129629` |
| `CHEMBL121455` | 70.4% | 6-ring THQ, `3-Cl` | 390.87 / 5.19 / 49.41 | 200.0 | 6,400.0 | Not tested | `CHEMBL1129629` |
| `CHEMBL420762` (*mozavaptan*) | 49.2% | Phase 4; THB + `5-NMe2`, `2-Me` | 427.55 / 5.29 / 52.65 | 12.0–300 | 1,400–5,000 | hV2R `9.42–9.7`; hV1aR `195`; hOXTR `660` | `CHEMBL1129629`, `CHEMBL2169837` |
| `CHEMBL344159` (*tolvaptan*) | 40.3% | Phase 4; `7-Cl-5-OH`-THB, `2-Me` | 448.95 / 5.68 / 69.64 | — | — | hV2R `0.43–2.4`; hV1aR `32–296`; BSEP `9,990` | `CHEMBL1133519`, `CHEMBL5042479` |

**SAR & Structural Insights:**
- **Truncating the terminal aryl ring (`CHEMBL331956`)** abolishes V2R activity (`>100 µM`), proving the terminal `2-Cl`-phenyl ring docked in MAO-B is the **exact same hydrophobic anchor required for V2R orthosteric antagonism** (cf. cryo-EM V2R–tolvaptan structures, `PMID:40274867`, `PMID:41188237`) — separating MAO-B from V2R/V1aR potency will be structurally demanding.
- **Species-scaling warning:** If `CHEMBL118660` follows `CHEMBL119793`'s `2.5–6.7×` rat→human V2R shift and `6.9×` V1aR shift, expected **human `V2R Ki ≈ 63–168 nM`** and **human `V1aR Ki ≈ 232 nM`**, with secondary **OXTR (`P30559`)** liability.
- **MAO-B Structural & CNS MPO Benchmark:** Compared to human MAO-B co-crystal ligand **safinamide** (PDB `2V5Z`, 1.6 Å, `PMID:17915852`; `CHEMBL396778`, `MW 302.35`, `ALogP 2.37`, `TPSA 64.35`, `QED 0.83`, **Pfizer CNS MPO `5.25/6.0`**, Wager et al. 2010, `PMID:22778837`) and **sembragiline** (`CHEMBL3707394`, `MW 342.37`, `ALogP 2.65`, `TPSA 58.64`, `QED 0.91`, **CNS MPO `5.42/6.0`**), `CHEMBL118660` scores only **`CNS MPO 3.53/6.0`** (`cLogP 0.00`, `cLogD 0.00`, `MW 0.78`, `TPSA 1.00`, `HBD 0.75`, `pKa 1.00` — penalized by `ALogP 5.19` > 5.0; tolvaptan `2.86/6.0`, mozavaptan `3.02/6.0`). High lipophilicity risks low solubility, high plasma protein binding, nonspecific membrane partitioning, and docking-score inflation in the `TYR398/TYR435/PHE343/ILE199/CYS172` hydrophobic cage.

---

## 4. Quantitative PK, Free-Concentration (`Cmax,u`), & Safety Margin Math

**No human or rodent PK exists for `CHEMBL118660`.** We anchor free-concentration modeling against approved vaptan neighbor **tolvaptan** (`NDA204441`, `MW = 448.95`, `PPB > 98%`, `fu <= 0.02`, OpenFDA `Jynarque`) and approved reversible MAO-B inhibitor **safinamide** (`NDA207145`, `MW = 302.35`, `PPB 88–89%`, `fu = 0.11–0.12`, OpenFDA `Xadago` & EMA EPAR).

1. **Tolvaptan clinical proxy (`90 mg` Jynarque tier, regulatory summary `Cmax ≈ 590–840 ng/mL`):**
   - `Cmax,total = 1.31–1.87 µM` (`1,314–1,871 nM`); with `fu <= 0.02`: **`Cmax,u ≈ 26–37 nM`**.
   - `Cmax,u / hV2R Ki (0.43–2.4 nM) = 11–87×` (full renal V2R blockade); `Cmax,u / hV1aR Ki (32–296 nM) = 0.09–1.17×`.
   - Hepatocyte accumulation (`PMID:26507107`): ~`33×` intracellular concentration (`~500 µM` after 10 min at `15 µM` extracellular), cutting TCA biliary clearance by `43%` and raising glycochenodeoxycholic acid `2.16×`; `DM-4103` (`t1/2 ~ 180 h`) inhibits `BSEP (IC50 = 4.15 µM)`, `MRP4 (4.26 µM)`, and `NTCP (16.3 µM)` with **`Cmax/IC50 > 0.1`**.
2. **`CHEMBL118660` reversible MAO-B occupancy vs V2R liability** (target `>= 80%` reversible occupancy requires `C_u >= 4 × Ki(MAO-B)`; assumed `fu = 0.01–0.02` matching neutral `ALogP 5.19` vaptans):
   - **Optimistic hit (`Ki,MAO-B = 50 nM`):** requires `C_u >= 200 nM` (`78.2 ng/mL` free → `Cmax,total ≈ 10–20 µM`, `3,909–7,817 ng/mL`). Occupancy at **rat V2R (`420 nM`) = `32.3%`**; at **extrapolated hV2R (`63–168 nM`) = `54.3–76.2%`** → **unacceptable obligate aquaresis.**
   - **Unoptimized docking hit (`Ki,MAO-B = 500 nM`):** requires `C_u >= 2,000 nM` (`Cmax,total ≈ 100–200 µM`, `39–78 µg/mL` — infeasible orally, DILI/off-target territory). Even at `50%` MAO-B occupancy (`C_u = 500 nM`): **rat V2R = `54.3%`**, **extrapolated hV2R = `74.9–88.9%`**, **rat V1aR = `23.8%`**.
   - **Best-case potent lead (`Ki,MAO-B = 10 nM`):** requires `C_u >= 40 nM` (`15.6 ng/mL` free → `Cmax,total ≈ 2–4 µM`, `782–1,563 ng/mL`, ~`1–2×` tolvaptan 90 mg `Cmax`) → still **`19.2–39.0%` extrapolated hV2R occupancy** (`40/(40+168)` to `40/(40+62.5)`).
3. **Safinamide benchmark (`100 mg/day`):**
   - `Cmax,u ≈ 400 nM` (`0.4 µM`, EMA EPAR); `hMAO-B IC50 = 7.67–80 nM` (ChEMBL; `98–450 nM` published), `hMAO-A IC50 = 45–580 µM` (`>100–1,450×` selectivity), **`hERG IC50 >= 27 µM` (`>= 67.5×` margin vs `Cmax,u`)**, Ames/clastogenicity **negative**.

---

## 5. Structured FTO & Liability Matrix

| Liability Domain | Status / Risk Level | Verified Evidence & Class Anchor | Required De-Risking Assay / Gate |
| :--- | :---: | :--- | :--- |
| **FTO / Patents** | **Low-Mod** (No exact block) | `US5258510` (exp. 2012) & `US5753677` (exp. 2015/2020) lapsed; prior art `PMID:8784453` blocks CoM exclusivity; 0 MAO-B patents found. | Full SciFinder/Derwent Markush search; analog design for CoM IP. |
| **Primary Target (MAO-B)** | **High (Unproven)** | 0 MAO-B/MAO-A records across `CHEMBL118660` & 68 analogs (`>=55%`); docking `-12.29 kcal/mol`, no MD (`null`). | Human recombinant `MAO-B` & `MAO-A` `IC50`/`Ki` (+ detergent control & reversibility jump-dilution). |
| **V2R / V1aR / OXTR Off-Target** | **Critical** | Rat `V2R IC50=420 nM`, `V1aR=1,600 nM`; `CHEMBL119793` (`71.7%`) hits hV2R `2.68–7.2 nM`, hV1aR `8.1 nM`, hOXTR `30.0 nM`. | Human `V2R`/`V1aR`/`V1bR`/`OXTR` binding + cAMP antagonism (`>100×` selectivity required). |
| **DILI / Hepatotoxicity / BSEP** | **Critical (Class Flag)** | Tolvaptan FDA Boxed Warning + REMS; `ALT>=3×ULN` `4.4%` vs `1.0%` (TEMPO 3:4, `PMID:23121377`), `5.6%` vs `1.2%` (REPRISE, `PMID:36191725`), `3.6%` EU PASS (`PMID:39530110`); `BSEP IC50=31.6 µM` (parent) & `4.15 µM` (`DM-4103`, `PMID:26507107`); `DILIsym` notes class-specific divergence (`PMID:31909447`). | `BSEP`/`NTCP`/`MRP4` `IC50`, human hepatocyte intracellular accumulation, GSH reactive-metabolite trapping, `HepG2` ±Glu/Gal. |
| **AMES / Genotoxicity / Anilide** | **Moderate-High (Untested)** | ChEMBL alerts: `0` (false-negative blind spot). Tolvaptan Ames/MN negative (`Samsca` label), **but** `CHEMBL118660` lacks tolvaptan's steric `2-Me` on the central `p`-amidobenzanilide (`o-Cl` slows terminal benzoyl cleavage slightly). | Bacterial Ames (±S9) on parent **plus** putative hydrolysis amine `4-(THQ-1-carbonyl)aniline`; micronucleus. |
| **hERG / QT Liability** | **Low-Mod (Untested)** | Neutral scaffold (`no basic amine`). Tolvaptan hERG clean to `2–20 µM` & negative TQT at `300 mg/day × 5d` (`~4× Cmax`, `Samsca` FDA label). High `ALogP 5.19` still warrants check. | Manual patch-clamp `hERG IC50` (gate `>= 30 × Cmax,u`), plus `Nav1.5`/`Cav1.2`. |
| **CYP3A4 DDI & PK** | **High** | Tolvaptan/mozavaptan cleared mainly by CYP3A4 (`ketoconazole +3.5× Cmax / +5.4× AUC`, `rifampin -85%`; `Jynarque` label); `ALogP 5.19`, `CNS MPO 3.53/6.0`, high `PPB` expected (`>98%`). | Human/rat microsome `CLint`, CYP3A4/2C9/2D6 inhibition + TDI, `fu,p`, `fu,b`, MDCK-MDR1 P-gp efflux ratio. |
| **Assay Interference / Regimen** | **Moderate** | 0 PAINS flags; high aggregation/low aqueous solubility risk (`ALogP 5.19`, neutral); 1 distant analog (`CHEMBL1331739`, `57.4%`) luciferase-active. Chronic dosing required (pulse regimen invalid for reversible MAO-B). | Kinetic solubility (pH 7.4), DLS/CMC aggregation check, orthogonal HPLC/LC-MS MAO-B readout. |

---

## 6. Red-Team Decision & Go/No-Go Criteria

**Final Verdict: `DOWNGRADE_RISK`.** Do **not** advance `CHEMBL118660` directly toward aging or translational models. If pursued strictly as an exploratory virtual-screening hit, execute a cheap, gated **Tier-1 Kill-Switch Panel** before any medicinal chemistry: (1) orthogonal LC-MS human `MAO-B` & `MAO-A` `IC50` with `0.01%` Triton X-100 (`Go: hMAO-B IC50 <= 100 nM`, `MAO-A/B >= 100×`), (2) human `V2R`/`V1aR`/`OXTR` counter-screen (`Go: hV2R/hMAO-B >= 100×` — expected **fail**), (3) `kinetic solubility` + `Ames ±S9` + `GSH trapping` + `BSEP IC50`, and (4) `hERG` patch-clamp + `MD` stability run on PDB `2V5Z`. Absent `>= 100×` human V2R separation and reduced lipophilicity (`ALogP <= 3.5`, `CNS MPO >= 4.5`), terminate in favor of proven CNS-optimized reversible MAO-B scaffolds (e.g., safinamide/sembragiline analogs).

---

## 7. Key Verified References

- **ChEMBL:** `CHEMBL118660`, `CHEMBL118387`, `CHEMBL119793`, `CHEMBL119651`, `CHEMBL119087`, `CHEMBL331164`, `CHEMBL119806`, `CHEMBL121455`, `CHEMBL331956`, `CHEMBL420762` (mozavaptan), `CHEMBL344159` (tolvaptan), `CHEMBL1755` (conivaptan), `CHEMBL396778` (safinamide), `CHEMBL3707394` (sembragiline), `CHEMBL2039` (MAO-B), `CHEMBL1951` (MAO-A), `CHEMBL3766` (rat V2R), `CHEMBL2868` (rat V1aR), `CHEMBL1129629`, `CHEMBL2169837`.
- **UniProt / PDB:** `P27338` (`MAOB`), `P21397` (`MAOA`), `P30518` (`AVPR2`), `P37288` (`AVPR1A`), `P30559` (`OXTR`); PDB `2V5Z` (1.6 Å), `2BYB` (2.2 Å), `2V61` (1.7 Å).
- **PubMed / Regulatory:** `PMID:8784453` (`DOI:10.1021/jm960133o`), `PMID:22984902` (`DOI:10.1021/jm3006146`), `PMID:17915852` (`DOI:10.1021/jm070677y`), `PMID:22778837` (`DOI:10.1021/cn100008c`), `PMID:23121377` (`DOI:10.1056/nejmoa1205511`), `PMID:26507107` (`DOI:10.1093/toxsci/kfv231`), `PMID:31909447` (`DOI:10.1007/s11095-019-2726-0`), `PMID:33742787` (`DOI:10.1111/cts.13017`), `PMID:36191725` (`DOI:10.1053/j.ajkd.2022.08.012`), `PMID:39530110` (`DOI:10.1093/ckj/sfae324`), `PMID:39495155` (`DOI:10.1093/toxsci/kfae142`), `PMID:40274867` (`DOI:10.1038/s41467-025-59114-5`), `PMID:41188237` (`DOI:10.1038/s41467-025-64735-x`); Watkins et al., *Drug Safety* 2015;38(11):1103–1113 (web search); OpenFDA `JYNARQUE` (`NDA204441`), `SAMSCA`, `XADAGO` (`NDA207145`); EMA EPAR (safinamide).
- **Patents:** `US5258510` (expired Nov 2012), `US5753677` (expired May 2015/2020), `WO1991005549`, `EP0450097`, `EP0470514`.