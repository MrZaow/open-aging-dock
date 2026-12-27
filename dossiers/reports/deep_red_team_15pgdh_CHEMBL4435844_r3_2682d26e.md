<!-- task_key=deep_red_team:15pgdh_CHEMBL4435844:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `CHEMBL4435844` vs 15-PGDH (`CHEMBL1293255`)

**Verdict: `DOWNGRADE_RISK`** *(downgraded from Round 2 `PROMISING_NOVEL`; NOT `PATENT_BLOCK`)*  
**Task:** `deep_red_team:15pgdh_CHEMBL4435844:r3` | **Candidate:** `CHEMBL4435844` (`CID 155511477`, `BDBM50506881`)  
**Chemical Name:** 7-[2-(3,4-dihydro-1H-isoquinolin-2-yl)ethoxy]-3,4-dimethylchromen-2-one (`3a` in `PMID:30384046`)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH / *HPGD*, UniProt `P15428`, `CHEMBL1293255`, PDB `2GDZ` 1.65 Å)

---

## 1. Executive Summary & Prior-Verdict Reversal

Prior review rated `CHEMBL4435844` `PROMISING_NOVEL` based on its PAINS-free status, MD stability (`RMSD 1.692 Å`, `-10.518 kcal/mol`, `-37.23 kcal/mol` interaction energy), novelty (`max_tanimoto = 0.2667` vs 15-PGDH ligands), `QED = 0.67`, `0` Ro5 violations, and "only weak 15 µM ABCB1 activity." **Multi-source API interrogation overturns that benign risk profile on four independent grounds:**

1. **Missed Close-Analog Polypharmacology (`88.5–90.2%` Tanimoto):** Direct `+1 CH2` (`CHEMBL4522235`, `90.2%`) and `+2 CH2` (`CHEMBL4562275`, `88.5%`) HCl-salt homologs inhibit **hMAO-B (`IC50 = 298–612 nM`)**, **eeAChE (`1,150–1,220 nM`)**, **eqBChE (`950–2,610 nM`)**, and **hMAO-A (`2,240–2,680 nM`)** (`PMID:27347731`). Homologs at `76.8–90.2%` Tanimoto jump **5.6× to 39×** in ABCB1 potency (`0.38–2.7 µM`; `PMID:30384046`).
2. **Zero Experimental 15-PGDH Proof + High Optical Artifact Risk:** Neither `CHEMBL4435844` nor any `≥70%` analog has measured 15-PGDH activity. Crucially, the two 7-alkoxycoumarins deposited against `CHEMBL1293255` (`CHEMBL1306926`, `3.98 µM`; `CHEMBL492115`, `15.85 µM`) were flagged **`Inconclusive`** in PubChem `AID 894`, which measures **NADH fluorescence at `360 nm ex / 450 nm em`**—directly overlapping the UV-blue fluorescence of 7-alkoxycoumarins (`PMID:32630278`).
3. **Unprofiled hERG / Reactive-Metabolite / DILI / P-gp DDI Liabilities:** Zero hERG (`CHEMBL240`), CYP, AMES, or DILI data exist for `CHEMBL4435844` or any `≥50%` analog in ChEMBL, despite a textbook **hERG pharmacophore**, **THIQ iminium-ion bioactivation risk**, **coumarin-lactone/O-dealkylation liabilities**, and an **FDA P-gp gut-DDI ratio `[I_gut]/IC50 = 38.2` at a 50 mg oral dose** (threshold `≥10`).
4. **Target-Level Chronic-Dosing Risk:** 15-PGDH is a validated **colon/GI tumor suppressor** (`PMID:15574495`, `PMID:16880406`) with **0** interventional small-molecule 15-PGDH inhibitor trials on ClinicalTrials.gov.

**Patent Conclusion:** No exact compound patents were found in PubChem (`404` on `CID 155511477`; `0` on five closest analogs), so this is **not** a `PATENT_BLOCK`. However, `PMID:30384046` (2019) **anticipates composition-of-matter novelty** (leaving method-of-use/novel-analog IP only), and full-text Markush claim clearance was blocked by `search_web` HTTP 429.

