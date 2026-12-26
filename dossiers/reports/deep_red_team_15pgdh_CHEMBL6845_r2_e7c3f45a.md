<!-- task_key=deep_red_team:15pgdh_CHEMBL6845:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `15pgdh_CHEMBL6845` (`CHEMBL6845`)

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH / *HPGD*, `CHEMBL1293255`, UniProt `P15428`, PDB `2GDZ`, 1.65 Å, `PMID:21072165`)  
**Candidate:** `CHEMBL6845` | **Formula / MW:** `C18H17N3O4` / `339.35 Da` | **InChIKey:** `UKYBKKOFPSUPFF-MDWZMJQESA-N`  
**SMILES:** `C/C(=C\Cn1oc(=O)[nH]c1=O)c1cccc(OCc2ccccn2)c1` (`(E)`-alkene confirmed: InChI `/b13-8+` & ChEMBL molfile 2D coordinates)  
**Prior Round:** `PROMISING_NOVEL` (docking `-9.914 kcal/mol`, MD `STABLE_BINDER`, RMSD `1.69 Å`, `-28.36 kcal/mol`, `max_tanimoto = 0.2564`, `QED = 0.74`)  
**Round 2 Verdict:** **`DOWNGRADE_RISK`** *(No experimental 15-PGDH data; complete ADME/tox desert; misannotated off-target PAI-1 assay & steep PTP1B/PAI-1 analog cliffs; missing `TYR151`/`SER138` catalytic contacts; unpatentable CoM prior art + active Stanford/Epirium MoU FTO encumbrance; chronic `PGE2` oncogenic risk).*

---

## 1. Executive Summary & Critical Reclassification of Round 1 Evidence

Round 1 relied on *in silico* binding, `0` ChEMBL alerts, and presumed weak off-target liabilities (`PTP1B 9 µM`, `tPA 24 µM`). Multi-source primary verification flips four assumptions:

1. **Assay misannotation corrected:** The pre-fetched `CHEMBL1873` (`tPA`, `24,000 nM`, `pChEMBL 4.62`) record is **NOT direct tPA inhibition**. Assay `CHEMBL812497` (`PMID:15177456`, *BMCL* 2004, Wyeth) measures **restoration of tPA via inhibition of PAI-1** (plasminogen activator inhibitor-1 at `25 µM`). Close analogs in the same scaffold reach `PAI-1 IC50 = 390–2,300 nM`.
2. **Enzyme-concentration artifact on PTP1B:** Recombinant hPTP1B (`CHEMBL335`, assay `CHEMBL768925`, `PMID:10715163`, *J Med Chem* 2000) used **`2.5 µM` enzyme** vs `IC50 = 9.0 µM` (`IC50/[E] = 3.6`, approaching tight-binding/protein-buffering regime), while rat hepatic membrane inhibition (`CHEMBL756967`, `CHEMBL2371`) was **`5.0%` at `50 µM`**. This implies poor membrane permeability, albumin/lipid partitioning, or assay-format sensitivity—not confirmed benign PTP1B selectivity.
3. **Complete chemotype clinical & 15-PGDH void:** Across **all 127 `1,2,4-oxadiazolidine-3,5-dione` compounds in ChEMBL** (`O=C1NC(=O)ON1`), **`0/127` have `max_phase > 0`**, **`0/127` have been assayed on `15-PGDH` (`CHEMBL1293255`)**, and **`0/127` have `hERG` (`CHEMBL240`) or `Ames` records**. Zero PubMed records exist for `CHEMBL6845` or `UKYBKKOFPSUPFF`; PubChem returned HTTP 429 during retrieval (no CID/CAS verified here).
4. **Structural catalytic-site gap:** Against UniProt `P15428`, docked contacts (`GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD301_A`) occupy the hydrophobic `PGE2` tunnel adjacent to `GLN148` and `NAD301_A`, **without directly engaging the catalytic proton acceptor `TYR151` or annotated substrate anchor `SER138`**.

