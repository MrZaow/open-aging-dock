<!-- task_key=deep_red_team:cd38_CHEMBL31478:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `CHEMBL31478` (`cd38_CHEMBL31478`) — Human CD38 (`CHEMBL4660`)

**Verdict:** `DOWNGRADE_RISK` | **Review Round:** 3 (`deep_red_team`) | **Target:** CD38 (`CHEMBL4660`, UniProt `P28907`) | **Prior Status:** `PROMISING_NOVEL`  
**Identity:** `5-(piperidin-1-yl)-2-(piperidin-1-yl)-5H-[1]benzopyrano[4,3-d]pyrimidine` | Formula `C21H26N4O` | MW `350.47 Da` | InChIKey `SXOSCHBMYCQFMR-UHFFFAOYSA-N` | Unassigned C5 stereocenter (`chirality: -1`)  
**SMILES:** `c1ccc2c(c1)OC(N1CCCCC1)c1cnc(N3CCCCC3)nc1-2`

---

## 1. Executive Synthesis & Pipeline QC Discrepancy

`CHEMBL31478` is an early academic catalog compound (`PMID:11378363`, 2001) lacking **any** experimental CD38 bioactivity, ADME/PK, CYP, hERG, AMES, or DILI data. Automated filters marked it `PROMISING_NOVEL` (`0` ChEMBL structural alerts, `QED 0.82`, `0` Ro5 violations), but PhD-level medicinal-chemistry and translational review identifies **five material liabilities** requiring downgrade to `DOWNGRADE_RISK`:

1. **Unflagged C5 benzylic hemiaminal ether (`N,O`-acetal) & unassigned stereocenter**: Acid-catalyzed cleavage or CYP α-oxidation generates electrophilic **iminium/oxocarbenium species** (hydrolytic instability, GSH-trapping, idiosyncratic DILI/genotoxicity risk) plus racemate ambiguity.
2. **Zero CD38 wet-lab evidence & weak ternary-site pharmacophore match**: `PDB 4XJT` contains the `2'-phospho-ADPR` adduct (`NA7`, residue `NA7402_A`), not a sodium ion or apo pocket. Unlike validated uncompetitive CD38 inhibitors (**78c**, **MK-0159**, `41Z`), `CHEMBL31478` has **`HBD = 0`** and no carboxamide/heteroaryl anchor.
3. **High lipophilic-base cardiotoxicity/PPB geometry**: `AlogP = 4.01`, `PSA = 41.49 Å²`, `HBD = 0`, and two piperidines place it in a classic **hERG / CYP2D6–3A4 / high-PPB / CNS-penetration** quadrant where achieving a 30× `hERG/Cmax,u` margin requires **low-nanomolar CD38 potency (`≤ 11–33 nM`)**.
4. **Scaffold-level off-target precedent**: `≥ 0.70` Tanimoto analogs exhibit **25–95 µM antiplatelet activity** (`PMID:11378363`) and low-µM NCI-60 growth inhibition (`GI50` down to `1.90 µM`), while a broader `5H-chromeno[4,3-d]pyrimidine` analog (`CHEMBL1938840`) potently inhibits **COX-1 (`54 nM`) / COX-2 (`60 nM`)** (`PMID:22189137`).
5. **No composition-of-matter (CoM) IP on the racemate**: Publicly disclosed 25 years ago (`PMID:11378363`); only resolved enantiomers, novel stable C5-isosteres, or narrow method-of-use claims could be patent-protected.

**Telemetry QC Flag (Round 3 vs Prior):** `prior_reason` cites `MD RMSD 0.90 Å`, `E_int = -34.0 kcal/mol`, and `4XJT -11.41 kcal/mol`, whereas the current task JSON reports **`MD RMSD = 1.772 Å` (+97%)**, **`E_int = -30.69 kcal/mol` (+3.31 kcal/mol weaker)**, and **`consensus = -10.761 kcal/mol` (+0.65 kcal/mol weaker)**. *Data-access note:* PubChem REST API returned HTTP `429` in both pre-fetch and live verification (and SureChEMBL returned non-JSON), so the `0/3 PubChem active` claim in `prior_reason` and PubChem CID/AIDs could **not** be independently verified.

