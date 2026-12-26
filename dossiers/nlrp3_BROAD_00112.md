# OpenAgingLab Tier 1 Primary Audit: 9-Aminocamptothecin (`BROAD_00112`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY`)  
**Target:** NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`, *Homo sapiens*)  
**Compound:** 9-Amino-20(*S*)-camptothecin (9-AC; `CHEMBL274070`, `CID 72402`, `DB12515`, `CHEBI:80755`, `UNII: 5MB77ICE2Q`, `NSC-603071`, `IDEC-132`, `DTXSID10873202`, CAS `91421-43-1`)

---

## 1. Executive Summary

9-Aminocamptothecin (9-AC) is a discontinued Phase 2 investigational cytotoxic antineoplastic and potent eukaryotic DNA topoisomerase I (TOP1) poison (`CHEMBL1781`), **not** a viable aging/inflammaging repurposing candidate for NLRP3. Although rigid pentacyclic docking produces a favorable score (`consensus = -9.378 kcal/mol`, MD `STABLE_BINDER`, `RMSD = 1.589 Å`, `E_int = -30.47 kcal/mol`), 9-AC fails translationally on **every critical axis**:

1. **Catastrophic clinical safety & genotoxicity:** Phase II trials documented 27–61% Grade 4 neutropenia, 21–38% Grade 3/4 thrombocytopenia, 29% severe GI toxicity, hepatotoxicity, and **treatment-related deaths** (up to 6.3% fatal toxicity in mCRC, `PMID:11042563`). Clinical development was discontinued (`PMID:11234891`).
2. **Inverted free-concentration window (>4,000×–14,500× shortfall):** Severe human plasma protein binding (`fu = 0.003`, `PMID:18426954`) and rapid lactone ring hydrolysis (`t1/2 = 25 min`, leaving only 4% active lactone at equilibrium with HSA, `PMID:23791639`) restrict human unbound active lactone `Css,u` to `2.7–31.8 pM` at MTD — **~4,200× to 49,500× below** the docking-implied consensus `Kd` (`133.6 nM` at 298 K; `246.5 nM` at 310 K).
3. **Confounded HTS hit, no validated NLRP3 pharmacology:** Zero peer-reviewed papers link 9-AC directly to NLRP3, and ChEMBL has `0` NLRP3 bioactivities. PubChem primary screen `AID 743279` flags 9-AC "Active" at 11.5–57.5 µM in 16-h THP-1 cells, but lacks a fitted AC50/curve class and operates >100× above human TOP1/myeloid cytotoxic concentrations (`90–110 nM`).

---

## 2. Chemical Identity, Stereochemistry & Computational Pose Audit

| Property | Value | Source |
| :--- | :--- | :--- |
| Formula / MW | `C20H17N3O4` / `363.37 g/mol` (PubChem `363.4`) | `CHEMBL274070` / `CID 72402` |
| Stereoisomer / InChIKey | Active 20(*S*)-enantiomer; `FUXVKZWTXQUGMW-FQEVSTJZSA-N` | Verified match to task SMILES |
| Related Isomers (do not conflate) | Racemate `CHEMBL315269` (`-UHFFFAOYSA-N`); regioisomer `CHEMBL564390` (`WGGXVZAZNGAZAD-FQEVSTJZSA-N`) | ChEMBL |
| Lipophilicity / Polarity | `ALogP = 1.66` (ChEMBL) / `XLogP = 0.3` (PubChem); `TPSA = 107.44 Å²` / `106 Å²` | `CHEMBL274070` / `CID 72402` |
| Ro5 / Drug-likeness | HBD `2`, HBA `7` (ChEMBL) / `6` (PubChem), RTB `1`, HA `27`, Ro5 violations `0`, QED `0.39` | `CHEMBL274070` |
| Aqueous Solubility | **`6.0 µg/mL` (`16.5 µM`) at pH 4.0**; **`0.06 mg/kg` (~`0.06 µg/mL`, `0.17 µM`) at pH 7.0** | `CHEMBL274070` |
| Implied Docking `Kd` (`-RT ln Kd`) | Consensus `-9.378 kcal/mol`: **`133.6 nM` (298 K) / `246.5 nM` (310 K)**; `conf1` (`-10.024`): `44.9 / 86.4 nM`; `conf2` (`-8.733`): `396.9 / 702.0 nM` | Calculated |
| Ligand Efficiency / LLE | `LE = 0.347 kcal/mol/HA` (27 HA); `pKd(298 K) = 6.87`; `LLE = 5.21` (ALogP) / `6.57` (XLogP) | Calculated |
| Novelty / Tanimoto | `max_tanimoto = 0.1798` vs. known NLRP3 inhibitors | Task JSON |

**Structural Critique:** The docked residue footprint (`ALA227_A, ALA228_A, ARG578_A, ILE411_A, MET661_A, PHE575_A, PHE579_A, PRO352_A, THR439_A, THR524_A`) targets the NLRP3 NACHT domain intramolecular-glue allosteric cleft resolved in `PDB:7ALV` (2.835 Å X-ray, `PMID:34687713`, DOI `10.1016/j.jmb.2021.167309`) and `PDB:7PZC` (3.9 Å cryo-EM CRID3 decamer; active disk `PDB:8EJ4`, 3.4 Å). Rigid, planar pentacyclic heteroaromatic scaffolds (`RTB = 1`, 3 aromatic rings, complexity `775`) frequently yield inflated docking/interaction scores in aromatic-hydrophobic pockets (`PHE575`/`PHE579`/`ILE411`/`MET661`). Crucially, modeling used the intact neutral **lactone**, ignoring that at physiological pH with HSA **~96% hydrolyzes to the anionic ring-opened carboxylate** (`PMID:23791639`), abolishing neutral-state binding geometry.

---

## 3. Literature Novelty & Pharmacology (ChEMBL / EuropePMC / PubChem)

- **EuropePMC direct novelty:** `0` hits for `(TITLE:"9-aminocamptothecin" OR ABSTRACT:"9-aminocamptothecin") AND (NLRP3 OR inflammasome OR pyroptosis OR "IL-1beta" OR "caspase-1" OR cGAS OR STING OR senescence)`.
- **ChEMBL NLRP3 (`CHEMBL1741208`, 1,334 IC50 entries):** `0` records for `CHEMBL274070` (of `214` total bioactivities). Reference comparators: **MCC950/CRID3 (`CHEMBL3183703`)** `IC50 = 5.0–8.1 nM` (`pChEMBL 8.09–8.30`, human MDM/THP-1 IL-1β); **dapansutrile (`CHEMBL3989943`, Phase 2)** `IC50 = 1,000 nM` (human MDM LPS/nigericin).
- **PubChem `AID 743279` HTS Red Flag:** In NCGC's 1,536-well IL-1β AlphaLISA primary screen (3,000 THP-1 cells/well, LPS 250 ng/mL + ATP 1.25 mM, 16-h exposure, glyburide control), `CID 72402` (`SID 26725257`, `MLS000728575-01`) was called `Active` (score `95`, Max Response `-112.19%`, `-75.18%` at `11.50 µM`, `-112.19%` at `57.50 µM`). However, **no AC50/LogAC50, Hill slope, R², or curve class** is reported, and `CID 72402` was not returned in summary `AID 743278` (HTTP 404). Because 11.5–57.5 µM for 16 h is **>100×–500× above** 9-AC's Top1 cleavage-complex and marrow cytotoxic potency (`90–110 nM`), apparent IL-1β suppression is almost certainly a **cytotoxicity / cell-loss / transcriptional-arrest artifact**.
- **Camptothecin (`CHEMBL65`) Class Paradox:** `PMID:35579890` (*FASEB J* 2022, DOI `10.1096/fj.202100713rr`) showed parent CPT reduced Top1 levels, NLRP3 activation, and pyroptosis in a mouse spinal cord injury model (indirect transcriptional/Top1 effect). Conversely, `PMID:28968864` (*Carcinogenesis* 2017, DOI `10.1093/carcin/bgx100`) demonstrated CPT-induced DNA double-strand breaks trigger an **ATM → autotaxin (ATX) → LPA → NLRP3/DSB amplification loop** in human lung epithelial cells. Thus Top1 poisons can *provoke* DNA-damage-driven NLRP3 inflammation.
- **Primary On-Target & Toxicity Potencies (`CHEMBL274070`):**
  - **DNA Topoisomerase I (`CHEMBL1781`, MoA `INHIBITOR`, `mec_id 9305`):** Cleavage-complex `IC50 = 110 nM` (`pChEMBL 6.96`, HL-60 cells, `CHEMBL1126797`, `PMID:8410981`); calf-thymus `CC50 = 900 nM` (`CHEMBL1125761`, `PMID:1846923`); SV40 DNA relaxation `IC50 = 1,800 nM` (`CHEMBL1129891`, DOI `10.1016/S0960-894X(97)00105-4`); in vitro `IC50 = 4,200 nM` (`CHEMBL1128997`, DOI `10.1016/0960-894X(96)00083-2`).
  - **Human Myeloid Progenitors (CFU-GM):** **`IC50 = 90 nM`, `IC90 = 700 nM`** (`CHEMBL1687926`, `PMID:21341674`, DOI `10.1021/jm101354u`). Human CFU-GM is **5.9–11× more sensitive** (synthetic `11×`, racemate `21×`) than murine CFU-GM (`PMID:9054963`).
  - **Cytotoxicity Threshold:** Human cancer lines (MCF-7, MGH-U1, HT-29) show killing above **`2.7 nM`** with prolonged exposure (`C^n·t = k`, `0.30 < n < 0.85`; `PMID:11205905`). Note 9-AC also forms as an active metabolite of oral 9-nitrocamptothecin/rubitecan (`CHEMBL77305`, `PMID:16205924`).
  - **Top1 SAR Warning:** The 20(*S*) α-hydroxy-δ-lactone and planar quinoline-pyridone scaffold are essential for Top1 poisoning; 20(*R*) inversion or lactone opening eliminates Top1 activity (`PMID:8410981`, `PMID:7766631`).

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Free-Concentration Math

| PK / ADME Parameter | Value / Finding | Species / Regimen | Citation |
| :--- | :--- | :--- | :--- |
| Oral Bioavailability (`%F`) | **Colloidal dispersion:** poor & erratic (`AUC vs dose r² = 0.07`, `Cmax r² = 0.38`) | Human, `0.2–0.68 mg/m²/d × 5d` PO | `PMID:9619763` |
| Oral Bioavailability (`%F`) | **PEG-1000 oral:** `~48%` bioavailability; RP2D `0.84 mg/m²/d` (`~1.51 mg/d`); DLT at `1.1 mg/m²/d` (`~1.98 mg/d`) | Human, QD × 7–14d q21d | `PMID:10561279` |
| Lactone Stability | `t1/2 = 25 min` (PBS pH 7.4, 37 °C); **`4%` lactone at equilibrium + HSA** (`0.30 h` w/o, `0.39 h` w/ HSA in `CHEMBL1127496`) | In vitro / HSA | `PMID:23791639`, `PMID:8289200` |
| Plasma Lactone Fraction | `10.8% ± 3.6%` (pediatric IV steady-state); `26% ± 7%` (primate IV) | Human / NHP | `PMID:9667269`, `PMID:9554590` |
| Unbound Fraction (`fu`) | **`0.003` (99.7% protein bound)** | Human IV database (670 drugs) | `CHEMBL1614632`, `PMID:18426954` |
| `CL` / `Vdss` / `MRT` / `t1/2` | `CL = 6.5 mL/min/kg` (`27.3 L/h`, `15.2 L/h/m²`); `Vdss = 2.2 L/kg`; `MRT = 5.6 h`; `t1/2 = 7.0 h` (ped. `7.1–8.1 h`; early 2-comp. terminal `36 h`) | Human IV | `PMID:18426954`, `PMID:9667269`, `PMID:9815982` |
| Steady-State Total Plasma | `76.5 nM` (`27.8 ng/mL`) no anticonvulsants vs. `25.3 nM` (`9.2 ng/mL`) on enzyme inducers | Human 72-h CVI (`850 µg/m²/24h`) | `PMID:9654111` |
| Steady-State Lactone Plasma | `0.89–10.6 nM` (`0.32–3.85 ng/mL`; target `≥10 nM` in 24-h CVI) | Human Phase I CVI | `PMID:8648379`, `PMID:9508199` |
| Hepatic Metabolism | **CYP3A4 hydroxylation** (major) to M1 (dihydroxy) & M2 (monohydroxy); minor CYP1A1; inhibited by ketoconazole/troleandomycin | HLM / rCYP | `PMID:24889073` |
| Biliary Excretion / Efflux | Biliary: `17.7 ± 2.59%` parent (60 min rat liver). Strong **BCRP/ABCG2** substrate (WT & R482T; 120× res. MCF7/MX); mild P-gp (~10×) | Rat liver / cell lines | `PMID:24889073`, `PMID:12810652`, `PMID:7664272`, `PMID:8086668` |
| BBB / CNS Penetration | **Very poor:** `AUC(CSF):AUC(plasma) = 3.5 ± 2.1%` (vs. `32%` topotecan, `14 ± 3%` irinotecan lactone) | Nonhuman primate IV | `PMID:9554590` |

**Explicit Free-Concentration Math (MW `363.37 g/mol`, `fu = 0.003`):**
- **72-h IV MTD (total drug, `PMID:9654111`):** `Css,total = 76.5 nM` → `Css,u,total = 76.5 × 0.003 = 0.230 nM` (**580× below** consensus `Kd = 133.6 nM` at 298 K; **1,070× below** `246.5 nM` at 310 K). Corrected for 4% active lactone at HSA equilibrium (`PMID:23791639`): `Css,u,lactone ≈ 0.0092 nM` (`9.2 pM`; **14,500× below** `Kd`).
- **Measured plasma lactone `Css` (`PMID:8648379`):** `0.89–10.6 nM` → applying `fu = 0.003` gives **`Css,u,lactone = 0.0027–0.0318 nM` (`2.7–31.8 pM`)**, yielding `Css,u / Kd = 0.00002–0.00024` (**4,200× to 49,500× shortfall**). Even in a conservative sensitivity check assuming lactone-specific `fu = 0.10`, `Css,u = 0.09–1.06 nM` remains **126×–1,485× below** consensus `Kd`.
- **Delivery Workarounds Insufficient:** Although PEG-1000 (`PMID:10561279`), low-pH liposomes, glucuronide prodrugs (`9ACG`, 80–4,000× solubility at pH 4; `PMID:10479293`, `PMID:12085215`), and HPMA colon-specific conjugates (`PMID:16290118`, `PMID:17150276`) improve solubility or lactone delivery, **none eliminate systemic Top1 myelotoxicity**; raising systemic exposure to engage NLRP3 would be universally lethal.

---

## 5. Clinical Safety, Trials Audit & Regulatory Status

- **Regulatory / Class Boxed Warnings:** 9-AC is **not FDA-approved** (OpenFDA 404; ChEMBL `max_phase = 2`, `bbw = 0` solely because unapproved). Approved camptothecin analogs carry FDA **Boxed Warnings**: **topotecan** (`CHEMBL84`/`CHEMBL1607`, `oral = True`, `bbw = 1`) — *MYELOSUPPRESSION*; **irinotecan** (`CHEMBL3989514`, `bbw = 1`) — *DIARRHEA (life-threatening early/late) and MYELOSUPPRESSION*.
- **ClinicalTrials.gov Audit:** 10 genuine completed oncology trials (1995–1999): Phase 2 `NCT00001427`, `NCT00002635`, `NCT00002671`, `NCT00002745`, `NCT00003154`, `NCT00003192`, `NCT00003523`, `NCT00003551`; Phase 1 `NCT00003548`, `NCT00251368`. **Data-hygiene exclusion:** `NCT02646189` (`REP 2139 / REP 9AC'`) and `NCT02646163` (`REP 2055 / REP 9AC`) are unrelated HBV nucleic acid polymers (keyword collision).
- **Phase II Toxicity & PK/PD Severity:**