---

## 2. Patent, Prior-Art & Freedom-to-Operate (FTO) Analysis

| IP / Prior-Art Layer | Key Identifiers / Assignees | Status (2026) | Impact on `CHEMBL6845` |
| :--- | :--- | :--- | :--- |
| **Exact CoM Prior Art (Publications)** | `PMID:10715163` (`10.1021/jm990476x`, 2000); `PMID:15177456` (`10.1016/j.bmcl.2004.04.058`, 2004); `CHEMBL1132971`, `CHEMBL1147467` | Published / Public Domain | **CoM novelty blocked** — `CHEMBL6845` itself cannot be patented as a new chemical entity (NCE); requires new analog design. |
| **Legacy Scaffold CoM Patents (Wyeth / AHP)** | `US5480896A` (AHP, aralkyl-1,2,4-oxadiazolidine-3,5-diones); `US7141592B2` & `US7351726B2` (Wyeth, filed Sep 25, 2003, substituted oxadiazolidinediones); `US20020028835A1` (AHP, β3-agonists) | **Expired** (20-yr term from 2003 expired Sep 25, 2023; confirm national counterparts / PTEs via counsel) | **Low active CoM infringement risk** in US for core scaffold (not a hard `PATENT_BLOCK`). |
| **15-PGDH Aging / Rejuvenation MoU Patents** | `WO2020252146A1` (*rejuvenating aged tissue by inhibiting 15-PGDH*, Stanford); `WO2021252936` (*organ rejuvenation*, Stanford); `WO2023070008`, `WO2023076986` (exclusively licensed to Epirium Bio) | **Active / Pending-to-National** (earliest 2019–2020 priorities; runs ~2040–2043) | **HIGH MoU FTO encumbrance** for sarcopenia, muscle aging, and cartilage regeneration claims regardless of novel chemotype. |
| **Competing 15-PGDH Inhibitor CoM Portfolios** | `WO2020160151A1`; `WO2022082009` (inhaled); `WO2023009618` (bicyclic); `WO2023009642` (pyrrolo[2,3-b]pyridine); `WO2024158929`, `WO2024158931` (Epirium Bio) | **Active / Pending** | Low structural overlap (`max_tanimoto = 0.2564` vs known actives; distinct from Epirium bicyclic/pyrrolo[2,3-b]pyridine `MF-300` series), but broad Markush bioisostere claims must be cleared claim-by-claim. |

**FTO Conclusion:** *Not* a hard third-party CoM `PATENT_BLOCK` (Wyeth patents expired), **but** severely compromised commercially: **zero NCE CoM patentability** on `CHEMBL6845` plus **broad active Stanford/Epirium method-of-use FTO encumbrance** across aging/sarcopenia indications. A spinout would need both (a) a patentable scaffold-hopped analog and (b) either a license or a non-encumbered indication/local delivery niche (noting `WO2022082009` and `WO2023076986`).

---

## 3. ChEMBL Close-Analog Selectivity & Scaffold SAR

Substructure search (`O=C1NC(=O)ON1`) yielded `127` compounds; Tanimoto similarity search yielded only `2` entries at `>= 0.70` (including self) and `18` at `>= 0.55`. All close analogs belong to Wyeth's PTP1B (`CHEMBL1132971`) or PAI-1 (`CHEMBL1147467`) programs:

| ChEMBL ID | Tanimoto | Modification vs `CHEMBL6845` | MW / ALogP / PSA | PTP1B Activity (`CHEMBL335`/`2371`) | PAI-1 Assay (`CHEMBL1873`*) | In Vivo / Notes |
| :--- | :---: | :--- | :---: | :--- | :--- | :--- |
| **`CHEMBL6845`** | `1.000` | `2-pyridylmethoxy` (`E`-alkene) | `339.4 / 2.21 / 90.1` | `9,000 nM` (`pCh 5.05`, hPTP1B @ `2.5 µM` E); `5%` rat memb @ `50 µM` | `24,000 nM` (`pCh 4.62`) | No PK/tox/15-PGDH |
| `CHEMBL117243` | `0.759` | `benzyloxy` (`2-Py → Ph`) | `338.4 / 2.81 / 77.2` | ND | `24%` inhib @ `25 µM` | Only `>= 0.70` neighbor |
| `CHEMBL424253` | `0.694` | `3-Me-benzyloxy` | `352.4 / 3.12 / 77.2` | ND | `37%` inhib @ `25 µM` | Lipophilicity boosts PAI-1 |
| `CHEMBL117511` | `0.688` | `2-Ph-benzyloxy` (biphenyl) | `414.5 / 4.48 / 77.2` | ND | **`2,300 nM`** (`pCh 5.64`) | **10.4× PAI-1 jump** |
| `CHEMBL7083` | `0.662` | `5-Ph-1,2,4-oxadiazol-3-ylmethoxy` | `406.4 / 2.86 / 116.2` | `3,000 nM` (rPTP1B); `17%` memb | ND | 3× PTP1B jump |
| `CHEMBL7251` | `0.662` | `3,5-bis(CF3)-benzyloxy` | `474.4 / 4.85 / 77.2` | `4,100 nM` (rPTP1B) | **`9,400 nM`** (`pCh 5.03`) | Dual PTP1B/PAI-1 |
| `CHEMBL6765` | `0.652` | `5-Me-2-Ph-oxazol-4-ylmethoxy` | — | `25–35%` memb @ `50 µM` | ND | Mouse Glc `-28 to -49%`, Ins `-75 to -76%` (`100 mg/kg/d`) |
| `CHEMBL7048` | `0.584` | `diaryl-oxazole` (`CF3`) | `549.5 / 6.15 / 103.3` | **`300 nM`** (`pCh 6.52`, `PMID:32871344`) | ND | **30× PTP1B cliff**; Glc `-25%`, Ins `-30%` |
| `CHEMBL7029` | `0.579` | `Me-Ph(CF3)-oxazole` | `487.4 / 4.79 / 103.3` | `49%` memb @ `50 µM` | ND | Mouse Glc `-20 to -62%`, Ins `-86%` (`100 mg/kg/d`) |
| `CHEMBL265665` / `6518` | `< 0.55` | `C8`-alkyl `E`/`Z` + `COOH` | `643.7 / 7.08 / 129.7` | **`120 nM` / `160 nM`** (hPTP1B) | ND | Both `E` & `Z` isomers potent |
| `CHEMBL116137` | `< 0.55` | `bis(CF3)` diaryl series | `538.4 / 5.97 / 77.2` | ND | **`390 nM`** | Series PAI-1 potency floor |

*\*ChEMBL maps `CHEMBL812497` (`PMID:15177456`) to `CHEMBL1873` (tPA), but the assay directly reads **PAI-1 inhibition**.*

**SAR Takeaway:** Adding lipophilicity at the `meta-benzyloxy` exit vector during 15-PGDH optimization risks steep selectivity cliffs toward **PTP1B (`120–300 nM`, hypoglycemia/insulin-sensitization)** and **PAI-1 (`390–2,300 nM`, fibrinolysis/bleeding)**. Notably, ChEMBL's `222` sub-`10 nM` 15-PGDH inhibitors include acidic benzylidene-TZD scaffolds (`CHEMBL3403240`, `4.0 nM`; `CHEMBL1800139`, `7.2 nM`), confirming an acidic 5-membered ring is *pharmacophorically compatible* with 15-PGDH—yet distinct from the sub-nanomolar neutral benchmark `SW033291` (`Ki ≈ 0.1 nM`, `IC50 ≈ 1.5 nM`, `PMID:26068857`, `PMID:28398755`, `PMID:34641449`) and `(+)-SW209415` (`PMID:29472361`). Across all `127` oxadiazolidinediones, `CHEMBL279956` (quisqualate, `MW 189.13`, `ALogP -2.46`) showed `CYP3A4 AC50 = 1,000 nM` and `ALDH1A1 8.9 µM` (`CHEMBL168279` `CYP2C19 = 31.6 µM`), though quisqualate's amino-acid glutamate-receptor scaffold must **not** be directly equated with `CHEMBL6845` unless N-dealkylation liberates free heterocycle.

