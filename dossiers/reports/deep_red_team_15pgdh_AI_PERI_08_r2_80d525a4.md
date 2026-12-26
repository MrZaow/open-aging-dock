<!-- task_key=deep_red_team:15pgdh_AI_PERI_08:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `15pgdh_AI_PERI_08` (Round 2)

**Verdict:** `DOWNGRADE_RISK` *(from `PROMISING_NOVEL`)*  
**Target:** Human 15-hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH` / `HPGD`, `UniProt:P15428`, `CHEMBL1293255`)  
**Candidate:** `AI_PERI_08` — `4-((1-(4-hydroxy-1H-indole-2-carbonyl)piperidin-4-yl)methyl)benzoic acid`  
**SMILES:** `O=C(O)c1ccc(CC2CCN(C(=O)c3cc4c(O)cccc4[nH]3)CC2)cc1`  
**Calculated Physicochemical Profile:** Formula `C22H22N2O4` | `MW = 378.43 Da` (exact `378.1580`) | Ertl `TPSA = 93.63 Å²` (confirmed: `CHEMBL124873` `56.33` + `COOH` `37.30`) | `HBD = 3`, `HBA = 3` (Lipinski `N+O = 6`) | `RotB = 4` | `HA = 28` | Aromatic rings `3` (total `4`) | `QED = 0.6457` | Est. `cLogP ≈ 3.5–3.97` (`CHEMBL124873` `ALogP = 3.97`), `pKa(COOH) ≈ 4.2` → **99.94% mono-anionic at pH 7.4**, `cLogD7.4 ≈ 0.30–0.77` | Apparent docking `LE = 0.392 kcal/mol/HA` (non-experimental).  
**External Database Status:** `0` PubMed hits for exact novelty query; PubChem REST returned `HTTP 429` (exact CID unverified); `0` ClinicalTrials.gov records for `AI_PERI_08` or `SW033291`; ChEMBL contains **0 exact matches** and **0 close analogs (`≥ 0.45` Tanimoto) with 15-PGDH activity**. *(Class benchmark: `MF-300` has `NCT07613684` [Phase 1, completed] and `NCT07921420` [Phase 2b, not yet recruiting].)*

---

## 1. Executive Red-Team Summary

The prior-round novelty score (`max_tanimoto = 0.2564`) reflects **on-target novelty versus `CHEMBL1293255` actives only**, NOT chemical novelty across ChEMBL. A global ChEMBL similarity screen immediately reveals a **critical hidden off-target flag (`0.843` Tanimoto)**: **`CHEMBL124873`** (`(4-benzylpiperidin-1-yl)(4-hydroxy-1H-indol-2-yl)methanone`) is a **16–18 nM NR2B-selective NMDA receptor antagonist** (`CHEMBL311` / `GRIN1-GRIN2B`, `PMID:14552795`, `PMID:17290978`). While adding *para*-COOH should suppress CNS penetration (`99.94%` ionized, `TPSA = 93.63 Å²`), **no carboxylic acid analogs were ever tested in that NR2B SAR**, whereas *para*-F (`CHEMBL373891`, `IC50 = 90 nM`) is tolerated — leaving **unquantified NR2B off-target risk** (peripheral, vascular, renal, or aged/inflamed-BBB leak).

On IP, **no direct `PATENT_BLOCK` was confirmed** (core 15-PGDH estates cover thienopyridines, azaindole/benzimidazole-5/6-carboxamides, and quinoxalines; Gedeon Richter's indole-2-carboxamide NR2B filings are largely expired prior art). However, **method-of-use and broad Markush FTO review** remains mandatory (`US-11345702-B1` / `WO2021151014A1`, `WO2025042785A1`). Compounded by **4-hydroxyindole oxidative bioactivation/glucuronidation**, **acyl-glucuronide/OATP/OAT DDI liabilities**, **missing catalytic/lid contacts (`SER138`, `TYR151`, `TYR217`)**, a **`2.31 Å` vs `1.224 Å` RMSD discrepancy**, **zero experimental potency/ADME/hERG data**, and **15-PGDH colon tumor-suppressor oncology risk** (`PMID:16880406`), `AI_PERI_08` must be downgraded to **`DOWNGRADE_RISK`** pending gating experiments.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

| Patent / Publication | Assignee / Origin | Priority / Year | Chemotype / Scope | Overlap & FTO Assessment for `AI_PERI_08` |
| :--- | :--- | :--- | :--- | :--- |
| **`WO2013158649A1`**, **`US-9789116-B2`** (`CHEMBL5726493`), **`US-9790233-B2`** (`CHEMBL5726509`), **`US-10301320-B2`** (`CHEMBL5727011`), **`US-10869871-B2`** (`CHEMBL5728183`) | Case Western / Rodeo Tx (acq. Amgen) | 2013–2020 | Thienopyridine sulfoxides (`SW033291`, `CHEMBL4061483` `IC50 = 1.23–2.53 nM`; `(+)-SW209415`, `PMID:28398755`, `PMID:29472361`) | **Low CoM risk** (distinct bicyclic thioether/sulfoxide core). Note: *para*-COOH analog `CHEMBL4070888` retains `IC50 = 3.4 nM` on 15-PGDH. |
| **`US-11345702-B1`** (`CHEMBL5729136`, filed 2021-09-24, granted 2022-05-31) / **`WO2021151014A1`** | Myoforte Therapeutics, Inc. (Epirium-linked) | 2021–2022 | 5,6-bicyclic N-aryl pyrrolopyridine / benzimidazole / imidazopyridine-5/6-carboxamides + piperidine amides (`CHEMBL5856725` `IC50 = 0.6 nM`; **`MF-300`**, CAS `2673403-86-4`, `IC50 = 1.6 nM`) | **Moderate FTO risk — claim chart required.** `AI_PERI_08` uses inverted `indole-2-carboxamide`, lacks N1-aryl, and bears 4-(4-carboxybenzyl)piperidine (0/129 `US-11345702-B1` ChEMBL hits are 4-OH-indole or COOH). Broad Markush/method claims still warrant counsel review. |
| **`WO2025042785A1`** | Epirium Bio, Inc. | 2025 | Methods & dosing regimens for 15-PGDH inhibitors (incl. `MF-300`) | **Moderate MoU risk** for sarcopenia/aging dosing indications; check claim breadth against non-`MF-300` scaffolds. |
| **`WO2020160151A1`** | 15-PGDH inhibitor filings | 2020 | Broad 15-PGDH small-molecule inhibitors | **Open FTO gap** — full national-phase claims not retrievable via public web search; verify in Espacenet/Derwent. |
| `PMID:36322935` (`CHEMBL5214995`, no patent ID in ChEMBL) | UT Southwestern / Case Western | 2022 | Quinoxaline amides (`SW222746`, `IC50 = 3 nM`; *para*-COOH `CHEMBL5219440`, `IC50 = 1.7 nM`) | **Low CoM risk** (6,6-quinoxaline core), but validates solvent-exposed **COOH tolerability** on 15-PGDH. |
| **`WO02/34718`**, **`HU0401523`** / **`WO2006/010965`** / **`US20090048303`** | Gedeon Richter Ltd. | 2002–2009 | Indole-2-carboxamides & carboxamidines as NR2B NMDA antagonists (`PMID:14552795`, `PMID:17290978`) | **Prior art, NOT live 15-PGDH block** (~20-yr term expired/expiring ~2022–2026). Critical **novelty/obviousness & off-target** flag; verify `4-carboxybenzyl` is not exemplified. |

*Verdict rationale on IP:* Not classified as `PATENT_BLOCK` because no exact or clearly infringed CoM claim was identified; however, **FTO is not cleared** until counsel audits `WO2021151014A1`, `WO2020160151A1`, `US-11345702-B1`, and `WO2025042785A1`.

---

## 3. ChEMBL Close-Analog Selectivity & SAR (`≥ 0.70` Tanimoto + Neighborhood)

Global ChEMBL similarity search returned **38 compounds at `≥ 0.50` Tanimoto**, **6 at `≥ 0.60`**, and **1 at `≥ 0.70`**: **`CHEMBL124873` (`0.843`)**. **Zero** hits had `CHEMBL1293255` (15-PGDH) data, and **zero** of 13 tested close analogs had `CHEMBL240` (hERG) data in ChEMBL.

| ChEMBL ID | Tanimoto | Scaffold Diff. vs `AI_PERI_08` | Verified Target & Potency | Reference |
| :--- | :---: | :--- | :--- | :--- |
| **`CHEMBL124873`** | **`0.843`** | **Lacks only `para-COOH`** | **NR2B (`CHEMBL311`/`GRIN2B`) `IC50 = 16 nM` (func.), `18 nM` (bind.), `39 nM` (Ca²⁺)** | `PMID:14552795`, `PMID:17290978` |
| `CHEMBL126929` | `0.667` | 4,6-diOH-indole, no COOH | NR2B `IC50 = 6.0 nM` (bind.), `6.5–10.0 nM` (func.) | `PMID:14552795`, `PMID:17290978` |
| `CHEMBL373977` | `0.667` | 4-NH2-indole, no COOH | NR2B `IC50 = 4.3 nM` (func.), `12.0 nM` (bind.) | `PMID:17290978` |
| `CHEMBL231791` | `0.632` | 4-quinolone, no COOH | NMDA `4.5%` / NR2A `1.1%` inh. (weak) | `PMID:17074483` |
| `CHEMBL373890` | `0.623` | 4-NHBn-indole, no COOH | NR2B `IC50 = 47 nM` (func.), `191 nM` (bind.) | `PMID:17290978` |
| `CHEMBL220441` | `0.594` | 4-NHSO2Me-indole, no COOH | NR2B `IC50 = 119 nM` (func.), `215 nM` (bind.) | `PMID:17290978` |
| `CHEMBL123908` | `0.593` | 7-OH-indole, no COOH | NR2B `IC50 = 77–165 nM` (func.), `380 nM` (bind.) | `PMID:14552795`, `PMID:17290978` |
| `CHEMBL231792` | `0.590` | 6-OH-quinolone, no COOH | NMDA `IC50 = 9.1 nM` (NR2A `8.9%` inh.) | `PMID:17074483` |
| `CHEMBL219987` | `0.581` | Pyrazoloindole, no COOH | NR2B `IC50 = 5.0 nM` (bind.), `20 nM` (func.) | `PMID:17290978` |
| `CHEMBL1518025` | `0.574` | 4,6-diMe-indole, no COOH | Promiscuous qHTS: `TXNRD1` `501 nM`, Tau `3.55 µM`, HepG2 `4.47 µM`, `TDP1` `18–29 µM`, `IDH1` `23 µM`, `GLP-1R` `28 µM` | `CHEMBL1201862` |
| `CHEMBL333936` | `0.567` | 6-OH-indole (`6a`), no COOH | NR2B `IC50 = 12–20 nM` (orally active, mouse formalin) | `PMID:14552795`, `PMID:17290978` |
| `CHEMBL373891` | *(para-F)* | 6-OH-indole + **`para-F`** | NR2B `IC50 = 90 nM` (*para*-subst. tolerated!) | `PMID:17290978` |
| `CHEMBL5219440` | *(ref)* | Quinoxaline amide + **`para-COOH`** | **15-PGDH `IC50 = 1.7 nM`** | `PMID:36322935` |
| `CHEMBL4070888` | *(ref)* | Thienopyridine + **`para-COOH`** | **15-PGDH `IC50 = 3.4 nM`** | `PMID:28398755` |

**Key Structural & Binding-Site Audit:**
1. **NR2B neutral pharmacophore:** Unlike classic basic-amine ifenprodil blockers, Gedeon Richter proved that **neutral tertiary indole-2-carboxamides** hit NR2B at `4–18 nM`. Adding *para*-COOH may cause electrostatic clash in the hydrophobic benzyl pocket, **but** zero COOH analogs were tested in `CHEMBL1136340`/`CHEMBL1142862`; experimental `NR2B`/`GRIN2B` IC50 is mandatory.
2. **Active-site coverage & MD discrepancy:** Reported contact list (`ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`) engages substrate-pocket residues (`GLN148`, `ALA140`) and the dynamic lid hinge **`PHE185`** (`PDB:8CVN`, `PMID:36774348`), **but omits the SDR catalytic tetrad (`SER138`, `TYR151`, `LYS155`; `PDB:2GDZ`) and second lid-closing hinge `TYR217` (`PDB:8CVN`)**. Furthermore, `md_rmsd_mean_A = 2.31 Å` contradicts `prior_reason` (`"GPU a 1.224 A"`) — clarify ligand-fit vs backbone RMSD before trusting stability.

---

## 4. Structural Alerts, Reactive Metabolites, Assay Interference & Liability Matrix

| Liability Domain | Risk Level | Mechanistic Evidence & Specific Flag | Required Mitigation / Assay |
| :--- | :---: | :--- | :--- |
| **NR2B / `GRIN2B` Off-Target** | **HIGH** | `CHEMBL124873` (`0.843` Tanimoto) `IC50 = 16–18 nM` (`PMID:17290978`). Non-BHE design reduces CNS risk, but peripheral/leaky-BBB exposure remains unquantified. | `GRIN1/GRIN2B` binding & functional Ca²⁺ assay (target `IC50 > 10 µM` or `>100×` margin) + brain/plasma `Kpu,u`. |
| **4-Hydroxyindole Bioactivation** | **MOD-HIGH** | Electron-rich phenol-indole can undergo CYP/peroxidase oxidation to electrophilic **quinone-imine / o-quinone** intermediates → GSH depletion/adducts; rapid Phase II **O-glucuronidation/sulfation** (high first-pass CL, short `t1/2`). | HLM/HHep stability + GSH/KCN trapping (LC-MS/MS); test bioisostere/H-bond replacements (e.g., 4-F, 4-CN, indazole, azaindole). |
| **Acyl Glucuronide / DILI** | **MODERATE** | `para-COOH` forms `1-β-O-acyl glucuronide`. Benzoic-acid esters are typically *more* stable than arylacetic NSAIDs (benzoic `t1/2 ≈ 125 min` at pH 7.4/37 °C; `PMID:19105593`, `PMID:16713308`), yet require verification. | Acyl-glucuronide degradation `t1/2` (`>4 h` low risk) + HSA covalent binding + HepG2/BSEP/mitochondrial tox. |
| **hERG / QT Prolongation** | **LOW-MOD** | No basic amine (favorable vs cationic amphiphiles), **but** 3-ring aromatic scaffold and **0** hERG datapoints exist in ChEMBL for all 13 close analogs. | Automated + manual hERG patch clamp (`IC50 > 30 µM`; `IC50/Cmax,u > 30–100×`) + Cav1.2/Nav1.5. |
| **AMES / Genotoxicity** | **LOW-MOD** | Simple hydroxyindoles generally lack classic nitro/aryl-amine Ames alerts, but oxidized quinone metabolites warrant S9 testing. | Mini-Ames (`±S9`, TA98/TA100/TA1535/TA1537) + MNT. |
| **Transporters & Elderly DDI** | **MODERATE** | Mono-anion at pH 7.4 (`99.94%`, `cLogD7.4 ≈ 0.3–0.8`) → risk of low/variable passive absorption (`F%`), **OATP1B1/1B3** hepatic uptake, **MRP2/BCRP** biliary efflux, and **OAT1/OAT3** renal DDIs (statins, NSAIDs, diuretics). | Caco-2/MDCK efflux + OATP1B1/1B3/OAT1/OAT3 inhibition panel + human `fu`. |
| **PAINS / Assay Artifacts** | **LOW-MOD** | No rhodanine/TZD (unlike early `CHEMBL1800139`, `IC50 = 8 nM`). However, 4-OH-indole auto-oxidation/redox quenching can confound NAD⁺/NADH-coupled optical SDR assays. | Orthogonal **LC-MS/MS PGE₂ depletion** assay + `0.01%` Triton X-100 aggregation check + DTT/catalase sensitivity. |
| **SDR Paralog Selectivity** | **MODERATE** | SDR superfamily homology raises off-target risk (`HSD17B`, `CBR1`, `DHRS`, `15-PGDH` orthologs; `PMID:43176735`). | Panel counter-screen (`HSD17B1/2/4`, `CBR1`, `AKR1C3`, `COX-1/2`). |
| **On-Target Oncology Risk** | **HIGH (Class)** | `15-PGDH` is an *in vivo* **colon tumor suppressor** (`PMID:16880406`); sustained PGE₂ elevation raises adenoma/angiogenesis/tumor-promotion concerns (`PMID:43176735`). | Restrict to **intermittent/pulsatile** or localized regimens (e.g., OA intra-articular, `PMID:41308124`), GI/neoplasia exclusion & long-term rodent bioassay. |

---

## 5. Translational PK, Free-Concentration (`Cmax,u`) Math & Dosing Feasibility

**Class Clinical & Preclinical Benchmarks (No experimental PK/IC50 exists for `AI_PERI_08`):**
- **`SW033291`** (`PMID:26068857`, `PMID:28398755`): `Ki,app ≈ 0.1 nM`, `IC50 ≈ 1.5 nM`, cell `EC50 ≈ 75 nM`; `cLogP ≈ 5.8` (high PPB, poor solubility); `10 mg/kg IP` ~doubles mouse tissue PGE₂ at 3 h; early analogs suffer rapid microsomal clearance (`t1/2 ~7.3 min` RLM).
- **`(+)-SW209415`** (`PMID:29472361`): 10,000× higher aqueous solubility, cell `EC50 ≈ 10 nM`, chronic high-dose mouse tolerability w/o xenograft acceleration.
- **`SW222746`** (`PMID:36322935`): `IC50 = 3 nM`, orally bioavailable quinoxaline amide.
- **`MF-300`** (Epirium, `PMID:43176735`, `NCT07613684`, `NCT07921420`): `IC50 = 1.6 nM`, `Tmax = 1.17–2.58 h`, `t1/2 = 12.2–15.9 h` (supports QD oral dosing); Phase 1 completed (`N = 100`, no SAEs, urinary PGE₂↑/PGE-MUM↓); Phase 2b sarcopenia (`≥65 yr`, `N = 225`) evaluates **`75 mg` and `200 mg` QD × 24 weeks** (5xCST primary endpoint). Note: public literature did not report human `Cmax,u` for `MF-300` or exact mouse `Cmax,u` for `SW222746`.

**Sensitivity Analysis — `AI_PERI_08` Free Concentration (`MW = 378.43 Da`; `100 ng/mL = 264.25 nM`):**  
*Equation:* `Cmax,u [nM] = (Cmax [ng/mL] / 378.43) × 1000 × fu`

| Hypothetical `Cmax,tot` | `Cmax,tot` (nM) | `fu` *(anionic)* | **`Cmax,u` (nM)** | `Cmax,u / IC50` (`10 nM`) | `Cmax,u / IC50` (`50 nM`) | **Margin vs `CHEMBL124873` NR2B (`18 nM`)** | **Margin if NR2B attenuated to `1 µM`** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `50 ng/mL` | `132.1` | `0.01` | **`1.32 nM`** | `0.13×` | `0.03×` | `13.6×` | `757×` |
| `50 ng/mL` | `132.1` | `0.05` | **`6.61 nM`** | `0.66×` | `0.13×` | **`2.7×`** | `151×` |
| `200 ng/mL` | `528.5` | `0.05` | **`26.4 nM`** | `2.64×` | `0.53×` | **`0.68×` (FAIL)** | `37.8×` |
| `1000 ng/mL` | `2642.5` | `0.05` | **`132.1 nM`** | `13.2×` | `2.64×` | **`0.14×` (FAIL)** | **`7.6×` (FAIL)** |
| `5000 ng/mL` | `13212.5` | `0.05` | **`660.6 nM`** | `66.1×` | `13.2×` | **`0.03×` (FAIL)** | **`1.5×` (FAIL)** |

*Required total `Cmax` for `Cmax,u = 5× IC50` (~83% occupancy if `IC50 ≈ Ki`):* At `fu = 0.02`, an `IC50` of `2 / 10 / 50 nM` requires **`189 / 946 / 4730 ng/mL`**, respectively (`76 / 378 / 1892 ng/mL` at `fu = 0.05`). Because clinical 15-PGDH leaders achieve **`IC50 = 0.6–3 nM`**, `AI_PERI_08` must demonstrate **single-digit nM potency** *and* **`>100×` NR2B selectivity** to be translationally competitive.

**Chronic vs Pulse Feasibility:** Given `15-PGDH`'s colon tumor-suppressor biology (`PMID:16880406`), **lifelong continuous blockade is inappropriate**. Favor **pulsatile/intermittent oral regimens** (e.g., 1–2×/wk or cyclical 4–12-wk blocks with GI/polyp screening) or **local depot delivery** (e.g., OA cartilage, `PMID:41308124`). Notice that for a `para-COOH` compound, **ester prodrug** conversion could mask poor oral `F%` only *if* CNS/NR2B exposure (`Kpu,u`) stays negligible.

---

## 6. Go / No-Go Gating Experiments

1. **Orthogonal potency & mechanism:** Recombinant human `15-PGDH` LC-MS/MS `PGE₂` turnover (`IC50/Ki` target **`≤ 20 nM`**) + `A549` cellular `PGE₂` `EC50` (`≤ 200 nM`) + detergent/redox controls; reconcile `1.224 Å` vs `2.31 Å` MD RMSD and inspect `SER138`/`TYR151`/`TYR217` distances.
2. **NR2B / SDR selectivity gate:** `GRIN1/GRIN2B` radioligand & functional Ca²⁺ (`IC50 ≥ 10 µM`, **`≥100×` over 15-PGDH**) + `HSD17B`, `CBR1`, `COX-1/2`.
3. **Bioactivation & ADME gate:** Human/mouse `fu`, HLM/HHep `t1/2`, **4-OH-indole GSH trapping**, **`para-COOH` acyl-glucuronide `t1/2` (`>4 h`)**, Caco-2/OATP1B1/1B3/OAT1/OAT3, and Mini-Ames (`±S9`) + hERG patch clamp (`IC50 > 30 µM`).
4. **Formal IP gate:** Claim-chart review of `US-11345702-B1` / `WO2021151014A1`, `WO2020160151A1`, and `WO2025042785A1` (plus confirmation that `WO02/34718` & `WO2006/010965` do not disclose exact prior-art analogs).