---

## 2. Physicochemical Profile & Structural Binding Audit

| Parameter | `CHEMBL4435844` (Candidate) | `SW033291` (`CHEMBL4061483`, Ref.) | Source / Implication |
| :--- | :--- | :--- | :--- |
| Formula / MW | `C22H23NO3` / `349.43 Da` | `C21H20N2OS3` / `412.61 Da` | ChEMBL (`PubChem: 349.4 / 412.6`) |
| `ALogP` / `XLogP` | `3.85` / `3.7` | `6.18` / `5.7` | High lipophilicity for basic amine |
| `TPSA` (Å²) | `42.68` (ChEMBL) / `38.8` (PubChem) | `61.97` (ChEMBL) / `132` (PubChem†) | Low TPSA favors BBB & CNS off-targets |
| `HBD` / `HBA` / `RotB` | `0` / `4` / `4` | `1` / `5` / `6` | **`HBD = 0` lacks polar donor anchor** |
| Arom. Rings / Heavy Atoms | `3` / `26` | `4` / `27` | Flat coumarin + THIQ phenyl = hERG risk |
| `QED` / Ro5 Viol. / `NP-likeness` | `0.67` (`0.6712`) / `0` / `-0.73` | `0.38` / `1` / `-1.19` | Better physchem than SW033291, unproven potency |
| `InChIKey` | `HQTNGNNCVJXQRC-UHFFFAOYSA-N` | `LCYAYKSMOVLVRL-UHFFFAOYSA-N` | Exact identifiers verified |
| Experimental 15-PGDH | **None (`0` records)** | `Ki = 0.1 nM`, `IC50 = 2.2 nM` (rac) / `1.5 nM`‡ | `CHEMBL4049436` (`PMID:28398755`) |

*†PubChem TPSA counts divalent sulfur (`S`); ChEMBL RDKit excludes it. ‡Active enantiomer `CHEMBL4091103` `IC50 = 1.5 nM` vs `CHEMBL4070142` `IC50 = 450 nM` (`CHEMBL4049436`, `CHEMBL5726493`, `CHEMBL5728183`).*

**Binding-Site Audit vs UniProt `P15428` (PDB `2GDZ`, 1.65 Å):** `CHEMBL4435844` contacts `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`. In `P15428`, **`GLN148` is an annotated substrate-binding residue** (mutagenesis abolishes activity and weakens NAD+/PGE2 affinity), and `GLY184` flanks the NAD+ binding segment `186–188`. However, the contact list **omits all three canonical SDR catalytic residues**—`SER138` (substrate binding), proton acceptor **`TYR151`** (active site), and `LYS155` (NAD+ binding)—contrasting with ML/docking-prioritized 15-PGDH chemotypes engaging `Ser138/Tyr151/Lys155` (`PMID:42654074`) and potent polar anchors in `CHEMBL6115043` (secondary/tertiary carbinols, `IC50 = 0.05–0.30 nM`, `PMID:40104792`) or `CHEMBL5214995` (quinoxaline amides, `CHEMBL1488523` `IC50 = 17.0 nM`, `PMID:36322935`). Without `HBD` groups or demonstrated catalytic-triad H-bonding, the `-10.518 kcal/mol` score risks reflecting non-specific hydrophobic tunnel packing adjacent to `NAD302_A`.

---

## 3. Patent / FTO & Prior-Art Audit