---

## 4. Structural Alerts, Reactive Metabolites & Assay-Interference Audit

- **Automated alerts:** `0` ChEMBL alerts; `0` Ro5 violations; PAINS-free. However, **automated filters miss critical heterocyclic/allylic liabilities:**
  1. **Weak `N–O` bond in `1,2,4-oxadiazolidine-3,5-dione`:** Acidic NH (`pKa` ~ `2–5`, class literature estimate; monoanion at pH 7.4) resists simple esterase hydrolysis but carries reductive/enzymatic ring-opening vulnerability (`N–O` cleavage to urea/carbamate/small fragments; mammalian metabolic precedent: herbicide methazole, `PMID:4150993`). **Zero clinical survivorship (`0/127`).**
  2. **Trisubstituted α-methylcinnamyl linker (`Ar-C(Me)=CH-CH2-N`):** Susceptible to (a) CYP epoxidation → benzylic epoxide (S9-dependent Ames/genotox risk), (b) allylic oxidation / N-dealkylation → **α,β-unsaturated aldehyde/ketone** Michael-acceptor GSH adduct (idiosyncratic DILI risk), and (c) photochemical/metabolic `E/Z` isomerization (both isomers active on PTP1B: `CHEMBL265665`/`6518`).
  3. **`O`-benzyl-`2-pyridyl` ether (`Ar-O-CH2-2-Py`):** CYP `O`-debenzylation soft spot (releases phenol + pyridine-2-methanol/picolinaldehyde) and pyridyl `N`-oxidation. Steric hindrance at `C-2` lowers heme-iron coordination vs 3-/4-pyridyl, but CYP3A4/2D6/2C9 IC50 + TDI testing remains mandatory.
  4. **Ion-channel class alert (`AS2034178`):** Astellas' clinical-era GPR40 agonist `AS2034178` (exact `1,2,4-oxadiazolidine-3,5-dione` core, discontinued in Phase 1) suppresses **`I_Na(T)` (`IC50 = 29.8 µM`)**, **`I_Na(L)` (`IC50 = 5.3 µM`)**, and `I_K(DR)` in excitable cells (`PMID:40180209`, *Neurosci Lett* 2025). Low `ALogP` (`2.21`) alone **does not clear cardiac/Nav1.5/QT risk**.
  5. **Assay interference:** Low aggregation risk at `ALogP 2.21`, but **styryl-pyridyl chromophore** requires orthogonal LC-MS `PGE2`/15-keto-`PGE2` quantification (not NADH fluorescence readout alone), detergent-sensitivity control (`0.01%` Triton X-100), and thiol-free counter-screening (confirming non-covalent reversible inhibition).

---

## 5. PK / Unbound `Cmax,u` Math & Translational Feasibility

**Clinical Comparator Context (ClinicalTrials.gov v2):** `CHEMBL6845` has `0` trials and no measured `F`, `CL`, `Vd`, `fu`, `t1/2`, or human `Cmax`. Oral 15-PGDH benchmark **MF-300** (Epirium Bio) completed Phase 1 (`NCT07613684`, healthy volunteers; secondary abstract reports SAD `75–800 mg`, MAD `75–200 mg QD × 5d`, `Tmax 1.17–2.58 h`, `t1/2 12.2–15.9 h`) and plans Phase 2 sarcopenia (`NCT07921420`, `NOT_YET_RECRUITING`, start `2027-01-01`).