---

## 2. Structural Integrity, Assay Interference & Mechanism Audit

- **Hemiaminal Ether (`Ar–O–CH(NR2)–Ar'`) Liability:** While ChEMBL reports `0` structural alerts (`PAINS`/Brenk-clean at the rule level), the C5 ring junction links a phenoxy oxygen and a cyclic piperidine nitrogen onto the same benzylic methine. Protonation in gastric fluid (pH 1–4) or acidic endosomes drives elimination/ring-opening to a transient **iminium/oxocarbenium ion**, risking: (i) premature degradation to salicylaldehyde-like/ring-opened species and free piperidine, (ii) batch-to-batch instability during storage/assay prep, and (iii) CYP-mediated bioactivation generating reactive metabolites (RM) that covalently modify proteins or DNA.
- **Unassigned Stereocenter (`chirality: -1`):** The two enantiomers at C5 (`UHFFFAOYSA-N`) will differ in ternary CD38 docking, hERG blockade, plasma protein binding, and hydrolysis rate. Testing the racemate risks misattributing activity and prevents clean CoM IP.
- **Assay-Interference Profile:** Unlike polyphenolic CD38 hits (apigenin, quercetin, kuromanin) plagued by catechol PAINS reactivity and fluorescence quenching in `ε-NAD+`/`NGD+` assays, `CHEMBL31478` lacks chromophoric redox motifs. However, **`AlogP = 4.01` + `0` HBD** raises **colloidal aggregation risk** at `≥ 5–10 µM` in detergent-free fluorimetric NADase assays, requiring `0.01%` Triton X-100/Tween-20 and orthogonal **LC-MS ADPR/NAD+ quantification**.
- **Structural Mechanism Mismatch (`PDB 4XJT`, 2.6 Å, `PMID:26267483`):** The pocket residues (`GLU146_A`, `LYS190_A`, `NA7402_A`, `SER186_A`, `THR221_A`, `TRP125_A`, `TRP189_A`, `VAL185_A`, `VAL225_A`) belong to the **ADPR-adduct uncompetitive site** co-crystallized with `41Z` (`CHEMBL3604701`, `hCD38 IC50 = 7,200 nM`, `pChEMBL = 5.14`, MW `319.4 Da`). Consensus `-10.761 kcal/mol` may overestimate true affinity via apolar π-stacking on `TRP125`/`TRP189` and hydrophobic desolvation without directional H-bonding (`HBD = 0`). Contrast with benchmark CD38 inhibitors:
  - **78c** (`CHEMBL3426065`, `C21H24N4O2S`, MW `396.52`, `AlogP 3.68`, `PSA 86.88 Å²`, `HBD 3`, `QED 0.63`): `hCD38 IC50 = 1.4 nM` (`pChEMBL 8.85`), `mCD38 IC50 < 0.18 nM` (`CHEMBL3425493`, `PMID:25828863`; secondary lit reports `hIC50 ~7.3 nM`, `mIC50 ~1.9 nM`, `Ki ~0.3 nM`, `PMID:29719225`).
  - **MK-0159** (`CAS 2641484-61-7`, `C20H24N4O3S`, MW `400.49`): `mCD38 IC50 = 3 nM`, `hCD38 IC50 = 22 ± 5 nM`, `rCD38 IC50 = 70 nM` (`PMID:35762533`, *J Med Chem* 2022).

---

## 3. ChEMBL Close-Analog Selectivity & SAR (`≥ 0.70` Tanimoto + Core)

All `11` ChEMBL compounds at `≥ 0.70` Tanimoto (and all `83` substructure matches on `5H-chromeno[4,3-d]pyrimidine`) have **`max_phase = null`**, **`0` CD38 (`CHEMBL4660`) records**, **`0` BST1/CD157 (`CHEMBL5169147`) records**, and **`0` hERG (`CHEMBL240`) / CYP records**:

| ChEMBL ID | Sim (%) | C2 / C5 Subs (Formula, MW, AlogP) | Guinea-Pig PRP Antiplatelet `IC50` (`CHEMBL369`, `PMID:11378363`) | NCI-60 Min `GI50` (`CHEMBL1201862`) |
| :--- | ---: | :--- | :--- | :--- |
| **`CHEMBL31478`** | 100 | Pip / Pip (`C21H26N4O`, 350.5, 4.01) | NC (<50% inhib): Coll, ADP, AA | Not tested |
| `CHEMBL31709` | 100 | Pip / Pyrr (`C20H24N4O`, 336.4, 3.62) | NC (<50% inhib): Coll, ADP, AA | Not tested |
| `CHEMBL30675` | 100 | Pyrr / Pip (`C20H24N4O`, 336.4, 3.62) | **AA `90 µM`** (`pChEMBL 4.05`); Coll/ADP NC | Not tested |
| `CHEMBL288323` | 97.6 | Pyrr / Pyrr (`C19H22N4O`, 322.4, 3.23) | **AA `80 µM`**, Coll `170 µM`, ADP `200 µM` | `13.6 µM` (`n=53`, 0 active flags) |
| `CHEMBL30742` | 87.2 | Pip / Morph (`C20H24N4O2`, 352.4, 2.86) | **AA `25 µM`** (`pChEMBL 4.60`), **Coll `60 µM`**; ADP NC | Not tested |
| `CHEMBL289244` | 87.2 | Morph / Pip (`C20H24N4O2`, 352.4, 2.86) | Coll `200 µM`; ADP/AA NC | Not tested |
| `CHEMBL32040` | 85.1 | Pyrr / Morph (`C19H22N4O2`, 338.4, 2.47) | **Coll `50 µM`**, **AA `75 µM`**; ADP NC | Not tested |
| `CHEMBL31710` | 85.1 | Morph / Pyrr (`C19H22N4O2`, 338.4, 2.47) | Coll `80 µM`, ADP `250 µM`, AA `430 µM` | **`3.54 µM`** (`n=53`, 0 active flags) |
| `CHEMBL30741` | 77.1 | Morph / Morph (`C19H22N4O3`, 354.4, 1.70) | **Coll `60 µM`**, AA `95 µM`; ADP NC | Not tested |
| `CHEMBL1974869` | 72.9 | NH2 / Pip (`C16H18N4O`, 282.4, 2.60) | Not tested | `95.1 µM` (`n=55`, 0 active flags) |
| `CHEMBL284884` | 70.8 | NH2 / Pyrr (`C15H16N4O`, 268.3, 2.21) | ADP `750 µM`, AA `400 µM`; Coll ND | **`1.90 µM`** (`n=56`, 0 active flags) |

*Broader Core Off-Targets:* Within all `83` `5H-chromeno[4,3-d]pyrimidine` derivatives, **`CHEMBL1938840`** (2-hydrazino-5-*tert*-butoxy, `C15H18N4O2`, MW `286.34`) exhibits potent dual **COX-1 (`IC50 = 54 nM`) / COX-2 (`IC50 = 60 nM`)** inhibition (`PMID:22189137`, `CHEMBL1938325`); 2-hydrazino-5-alkoxy analogs (`PMID:17348851`) likewise inhibit AA-induced platelet aggregation via COX. Although likely driven by the 2-hydrazino substituent, this mandates **COX-1/2 and human platelet counter-screens**. In the 2023 CD38 series (`PMID:37696000`, `CHEMBL5365474`, top `IC50 = 0.3 nM` for `CHEMBL5410644`), safety profiling confirms that heteroaromatic CD38 inhibitors can hit CYPs strongly (`CHEMBL5414411`: `CYP1A2 IC50 = 20 nM`, `CYP2C19 IC50 = 430 nM`), while optimized leads avoid hERG (`CHEMBL5403262`: `hERG IC50 > 30 µM`).

---

## 4. Quantitative PK, Free-Concentration (`Cmax,u`) & Safety Margin Analysis

Zero human clinical trials exist on ClinicalTrials.gov v2 for `CHEMBL31478`, `78c`, or `MK-0159` (registered trials target CD38 exclusively via mAbs such as daratumumab/isatuximab `SAR650984`, e.g., `NCT02812706`, `NCT08006804`). Using **MK-0159** (`PMID:35762533`, *J Med Chem* 2022) as the translational PK/PD benchmark:

- **MK-0159 Mouse PO (3 mg/kg):** `Cmax = 4,230 ng/mL` (`10,562 nM`); `fu = 0.206` → **`Cmax,u = 2,176 nM`** (**`725×` `mIC50` = 3 nM**).
- **MK-0159 Rat PO (10 mg/kg):** `Cmax = 9,910 ng/mL` (`24,745 nM`); `fu = 0.047` → **`Cmax,u = 1,163 nM`** (**`16.6×` `rIC50` = 70 nM**).
- **MK-0159 NHP PO (1 mg/kg, `F = 100%`):** `Cmax = 710 ng/mL` (`1,773 nM`); proxy `h_fu = 0.209` → **`Cmax,u ≈ 371 nM`** (**`16.8×` `hIC50` = 22 nM**). Safety: `hERG < 10% @ 10 µM`, CYPs `< 15% @ 10 µM`, non-mutagenic (mini-Ames).

**Hypothetical `CHEMBL31478` Unbound-Exposure Feasibility (`MW = 350.47 Da`, assumed `fu = 0.01–0.05` for `AlogP = 4.01`; target coverage `Cmax,u = 3× IC50`):**

| Assumed `hCD38 IC50` | Required `Cmax,u` (3×) | Req. `Cmax,tot` (`fu = 0.01` / `0.05`) | Margin vs `hERG IC50 = 1 µM` | Margin vs `hERG IC50 = 3 µM` | Passes 30× hERG? |
| ---: | ---: | :--- | ---: | ---: | :--- |
| **`10 nM`** | `30 nM` | `3.0 µM` (`1,051 ng/mL`) / `0.6 µM` (`210 ng/mL`) | `33.3×` | `100.0×` | Yes |
| **`100 nM`** | `300 nM` | `30 µM` (`10.5 µg/mL`) / `6.0 µM` (`2,103 ng/mL`) | `3.3×` | `10.0×` | **No** (needs `hERG ≥ 9 µM`) |
| **`1,000 nM`** | `3,000 nM` | `300 µM` (`105 µg/mL`) / `60 µM` (`21.0 µg/mL`) | `0.3×` | `1.0×` | **Severe Fail** |
| **`10,000 nM`** | `30,000 nM` | `3.0 mM` / `600 µM` | `0.03×` | `0.1×` | **Fatal Risk** |

- **Translation Rule:** To secure a **30× hERG margin** under realistic basic-lipophilic block (`hERG IC50 = 1–3 µM`), `CHEMBL31478` **must hit `hCD38 IC50 ≤ 11.1–33.3 nM`** (or `≤ 111 nM` if `hERG IC50 ≥ 10 µM`). Anything weaker (`≥ 100 nM`) demands µM total exposures that collide with hERG/QT, CYP DDI, and off-target cytotoxicity/antiplatelet windows.
- **Chronic vs Pulse Dosing & On-Target CD38 Risk:** Chronic CNS-penetrant CD38 inhibition raises theoretical **neuroendocrine/social-behavior liability** (CD38 KO impairs oxytocin release, `PMID:17287729`) — directly relevant because `PSA = 41.49 Å²` and `HBD = 0` favor **high BBB entry**. Immune-cell modulation (cf. daratumumab depletion of CD38+ regulatory cells, `PMID:27222480`) also favors **pulse/intermittent dosing or peripheral restriction** in aging protocols over continuous high-exposure blockade.

---

## 5. Patent / FTO & Prior-Art Matrix