* **Exact Compound Patents:** PubChem `xrefs/PatentID` for `CID 155511477` returned **`404` (`0` hits)**. Its five closest analogs (`CHEMBL4574355` / `CID 155542981`, `CHEMBL4474386` / `CID 155536878`, `CHEMBL4514827` / `CID 155539538`, `CHEMBL4436042` / `CID 155511549`, `CHEMBL82805` / `CID 14809096`) also returned **`0` PatentID xrefs**. PubChem lists 3 substance depositions only: `SID 440111212` (ChEMBL), `SID 440715466` (BindingDB `50506881`), and `SID 502361198` (source `27441`).
* **Anticipatory Prior Art (CoM Novelty Lost):** `CHEMBL4435844` is explicitly published as **compound `3a`** in Rullo et al., *Eur. J. Med. Chem.* 2019 (`PMID:30384046`, DOI `10.1016/j.ejmech.2018.10.043`; `CHEMBL4325869`), precluding composition-of-matter patentability under 35 U.S.C. §102 / EPC Art. 54. Only **method-of-use** (15-PGDH/aging) or novel derivative claims would be pursueable.
* **15-PGDH Patent Landscape (`CHEMBL1293255`, 26,086 total records / 783 IC50s across 16 docs):**
  - ChEMBL-indexed US patents cover **chemically distinct scaffolds** (`max_tanimoto = 0.2667`): TZDs (`US-8637558-B2` [2014], `US-10787425-B2` [2020]), thieno[2,3-b]pyridine sulfoxides / short-chain dehydrogenase modulators (`US-9789116-B2` [2017], `US-9790233-B2` [2017], `US-10301320-B2` [2019], `US-10869871-B2` [2020]), and heteroaryl amides (`US-11345702-B1` [2022], e.g. `CHEMBL5915247` `IC50 = 0.5 nM`).
  - `SW033291` (`CID 3337839`) alone maps to **183 PubChem patent xrefs** (115 US/WO, incl. `US-10420752-B2`, `US-11426420-B2`, `US-12667546-B2`, `WO-2013...`/AU `AU-2013249434-B2`). EuropePMC `SRC:PAT` also indexes early L'Oréal hair/pigmentation 15-PGDH method-of-use patents (`US7705041`, `WO2004073594`, `EP1594438`, `FR2846230`), highlighting potential **broad target-use claim overlap** requiring legal claim-charting if cosmetic/dermatologic or broad aging uses are claimed.
* **Adjacent Coumarin-THIQ Patent Hits:** Among PubChem `≥85%` similar CIDs (50 records), most close 3,4-dimethylcoumarin-THIQ analogs had `0` patents, whereas `CID 2998870` (hydroxypropoxy-THIQ-4-methylcoumarin) mapped to `WO-2014100695-A1` / `US-9908887-B2` / `US-20160214985-A1`, `CID 11357448` to `WO-2024168301-A2` / `US-20260234583-A1` / `EP-4662319-A2`, and `CHEMBL120661` (`CID 10340492`) to expired `US-3810898-A` / `JP-S6127391-B1`.
* **FTO Search Limitation:** `search_web` returned **HTTP 429** quota exhaustion; full-text Google Patents / WIPO / USPTO / EPO **Markush claim inspections** were NOT completed. Formal patent-attorney Markush clearance is mandatory before commercial progression.

---

## 4. Structured FTO & Translational Liability Matrix