Because `CHEMBL6845` is ionized at pH 7.4 (high albumin binding typical of acidic heterocycles: scenario **`fu = 0.01–0.05`**, `95–99%` PPB) and **15-PGDH `IC50` is unmeasured**, free-concentration viability is modeled across potency scenarios (`MW = 339.35 Da`, `1 µM = 339.4 ng/mL`):

| Hypothetical 15-PGDH `IC50` | Target `Cmax,u` (≈ `3× IC50`*) | Total `Cmax` @ `fu = 0.05` (`95%` PPB) | Total `Cmax` @ `fu = 0.01` (`99%` PPB) | Free Margin vs hPTP1B (`9 µM`) | Free Margin vs PAI-1 (`24 µM`) | Free Margin vs `AS2034178` `I_Na(L)` (`5.3 µM`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`10 nM`** (best-in-class) | `30 nM` (`10 ng/mL`) | `0.6 µM` (`204 ng/mL`) | `3.0 µM` (`1,018 ng/mL`) | **`300×`** | **`800×`** | **`177×`** |
| **`100 nM`** (lead threshold) | `300 nM` (`102 ng/mL`) | `6.0 µM` (`2,036 ng/mL`) | `30.0 µM` (`10,181 ng/mL`) | **`30×`** | **`80×`** | **`18×`** |
| **`1,000 nM`** (docking hit) | `3.0 µM` (`1,018 ng/mL`) | **`60 µM`** (`20,361 ng/mL`) | **`300 µM`** (`101,805 ng/mL`) | **`3×` (FAIL)** | **`8×` (FAIL)** | **`1.8×` (FAIL)** |
| **`10,000 nM`** (weak hit) | `30 µM` (`10,181 ng/mL`) | `600 µM` (infeasible) | `3,000 µM` (infeasible) | **`0.3×` (FAIL)** | **`0.8×` (FAIL)** | **`0.18×` (FAIL)** |

*\*For peak target engagement (`~75%`). Unbound margins compare target `Cmax,u` to reported biochemical `IC50`; high PPB inflates required total dose & hepatobiliary drug burden, mirroring acidic-ligand DILI precedent (`TAK-875`, `PMID:36386134`).*

**Math Conclusion:** Advancing `CHEMBL6845` without achieving **`IC50 <= 30–100 nM`** *and* confirming `fu >= 0.05` fails selectivity margins across PTP1B, PAI-1, and class Nav-channel thresholds. Moreover, **monoanionic polarity (`TPSA 90.1 Å²`)** risks OATP/OAT/MRP-mediated **hepatic uptake and low passive cell permeability** (consistent with `5%` rat hepatic-membrane PTP1B activity).

### Chronic vs Pulse Dosing — On-Target Oncology Risk
`15-PGDH` (`HPGD`) is a **validated tumor suppressor** opposing COX-2/`PGE2` signaling: lost in human colon cancer (`PMID:15574495`, `PMID:19470469`), `15-PGDH` KO drives a **`7.6×` increase in colon tumors** in *Min* mice and AOM carcinogenesis (`PMID:16880406`), acts as a lung tumor suppressor (`PMID:18593902`), and **`SW033291` promotes colon cancer liver metastasis via EMT upregulation** (`PMID:36288851`). While regenerative efficacy is compelling for muscle/cartilage/hematopoiesis (`PMID:35587945`, `PMID:40513560`, `PMID:41308124`, `PMID:43176735`), **chronic lifelong systemic dosing in older adults is high-risk**; **time-limited pulse or localized delivery** (e.g., intra-articular) is strictly preferred if a validated lead emerges.

---

## 6. Consolidated FTO & Liability Matrix

| Risk Domain | Severity | Evidence / Verification | Mitigation / Go–No-Go Gate |
| :--- | :---: | :--- | :--- |
| **Target Validation (15-PGDH)** | **CRITICAL** | `0/127` oxadiazolidinediones tested on `CHEMBL1293255`; missing `TYR151`/`SER138` contacts vs `P15428` | Direct recombinant h15-PGDH LC-MS + SPR/DSF; Go only if `IC50 <= 500 nM` reversible & A549 `PGE2 EC50 <= 1 µM` |
| **FTO / Patentability** | **HIGH** | Published prior art (`PMID:10715163`, `15177456`) blocks CoM; Wyeth patents expired; active Stanford/Epirium MoU (`WO2020252146A1`, `WO2021252936`) | Scaffold-hop NCE analog + counsel FTO claim chart & licensing review before IND-enabling spend |
| **Off-Target Selectivity Cliffs** | **HIGH** | PTP1B `9 µM` (`2.5 µM` E artifact; analogs `120–300 nM`); misannotated PAI-1 `24 µM` (analogs `390–2,300 nM`); mouse Glc/Ins drops @ `100 mg/kg/d` | Counter-screen hPTP1B (low `[E]`), TCPTP, PAI-1, 11β-HSD1/2, ALDH1A1, GPR40, mGluR; Go: `>= 100×` margin |
| **AMES / Genotox / Reactive Met.** | **HIGH** | `0` Ames data in ChEMBL; allylic styrene epoxidation & α,β-unsaturated carbonyl + `N–O` cleavage (`PMID:4150993`) | Mini-Ames (`TA98/100/1535/1537` ±S9), micronucleus, hepatocyte/GSH trapping MetID; replace alkene & test `N–O` replacement |
| **hERG / Nav1.5 / QT (CiPA)** | **MED–HIGH** | `0` hERG data; `AS2034178` (`I_Na(L) 5.3 µM`, `I_Na(T) 29.8 µM`, `PMID:40180209`) | Manual patch-clamp hERG, Nav1.5 (peak + late), Cav1.2; Go: `IC50 / Cmax,u >= 30×` |
| **DILI / Hepatic Accumulation / PPB** | **HIGH** | Acidic headgroup (`pKa ~2–5` est.) → high PPB, OATP/OAT uptake, acidic-class DILI (`PMID:36386134`) | Equilibrium dialysis PPB (`fu`), MDCK-MDR1/BCRP + OATP1B1/1B3, HepG2/primary human hepatocyte tox, CYP3A4/2D6/2C9 TDI |
| **On-Target Oncology (Chronic)** | **HIGH** | `HPGD` KO `7.6×` colon tumors (`PMID:16880406`); `SW033291` EMT/metastasis (`PMID:36288851`) | Restrict to short pulse or local delivery; screen GI dysplasia/polyps in chronic tox; exclude active/history GI malignancy |

---

## 7. Prioritized Decision Gates

1. **Immediate Experimental Gate (Cheap Kill Test):** Run orthogonal human `15-PGDH` (`P15428`) enzymatic assay (LC-MS `PGE2` + NADH, ±detergent, reversible jump-dilution) alongside human `PTP1B` (`<50 nM` enzyme), `PAI-1`, and `CYP3A4`/`2D6`/`2C9` panel. **Kill immediately** if `15-PGDH IC50 > 1 µM` or PTP1B/PAI-1 selectivity `< 30×`.
2. **MedChem Redesign Gate (Required for NCE IP & Safety):** If validated (`<= 500 nM`), **do not progress `CHEMBL6845` itself**. Replace (a) the `N–O` oxadiazolidinedione with an `N–O`-free acid bioisostere/neutral `H`-bond donor targeting `TYR151`/`SER138`, (b) the metabolically labile α-methylcinnamyl alkene with a saturated/heteroaromatic linker, and (c) optimize `fu` and solubility to hit `IC50 <= 30 nM`.
3. **Safety / Translational Gate:** Prior to *in vivo* aging studies, require negative ±S9 Ames, clean GSH trapping & human hepatocyte MetID, CiPA panel (`hERG`/`Nav1.5` `>= 30×` over `Cmax,u`), mouse PK confirming free target coverage, and an **intermittent/localized dosing paradigm** de-risking colon neoplasia.