| Safety Domain | Verified Clinical / Preclinical Evidence |
| :--- | :--- |
| Myelosuppression / Lethality | GOG ovarian (`PMID:15589582`, n=56): Gr 3/4 neutropenia **46%**, leukopenia **37%**, anemia **25%**, thrombocytopenia **21%**, **1 possible treatment-related death**. NCCTG mCRC (`PMID:11042563`, n=48): Gr 4 neutropenia **61%** (72-h CVI) / **11%** (120-h CVI), Gr 4 thrombocytopenia **28%**, **3 chemotherapy-related deaths (6.3%)**. NSCLC (`PMID:9834820`): Gr 4 neutropenia **46%** at `1,416 µg/m²/d`, **27%** at `1,100 µg/m²/d`. Lymphoma (`PMID:9667249`): DLT thrombocytopenia unrescued by G-CSF. `Css,total >86 ng/mL` (`236.7 nM`) → **67% Gr 4 neutropenia** (`PMID:10389915`). |
| GI / Hepatotoxicity | Gr 3/4 GI **29%** (`PMID:15589582`); Gr 3/4 nonhematologic (diarrhea, N/V, **hepatotoxicity**) **79%** on 72-h CVI (`PMID:11042563`). Oral PEG-1000 DLT: myelosuppression & diarrhea (`PMID:10561279`). |
| Genotoxicity / Aging Risk | Direct Top1-DNA cleavage-complex poison causing replication-fork DSBs (`PMID:7766631`); intrinsically clastogenic/mutagenic, reprotoxic class risk, and incompatible with long-term geroscience dosing. |
| CYP3A4 DDI Liability | Enzyme-inducing anticonvulsants cut `Css,total` 3-fold (`76.5 → 25.3 nM`, `PMID:9654111`) and raise CL `0.9 → 2.0 L/h/m²` (`PMID:10389915`); CYP3A4 inhibitors (ketoconazole) block clearance (`PMID:24889073`), risking severe neutropenia. |
| hERG / QT Liability | No clinical QT data (unapproved). Inactive in PubChem `AID 1511` (hERG-blocker *protection* screen, not direct IC50). Direct patch-clamp hERG IC50 not found (data gap, moot given overwhelming cytotoxic rejection). |

---

## 6. Commercial Availability & Operational Conclusion

- **Identifiers:** CAS `91421-43-1`, PubChem `CID 72402`, ChEMBL `CHEMBL274070`, `NSC-603071`, `MFCD00909855`, `Camptothecin Impurity 14`, MedChemExpress catalog **`HY-100309`** (via PubChem synonym registry).
- **Access:** Strictly a **hazardous research-only chemical reagent**. **Not OTC, not an FDA/EMA-approved generic, and not a dietary supplement.** (Live vendor pricing could not be fetched due to temporary web-search HTTP 429 quota limits.)
- **Recommendation:** **Do not advance `nlrp3_BROAD_00112`.** Do not test chronically or in pulse-dosing longevity paradigms. Redirect NLRP3 discovery toward non-cytotoxic, orally bioavailable NACHT-domain scaffolds benchmarked against MCC950/CRID3 (`CHEMBL3183703`) and dapansutrile (`CHEMBL3989943`).