| Liability Domain | Verified Status / Finding | Severity | Key Evidence / Citation |
| :--- | :--- | :--- | :--- |
| **FTO / CoM Patentability** | `0` exact PatentID xrefs; CoM anticipated by `3a` (2019); distinct from 15-PGDH estates (`Tanimoto 0.27`); Markush unverified | **MODERATE** | `PMID:30384046`; `US-9790233-B2`; `US-11345702-B1`; `US-11345702-B1` |
| **15-PGDH Target Validation** | **`0` experimental assays** for candidate; missing `SER138`/`TYR151`/`LYS155` contacts; `HBD = 0` | **CRITICAL** | `CHEMBL1293255`; UniProt `P15428`; PDB `2GDZ` |
| **Close-Analog CNS Off-Targets** | `90.2%` & `88.5%` homologs hit **MAO-B (`298–612 nM`)**, **AChE/BChE (`0.95–2.6 µM`)**, **MAO-A (`2.2–2.7 µM`)**; `50–60%` hit **D2/5-HT1A (`2.5–5.9 nM`)** | **HIGH** | `CHEMBL4522235`, `CHEMBL4562275` (`PMID:27347731`); `CHEMBL120661` (`PMID:9934472`); `CHEMBL135044` (`PMID:9435894`) |
| **P-gp (ABCB1) / DDI Risk** | Candidate `IC50 = 15 µM`; **`[I_gut]/IC50 = 38.2` (50 mg oral)**; homologs reach **`70 nM – 2.7 µM`** | **HIGH** | `CHEMBL4302` (`PMID:30384046`); `CHEMBL4592250` (`70 nM`) |
| **Optical Assay Interference** | 7-alkoxycoumarin blue fluorescence overlaps **`AID 894`/`2429` (`360/450 nm`) NADH readout**; prior coumarin hits were **`Inconclusive`** | **HIGH** | `CHEMBL1306926` (`3.98 µM`), `CHEMBL492115` (`15.85 µM`); `PMID:32630278` |
| **hERG / QT Prolongation** | **No data** for any `≥50%` analog; classic basic-THIQ + linker + flat bicyclic `ALogP 3.85` hERG pharmacophore | **HIGH (Unprofiled)** | ChEMBL `CHEMBL240` gap; ICH S7B testing mandatory |
| **DILI / Reactive Metabolites** | **No data**; dual alerts: **THIQ iminium ion** (CYP2D6/3A4 MBI, DILI) + **coumarin lactone / 7-O-dealkylation / allylic Me** | **HIGH (Unprofiled)** | `PMID:42810542`, `PMID:36237397`, `PMID:38311829`, `PMID:26982502` |
| **AMES / Genotoxicity / Cytotox** | **No AMES/MN data**; `50%` analog `CHEMBL4441966` shows `SH-SY5Y IC50 = 30 µM` | **MODERATE (Gap)** | `CHEMBL4425129` (`PMID:27347731`); ICH M7/S2(R1) gap |
| **On-Target Safety (Aging)** | 15-PGDH is a **GI/colon tumor suppressor**; `0` interventional clinical trials for small-molecule inhibitors | **HIGH (Chronic)** | `PMID:15574495`, `PMID:16880406`; `PMID:43176735`; ClinicalTrials.gov |

---

## 5. ChEMBL Close-Analog Selectivity (`≥0.70` Tanimoto + Key `0.50–0.69` Flags)

ChEMBL returned **7 records at `≥70%`**, **14 at `≥60%`**, and **78 at `≥50%`** Tanimoto similarity. **Zero** analogs at `≥50%` had hERG (`CHEMBL240`), CYP3A4/2D6/2C9/1A2, or AMES records.