| Risk Domain | Key Evidence / Identifier | Status / Quantitative Finding | Severity | Required Mitigation / Action |
| :--- | :--- | :--- | :--- | :--- |
| **Core CoM Prior Art** | `PMID:11378363` (Bruno et al., 2001) | Racemic `CHEMBL31478` publicly disclosed 25 yrs ago; CoM **unpatentable** | **HIGH (IP)** | Resolve C5 enantiomers or scaffold-hop C5 (`N,O`-acetal → stable C-linked/spiro) |
| **CD38 Competitor Patents** | `US9840496B2` / `WO2016087975` / `EP3227275B1` (GSK, prio `2014-12-03`, exp `~2035-11-19`) | Covers thiazoloquin(az)olin(on)e / pyrimidine carboxamides (78c family); distinct core | **LOW (FTO)** | Maintain freedom outside Markush; monitor method-of-use aging claims |
| **Mitobridge/Astellas Patent** | `WO2021087087A1` (prio `~2019-10-30`) | Covers N-cyclohexyl-5-(thiazol-5-yl)-1H-indole-7-carboxamides (MK-0159 class); distinct core | **LOW (FTO)** | Clear any combination/myopathy method-of-use claims before clinic |
| **Chromenopyrimidine Patent** | `US20190292204A1` (Univ. Sharjah, prio `2018-03-26`); `PMID:28259627` (2017) | Discloses fused thiazolo-chromeno[4,3-d]pyrimidines & C5-spiro analogs (analgesic/oncology) | **MEDIUM (FTO)** | Claim-chart Markush before synthesizing C5-spiro/substituted backups |
| **Competitive Landscape** | `PMID:42866454` (*ACS Med Chem Lett* 2026) | Novel tricyclic CNS-penetrant ADPR-adduct CD38 inhibitors already disclosed | **MEDIUM** | Benchmark CNS exposure & potency directly against 78c / MK-0159 |
| **Chemical Stability / RM** | Benzylic C5 `N,O`-acetal (`Ar-O-CH(NR2)-Ar'`) | Acid hydrolysis & CYP iminium ion risk; unassigned C5 stereocenter | **HIGH** | pH 1.2/6.8/7.4 stability (`t1/2`), GSH trapping (±RLM/HLM), chiral separation |
| **Cardiotoxicity (hERG/QT)** | `AlogP 4.01`, `PSA 41.5 Å²`, dipiperidine | No hERG data; needs `hERG/Cmax,u ≥ 30×` (`hIC50 ≤ 11–33 nM` if hERG 1–3 µM) | **HIGH** | Automated patch-clamp hERG (`Nav1.5`/`Cav1.2`), ICH S7B margin gate |
| **Genotox / DILI / CYP** | Zero Ames/DILI/CYP data; `CHEMBL5414411` precedent (`CYP1A2 20 nM`) | Basic amine + reactive iminium motif triggers DILI/CYP TDI risk | **HIGH** | Mini-Ames (±S9), MNT, CYP 1A2/2C9/2C19/2D6/3A4 (±TDI), HepG2/PHH tox |
| **Off-Target Selectivity** | `PMID:11378363`, `PMID:22189137`, `CHEMBL1201862` | Analogs hit platelets (`25–95 µM`), NCI-60 (`1.90 µM`), COX-1/2 (`54–60 nM`) | **MEDIUM** | Counter-screen **BST1/CD157** (`CHEMBL5169147`), COX-1/2, human PRP, PARP/SIRT |
| **Target Validation / QC** | Task JSON vs `prior_reason` (`RMSD 1.772` vs `0.90 Å`) | Reconcile MD drift; no wet-lab CD38 `IC50`; PubChem API `429` blocked | **HIGH** | Run detergent-controlled `ε-NAD+` + LC-MS ADPR `IC50` with 78c/MK-0159 controls |

---

## 6. Go / No-Go Gate Criteria

Advance **only** if experimental profiling delivers: **(1)** aqueous stability `t1/2 > 24 h` at pH 1.2/7.4 and negative GSH trapping; **(2)** chiral-resolved human CD38 `IC50 ≤ 50 nM` (ADPR-coupled LC-MS, detergent-controlled, `> 100×` vs BST1/CD157); **(3)** `hERG IC50 ≥ 10 µM` (`≥ 30× Cmax,u`), negative mini-Ames (±S9), CYP `IC50 > 10 µM` without TDI; **(4)** clean COX-1/2 (`> 10 µM`) and human PRP platelet screens; and **(5)** medicinal-chemistry pivot replacing the labile C5 `N,O`-acetal with a stable, patentable carbon/spiro center cleared against `US20190292204A1` and `PMID:28259627`.