| ChEMBL ID (Key) | Sim. | Structural Delta vs `CHEMBL4435844` | Measured Off-Target / Activity (`nM`) | `pChEMBL` | Source (`PMID`) |
| :--- | ---: | :--- | :--- | ---: | :--- |
| `CHEMBL4435844` (`3a`) | `100.0%` | Parent (`n=2`, free base) | `ABCB1 IC50 = 15,000`; `MRP1 > 100,000` (SI `>7`) | `4.82` | `CHEMBL4325869` (`30384046`) |
| `CHEMBL4574355` (`3b`) | `90.2%` | `+1 CH2` (`n=3`, free base) | `ABCB1 IC50 = 2,700`; `MRP1 = 73,000` (SI `27`) | `5.57` | `CHEMBL4325869` (`30384046`) |
| **`CHEMBL4522235` (`7a`)** | **`90.2%`** | **`+1 CH2` (`n=3`, HCl salt)** | **`hMAO-B = 298`; `eqBChE = 950`; `eeAChE = 1,220`; `hMAO-A = 2,680`** | **`6.53`–`5.57`** | `CHEMBL4425129` (`27347731`) |
| **`CHEMBL4562275` (`7b`)** | **`88.5%`** | **`+2 CH2` (`n=4`, HCl salt)** | **`hMAO-B = 612`; `eeAChE = 1,150`; `hMAO-A = 2,240`; `eqBChE = 2,610`** | **`6.21`–`5.58`** | `CHEMBL4425129` (`27347731`) |
| `CHEMBL4474386` (`3c`) | `88.5%` | `+2 CH2` (`n=4`, free base) | `ABCB1 IC50 = 910`; `MRP1 = 40,000` (SI `44`) | `6.04` | `CHEMBL4325869` (`30384046`) |
| `CHEMBL4514827` (`3d`) | `86.8%` | `+3 CH2` (`n=5`, free base) | `ABCB1 IC50 = 550`; `MRP1 = 31,000` (SI `56`) | `6.26` | `CHEMBL4325869` (`30384046`) |
| `CHEMBL4436042` (`3e`) | `76.8%` | `6,7-diOMe-THIQ` (`n=2`) | `ABCB1 IC50 = 380`; `MRP1 = 20,000` (SI `53`) | `6.42` | `CHEMBL4325869` (`30384046`) |
| `CHEMBL4592250` | `67.2%` | `6,7-diOMe-THIQ` (`n=5`) | `ABCB1 IC50 = 70`; `MRP1 = 12,900` (SI `184`) | `7.16` | `CHEMBL4325869` (`30384046`) |
| `CHEMBL120661` | `60.0%` | Phenylpiperazine (`n=3`) | `5-HT1A Ki = 5.31`; `D2 Ki = 5.92`; `D3 Ki = 44.7` | `8.28`–`7.35` | `CHEMBL1130712` (`9934472`) |
| `CHEMBL213286` | `59.6%` | `7-phenoxyethoxy` (neutral) | `MAO-B IC50 = 26.92`; `MAO-A = 10,233` | `7.57` | `CHEMBL1145327` (`16884303`) |
| `CHEMBL4441966` | `50.0%` | Basic-tail 3,4-dm-coumarin | `MAO-B = 137`; `AChE = 800`; **`SH-SY5Y = 30,000`** | `6.86` | `CHEMBL4425129` (`27347731`) |

*Substructure check (`OCCN1CCc2ccccc2C1`):* `CHEMBL135044` (`D2 Ki = 2.5 nM`) and `CHEMBL134808` (`D2 Ki = 4.3 nM`, `PMID:9435894`) further prove the THIQ-ethoxy tail confers nanomolar biogenic-amine GPCR affinity. Note that `CHEMBL4522235`/`CHEMBL4562275` AChE/BChE potencies used **non-fluorescent Ellman's spectrophotometry**, confirming genuine enzymatic activity rather than fluorescence artifact alone (though kynuramine MAO fluorescence warrants orthogonal validation).

---

## 6. Assay Interference, Structural Alerts & Reactive Metabolites

* **15-PGDH Fluorescence Artifact Smoking Gun:** `CHEMBL1306926` (`CID 663003`, `3.98 µM`, 16/31 ChEMBL assays `≤20 µM` across 24 targets; also `Inconclusive` in `JMJD2E` `AID 2147`) and `CHEMBL492115` (`CID 890163`, `15.85 µM`, `Inactive` in `AID 2147`) are the **only** two 7-alkoxycoumarin-class records in `CHEMBL1293255`. Both came from `AID 894` (`CHEMBL1201862`), explicitly flagged **`Inconclusive`**, with zero confirmation in `AID 2429` or orthogonal DSF thermal shift `AID 2427`. Because `AID 894`/`2429` read **NADH at `360 nm ex / 450 nm em`**—overlapping classic 7-alkoxycoumarin UV-blue fluorescence (`PMID:32630278`)—any optical 15-PGDH screen of `CHEMBL4435844` is severely prone to false positives/negatives.
* **Coumarin & THIQ Metabolic Alerts (Manual MedChem Inspection):** *(Local Python lacked `rdkit`, so FilterCatalog PAINS/Brenk was not independently re-run.)*
  - **Coumarin ring:** Classic rodent/human hepatotoxicity is driven by CYP-mediated 3,4-epoxidation to *o*-hydroxyphenylacetaldehyde (`o-HPA`; `PMID:42810542`, `PMID:36237397`). C3,C4-dimethylation partially impedes direct C3–C4 epoxidation but introduces **allylic methyl hydroxylation** and **CYP-catalyzed 7-*O*-dealkylation** (`PMID:26982502`, `PMID:32630278`) liberating 3,4-dimethyl-7-hydroxycoumarin (strongly fluorescent; glucuronidation clearance) plus an aminoacetaldehyde byproduct.
  - **THIQ tertiary amine:** Cyclic benzylic tertiary amines undergo α-carbon oxidation to electrophilic **dihydroisoquinolinium (iminium) ions**, a classic driver of **CYP2D6/CYP3A4 time-dependent inhibition (MBI)**, glutathione adduct formation, idiosyncratic DILI, and dopaminergic neurotoxin-like liabilities (`PMID:38311829`).

---

## 7. Quantitative PK, Unbound `Cmax` Math & Chronic vs Pulse Feasibility

**Explicit Data Gap:** No experimental ADME/PK (`Cmax`, `fu,p`, `t1/2`, `CL`, `F%`, hepatocyte stability) exists for `CHEMBL4435844`. For a lipophilic tertiary amine (`MW = 349.43`, `ALogP = 3.85`, `TPSA = 38.8–42.7 Å²`) at an illustrative `50–100 mg/day` oral dose, order-of-magnitude assumptions (`fu,p ≈ 0.02–0.10`, total `Cmax ≈ 0.1–2.0 µM`) yield an **illustrative `Cmax,u ≈ 5–200 nM`** *(unverified scenario modeling only)*:

| Hypothetical 15-PGDH `IC50` | `LE` (`HA=26`)† | `LipE`‡ | `Cmax,u / IC50` (`5–200 nM`) | Target Engagement & Safety Verdict |
| ---: | ---: | ---: | ---: | :--- |
| `10,000 nM` (`10 µM`) | `0.26` | `1.15` | `0.0005–0.02×` | **FAIL:** Needs `Cmax,tot ≈ 100–500 µM`; severe MAO-B/AChE/hERG/P-gp tox |
| `1,000 nM` (`1 µM`) | `0.32` | `2.15` | `0.005–0.2×` | **FAIL:** `<1×` coverage; `Cmax,u = 3 µM` → `Cmax,tot = 30–150 µM` (unacceptable) |
| `100 nM` (`0.1 µM`) | `0.37` | `3.15` | `0.05–2.0×` | **MARGINAL:** Risks <30× hERG & overlaps `298 nM` MAO-B analog |
| `10 nM` (`0.01 µM`) | `0.42` | `4.15` | `0.5–20×` | **VIABLE ONLY IF** `hERG IC50 ≥ 0.3–6 µM` & `>100×` MAO/GPCR/P-gp selectivity |
| *Ref: `SW033291` (`Ki 0.1 nM`)* | *`0.51`* | *`3.82`* | *`50–2,000×`* | *In vivo benchmark (`PMID:26068857`, `28398755`)* |

*†`LE = 1.37 × pIC50 / HA`. ‡`LipE = pIC50 − ALogP (3.85)`. (`SW033291` `Ki 0.1 nM`, `pKi 10`, `HA 27`, `ALogP 6.18`.)*

**FDA 2020 P-gp DDI Margin Calculation (`CHEMBL4435844` `ABCB1 IC50 = 15 µM`):**
- At **50 mg oral dose**: `[I_gut] = Dose / 250 mL = 0.050 g / (349.43 g/mol × 0.250 L) = 572.4 µM` → **`[I_gut] / IC50 = 572.4 / 15.0 = 38.2`** (**3.8× above** the FDA cutoff `≥10`, triggering clinical P-gp DDI liability!). Even at **15 mg oral**, `[I_gut] = 171.7 µM` (`[I_gut]/IC50 = 11.4`, still `≥10`; only `<13 mg` clears `<10`).
- Systemic cutoff (`[I_1] / IC50 ≥ 0.1`): at total `Cmax = 2.0 µM`, `2.0 / 15.0 = 0.13` (**exceeds `0.1`**). Polypharmacy in older adults (DOACs, digoxin, statins) magnifies this risk.

**Chronic vs Pulse Feasibility:** 15-PGDH inhibition robustly rescues aged skeletal muscle, bone-marrow, cartilage, and PD/BBB models preclinically (`PMID:26068857`, `33303683`, `42228536`, `40397680`, `42398271`, `43176735`, `43017731`). Yet ClinicalTrials.gov v2 shows **`0` interventional small-molecule 15-PGDH inhibitor trials** (`NCT03375086` tests `APX3330`, an APEX1/Ref-1 inhibitor, not 15-PGDH). Given *HPGD*'s established colon/GI tumor-suppressor role (`PMID:15574495`, `16880406`), **chronic systemic oral geroprotection is unviable**; future scaffolds require **short-course pulse or localized delivery** (e.g., intra-articular/topical, `PMID:42006958`, `42748895`).

---

## 8. Mandatory Go/No-Go Experimental Cascade

1. **Orthogonal Non-Fluorescent 15-PGDH Confirmation (NO 360/450 nm NADH readout!):** Direct **LC-MS/MS `15-keto-PGE2` formation** or `15(S)-[15-3H]-PGE2` tritium-transfer assay (`CHEMBL5728183` format) + **DSF thermal shift (`AID 2427`)** + SPR/ITC. **Go gate:** `IC50 ≤ 50 nM`, `ΔTm ≥ +2 °C`, Hill slope `0.8–1.2`, reversible binding without detergent sensitivity (`0.01%` vs `0.1%` Tween-20).
2. **Immediate Off-Target & Selectivity Counter-Screen:** `hMAO-B` (orthogonal Amplex/LC-MS), `hMAO-A`, `hAChE`/`hBChE` (Ellman), `5-HT1A`, `D2`, `D3`, and `ABCB1` (MDCK-MDR1 bidirectional efflux). **Go gate:** `>100×` selectivity vs 15-PGDH; `ABCB1 IC50 > 30 µM`.
3. **Safety, Reactive-Metabolite & ADME Gate:** Manual patch-clamp **hERG** (`IC50 > 10 µM` or `≥30× Cmax,u`), **CYP2D6/3A4/2C9/1A2 TDI** (`IC50` shift `<1.5×`), **GSH/KCN trapping** in human/rat liver microsomes (check THIQ iminium & coumarin `o-HPA`), **7-*O*-dealkylation metabolite ID**, **kinetic solubility / `fu,p` / `CL_int`**, and **Ames ±S9 / mini-micronucleus**.
4. **Medicinal Chemistry Redesign (if active):** Replace THIQ with non-benzylic polar/rigidified amines (blocking iminium formation & lowering pKa/hERG/MAO-B) and introduce an `HBD` engaging `SER138`/`TYR151`.

---

## 9. Verified Limitations & Key Citations

* **Tool Limitations:** `search_web` returned **HTTP 429** (blocking live Google Patents / WIPO / USPTO / EPO Markush full-text claims). Local Python lacked `rdkit` (no automated PAINS/Brenk catalog execution).
* **Primary Verified Citations:** `CHEMBL4435844`, `CHEMBL4574355`, `CHEMBL4522235`, `CHEMBL4562275`, `CHEMBL4474386`, `CHEMBL4514827`, `CHEMBL4436042`, `CHEMBL4592250`, `CHEMBL120661`, `CHEMBL213286`, `CHEMBL4441966`, `CHEMBL135044`, `CHEMBL134808`, `CHEMBL1306926`, `CHEMBL492115`, `CHEMBL4061483`/`4070142`/`4091103`, `CHEMBL1293255` (`P15428`, `2GDZ`); `PMID:30384046`, `27347731`, `9934472`, `16884303`, `9435894`, `1671416`, `40104792`, `36322935`, `28398755`, `26068857`, `33303683`, `43176735`, `43017731`, `42228536`, `42654074`, `42748895`, `42006958`, `40397680`, `42398271`, `15574495`, `16880406`, `32630278`, `42810542`, `36237397`, `26982502`, `38311829`.