<!-- task_key=deep_red_team:15pgdh_CHEMBL4543468:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL4543468` (Round 3)

**Verdict:** `DOWNGRADE_RISK` *(Escalation trigger: `PATENT_BLOCK` in China if Markush Claim 1 of `CN-110407824-B` encompasses 2-phenyl-1,3-thiazole-4-carboxamides.)*  
**Candidate:** `CHEMBL4543468` | PubChem `CID:155510636` | SIDs `440109957`, `502352466` | `max_phase`: `null` (Catalog / unvalidated screening compound)  
**IUPAC:** *N*-[2-(2-chlorophenyl)ethyl]-2-phenyl-1,3-thiazole-4-carboxamide  
**SMILES:** `O=C(NCCc1ccccc1Cl)c1csc(-c2ccccc2)n1` | **Formula:** `C18H15ClN2OS` | **InChIKey:** `KVKMLLGBBUEMJV-UHFFFAOYSA-N`  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, UniProt `P15428`, `ENSG00000164120`, `HGNC:5154`, EC `1.1.1.141`/`1.1.1.232`)

---

## 1. Executive Summary & Refutation of Prior Round

Round 2 rated `CHEMBL4543468` as `PROMISING_NOVEL` based solely on docking/MD (`consensus = -10.035 kcal/mol`, `STABLE_BINDER`, mean RMSD `1.505 Å`, interaction energy `-37.74 kcal/mol`), `QED = 0.7446`, `0` ChEMBL structural alerts, and `0` Ro5 violations, asserting *"onto NAD302_A with no toxic off-targets."* **Multi-source API verification refutes that assessment on four independent axes:**

1. **Zero target validation & refuted "no off-target" claim:** `CHEMBL4543468` has **0** measured records against `15-PGDH` (`CHEMBL1293255`). Its **sole** bioassay in ChEMBL/PubChem is **54.1% inhibition of HIF-1α transcriptional activity at 10 μM** in hypoxic human HCCLM3 cells (`CHEMBL4356096`, `AID:1558404`, `PMID:31556611`, dual-luciferase HRE/pRL-SV40 reporter).
2. **Destroyed global novelty & high China FTO risk:** `PMID:31556611` (*J. Med. Chem.* 2019, 62:9299–9314, Anhui Medical University) constitutes **direct composition-of-matter (CoM) prior art**. Moreover, **3 of 3** ChEMBL analogs at `≥ 0.70` Tanimoto from that exact paper are indexed in Chinese patent `CN-110407824-A`, and two (`CHEMBL4530370`, lead `30m`/`CHEMBL4447149`) are in **granted `CN-110407824-B`**.
3. **Sub-optimal binding mode vs induced-fit cryo-EM structures:** The docked pose engages `NAD302_A`, `GLN148_A`, and lid-hinge `PHE185_A`, but **misses catalytic `TYR151` (proton acceptor), substrate-binding `SER138` (`P15428`), and the second induced-fit lid hinge `TYR217`** exploited by sub-nanomolar clinical-class chemotypes (`PDB:8CVN`, `PDB:8CWL`, `PMID:36774348`).
4. **High lipophilicity & translational safety/ADME gaps:** `XLogP = 4.8` (PubChem; `ALogP = 4.44`, ChEMBL), 3 aromatic rings, neutral amide (`HBD = 1`, `HBA = 3`), **no** ADME/Tox or PK data, and **chronic on-target class liability** (`HPGD` is an established GI tumor suppressor; biallelic human LOF causes `PHOAR1`, `MIM:259100`).

---

## 2. Patent, Prior-Art & Freedom-to-Operate (FTO) Audit

No direct PubChem `PatentID` xref (`404 NotFound`) or EuropePMC `SRC:PAT` hit exists for `CID:155510636` itself. However, automated PubChem mining under-extracts Markush structures; auditing the `≥ 0.70` Tanimoto neighborhood and source publication revealed **`CN-110407824-A/B`** (Anhui Medical University, Inventor: Liu Mingming — first author of `PMID:31556611`). Direct full-claim retrieval on Google Patents returned `HTTP 503` (documented search gap), so whether Markush Claim 1 literally reads onto the `2-phenyl` thiazole ring requires specialist patent counsel inspection of the CNIPA/Espacenet claims.

| Asset / Patent ID | Assignee / Source | Jurisdiction / Status | Structural / Scope Link | FTO / Novelty Impact |
| :--- | :--- | :--- | :--- | :--- |
| **`PMID:31556611`** (`10.1021/acs.jmedchem.9b01313`) | Liu et al., Anhui Med. Univ. (2019) | Global literature | Exact disclosure of `CHEMBL4543468` (HIF-1α screen, 54.1% inh @ 10 μM) | **Blocks global CoM novelty**; method-of-use or novel analog required |
| **`CN-110407824-B`** / `-A` | Univ. Anhui Medical (Inv: Liu Mingming) | **CN granted** (`Family: CN-110407824-A` only in PubChem) | Aryl formamide HIF-1α inhibitors; explicitly indexes `CHEMBL4530370` (0.723), `CHEMBL4532937` (0.867, `-A`), `CHEMBL4470756` (0.796, `-A`), `30m`/`CHEMBL4447149` (`-A/-B`) | **HIGH FTO risk in CN** (Markush claim audit mandatory); no US/EP/WO family member found in PubChem |
| **`CN-112426422-A`** | Univ. Anhui Medical (Inv: Li Rong) | CN application | New use of `AMSP-30m` (`CHEMBL4447149`, picolinamide) for rheumatoid arthritis; cites `CN-110407824-A` | Signals active IP expansion by originator around scaffold family |
| **`US-9789116-B2`**, `US-9790233-B2`, `US-10301320-B2`, `US-10869871-B2` | Case Western Reserve Univ. (Inv: Sanford Markowitz) | US granted (part of **183** patents / **119** US+WO xrefs on `SW033291`) | Thieno[2,3-*b*]pyridine sulfoxides (`SW033291`, `SW209415`) & broad 15-PGDH modulation/method claims | **Structurally distinct** (`max_tanimoto = 0.2361`), but dense **method-of-use** claim landscape for tissue regeneration/aging |
| **`US-11345702-B1`**, **`US-12559493-B2`** | MyoForte Therapeutics Inc. (Inv: Roopa Rai) | US granted (2022+) | Piperidinyl/bicyclic 15-PGDH inhibitors (`IC50 = 0.5 nM` for `CHEMBL5915247` in `CHEMBL5729136`) | Competitive IP moat around Epirium/MyoForte clinical space (`MF-300`) |
| **`US-8637558-B2`** / **`US-10787425-B2`** | Cho Hoon / Univ. Chosun IACF (KR) | US granted (2014, 2020) | Thiazolidinedione 15-PGDH inhibitors | Distinct scaffold; non-blocking for aryl-thiazole CoM |
| **`US-7265138-B2` / `EP-1818333-A1`**, `WO-2006108792-A1` / `US-7888289-B2` | Third-party analog filings (`CID:9977742–11742813`, `7119113`) | US/EP/WO | TRPV1 vanilloid ligands (2-benzylthiazole-4-carboxamides) & fungicide reverse-amide heterocycles | Non-15-PGDH; highlights crowdedness of **2-arylthiazole-4-carboxamide** chemical space |

*Note on data hygiene:* `US-11793822-B2` appeared under PubChem's "Similar Patents" for `CN-112426422-A`, but verification showed it claims *Pulsatilla chinensis* extract (unrelated noise — excluded).

---

## 3. ChEMBL Close-Analog SAR & Off-Target Selectivity (`≥ 0.70` Tanimoto + Context)

All **four** ChEMBL records at `≥ 0.70` Tanimoto (including the parent) derive from **`CHEMBL4354811` (`PMID:31556611`)**. Zero analogs in `CHEMBL1293255` (15-PGDH; 26,086 activities, 504 with `pChEMBL ≥ 7.0`) meet `≥ 0.70` Tanimoto; notably, however, clinical benchmark **`(+)-SW209415` (`CHEMBL4070789`, `Ki = 0.06 nM`, `PDB:8CVN`)** itself incorporates a `1,3-thiazol-2-yl` ring on a thieno[2,3-*b*]pyridine core.

| ChEMBL ID (CID) | Sim. | Structural Delta vs Parent | `MW` / `ALogP` | Bioassay / Target (Doc) | Measured Activity | Patent Xref (PubChem) |
| :--- | :---: | :--- | :---: | :--- | :--- | :--- |
| **`CHEMBL4543468`** (`155510636`) | **1.000** | **2-Phenyl-1,3-thiazole-4-carboxamide** | 342.85 / 4.44 | `CHEMBL4261` HIF-1α (`CHEMBL4356096`, 10 μM) | **54.1% inh.** (single-pt) | None indexed |
| **`CHEMBL4532937`** (`155547479`) | **0.867** | 2-(Pyridin-4-yl) swap | 343.84 / 3.83 | `CHEMBL4261` HIF-1α (`CHEMBL4356096`, 10 μM) | 18.4% inh. | `CN-110407824-A` |
| **`CHEMBL4470756`** (`155534750`) | **0.796** | 2-(Pyridin-3-yl) swap | 343.84 / 3.83 | `CHEMBL4261` HIF-1α (`CHEMBL4356096`, 10 μM) | 21.6% inh. | `CN-110407824-A` |
| **`CHEMBL4530370`** (`47450793`) | **0.723** | 2-Methyl swap | 280.78 / 3.08 | `CHEMBL4261` HIF-1α (`CHEMBL4356096`, 10 μM) | 42.7% inh. | **`CN-110407824-A`, `-B`** |
| *Context `< 0.70`:* `CHEMBL4532078` | 0.612 | 5-Phenylpicolinamide core | 336.82 / 4.37 | HIF-1α (`CHEMBL4354811`) | `IC50 = 9.84 μM`; `CC50 > 50 μM` | Same series |
| *Context `< 0.70`:* `CHEMBL4463336` | 0.574 | Biphenyl-4-carboxamide core | 335.83 / 4.98 | HIF-1α (`CHEMBL4354811`) | `IC50 = 2.87 μM`; `CC50 > 50 μM` | Same series |
| *Context `< 0.70`:* `CHEMBL3431039` | 0.647 | 2-(Pyridin-3-yl)ethyl amide | 309.39 / 3.18 | *T. cruzi* CYP51 (`CHEMBL1075110`) | **`IC50 = 63.1 nM`** (`pChEMBL 7.20`) | Non-HIF |
| *Context `< 0.70`:* `CHEMBL1446166` | 0.571 | *N*-(4-Cl-phenyl) amide | 314.80 / 4.72 | ATM kinase (`CHEMBL3797`) | Potency `17.8 μM` | HTS |
| *Series lead:* `CHEMBL4447149` (`30m`) | `<0.70` | 5-(2-OMePh)picolinamide, 2-F-phenethyl | — | HIF-1α (`PMID:31556611`) | `IC50 = 0.32 μM`; `CC50 > 50 μM` | `CN-110407824-A/-B`, `CN-112426422-A` |

**Key SAR & Off-Target Takeaways:**
- In the HIF-1α dual-luciferase series, lipophilic 2-phenyl/2-methyl thiazoles (`42.7–54.1%` inh at 10 μM) markedly outperform polar pyridyl analogs (`18.4–21.6%`), and the closely related picolinamide/biphenyl analogs show true dose-response potency (`IC50 = 0.93–9.84 μM`, `CHEMBL4556236` = `0.93 μM` with 2-F) rather than acute cytotoxicity (`CC50 > 50 μM` in HCCLM3). **Whether `CHEMBL4543468` inhibits authentic HIF-1α signaling (e.g., VEGF/GLUT1 downregulation, as shown for `30m` and `N5P`/`PMID:36155179`) or interferes with firefly/Renilla luciferase remains unverified** — both require orthogonal testing!
- **CYP family risk flag:** Although `CHEMBL4543468` lacks the heme-coordinating pyridine N of `CHEMBL3431039` (*T. cruzi* CYP51 `IC50 = 63.1 nM`), 2-phenylthiazoles are an established CYP51 inhibitor chemotype (`PMID:41127250`), warranting direct **CYP1A2/2C9/2C19/2D6/3A4** inhibition and time-dependent inhibition (TDI) profiling.
- **Structural alerts & reactive metabolites:** ChEMBL reports `0` structural alerts (RDKit unavailable locally; PAINS/Brenk/NIH catalogs should be re-run before synthesis). Chemically, `CHEMBL4543468` is a **2-phenyl-1,3-thiazole**, *not* a **2-aminothiazole** — it therefore avoids the classic 2-aminothiazole thioamide/iminothiazole toxicophore (`PMID:32861748`). Residual metabolic soft spots include: (i) **CYP-mediated 1,3-thiazole C4/C5 epoxidation or S-oxidation** (potential GSH-trapped reactive ring-opened intermediates); (ii) **benzylic oxidation** of the `-CH2CH2-` phenethyl tether; and (iii) **aryl hydroxylation** of the unsubstituted 2-phenyl ring. Planar triaryl lipophilicity (`XLogP = 4.8`, `ArRings = 3`) poses **non-specific colloidal aggregation** (counter-screen with 0.01% Triton X-100 / AmpC β-lactamase) and **fluorescence/luciferase interference** risks.

---

## 4. Binding-Mode Red-Team vs Verified 15-PGDH Benchmarks

Cryo-EM structures of human 15-PGDH (`PMID:36774348`, `PMC9922282`) show a physiological induced-fit lid closed by hinge residues **`PHE185` and `TYR217`**, capturing **`(+)-SW209415`** (`PDB:8CVN`, `IC50 = 0.43 nM` WT; `0.86 nM` Y217A) and **`SW222746`** (`PDB:8CWL`, `IC50 = 1.2 nM` WT; `8.5 nM` Y217A, 7-fold shift on Y217A). In UniProt `P15428`, catalytic proton transfer involves **`TYR151`** with substrate H-bonding at **`SER138`/`GLN148`**.  
`CHEMBL4543468`'s docked contact list (`ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET143_A, NAD302_A, PHE185_A`) engages the hydrophobic pocket, `GLN148_A`, `NAD302_A`, and `PHE185_A`, **but omits `TYR151`, `SER138`, and `TYR217`**. Per a recent 15-PGDH ML-affinity case study (`PMID:42894262`, *ChemMedChem* 2026), computational scoring loses rank-order reliability in novel pocket regions; static/short-MD scores (`-10.035 kcal/mol`) cannot substitute for biochemical `IC50`/`Ki`.

---

## 5. Physicochemical, Quantitative PK (`Cmax,u` vs `IC50`) & Safety Margin Modeling

**Zero experimental PK, PPB (`fu`), clearance, solubility, AMES, hERG, or DILI data exist for `CHEMBL4543468`.** Notably, PubChem TPSA (`70.2 Å²`) includes aromatic divalent sulfur (`~28.2 Å²`), whereas ChEMBL PSA (`41.99 Å²`) excludes it (Δ = `28.21 Å²`); low polar surface area plus `XLogP = 4.8` predicts high permeability (and potential CNS exposure, relevant to PD/AD targets *but* also CNS off-targets), **poor aqueous solubility**, and **high plasma protein binding (`fu ≈ 0.005–0.05`, modeled assumption — NOT measured)**.

### Free-Concentration Back-Calculation & Required Safety Floors (`Hill = 1`, modeled scenarios)

To sustain 50% (`Cmax,u = 1×IC50`) or 80% (`Cmax,u = 4×IC50`) target inhibition, the required unbound and total `Cmax` (assuming `fu = 0.01` for a neutral `XLogP 4.8` triaryl amide, vs optimistic `fu = 0.05`) are compared against **`CHEMBL4543468`'s verified `10 μM` HIF-1α assay** and the **30× `Cmax,u` hERG safety floor** (ICH S7B/Redfern guideline):

| Compound / Scenario | 15-PGDH `IC50` (nM) | `LE` (`kcal/mol/HA`) / `LipE` (`ALogP`) | Assumed `fu` | `C50,u` / `C80,u` (μM) | `C50,tot` / `C80,tot` (μM) | `10 μM` HIF-1α / `C80,tot` | Min. `hERG IC50` (`30×C80,u`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`(+)-SW209415`** *(measured bench)* | **0.43** (`Ki=0.06`) | — | 0.10 *(ref)* | 0.00043 / 0.0017 | 0.0043 / 0.017 | `581×` *(ref)* | 0.052 μM |
| **`SW222746`** *(measured bench)* | **1.2** | — | 0.05 *(ref)* | 0.0012 / 0.0048 | 0.024 / 0.096 | `104×` *(ref)* | 0.144 μM |
| `CHEMBL4543468` — **A** *(best-case)* | 10 *(hypo.)* | 0.48 / 3.56 | 0.01 | 0.010 / 0.040 | 1.0 / **4.0** (`1,371 ng/mL`) | **2.5×** *(dangerously tight)* | 1.2 μM |
| `CHEMBL4543468` — **B** *(hit-level)* | 100 *(hypo.)* | 0.42 / 2.56 | 0.01 | 0.10 / 0.40 | 10.0 / **40.0** | **0.25×** *(inverted!)* | 12.0 μM |
| `CHEMBL4543468` — **B′** *(opt. `fu`)* | 100 *(hypo.)* | 0.42 / 2.56 | 0.05 | 0.10 / 0.40 | 2.0 / **8.0** | **1.25×** *(no margin)* | 12.0 μM |
| `CHEMBL4543468` — **C** *(dock-typical)* | 1,000 *(hypo.)* | 0.36 / 1.56 | 0.01 | 1.0 / 4.0 | 100 / **400** | **0.03×** *(infeasible)* | 120 μM |

*Interpretation:* Unless experimental `15-PGDH IC50` is **≤ 10 nM** (unlikely without `Y217`/`Y151`/`S138` contacts) **and** `fu` exceeds `0.01`, achieving 80% target engagement demands total exposures (`8–400 μM`) that **directly overlap or exceed `CHEMBL4543468`'s verified HIF-1α inhibition (`54.1%` at `10 μM` = `3,429 ng/mL`)**, plus typical lipophilic hERG/CYP liabilities (`LipE ≤ 2.56` at `100 nM`, far below the ≥ 5–6 drug-optimization target). Note: `10 μM` in HCCLM3 luciferase cells is nominal total concentration (actual free concentration depends on FBS in media; still, nominal selectivity window is `< 2.5×` even at `10 nM` potency!).

### Clinical Landscape & Chronic vs Pulse Regimen Feasibility
- **Clinical benchmark (`MF-300`, Epirium Bio Inc.):** `NCT07613684` (Phase 1 SAD `75–800 mg`, MAD `75–200 mg`, completed `2025-10-09`); `NCT07921420` (Phase 2b, `75 mg`/`200 mg` QD × 24 weeks in elderly sarcopenia, 5xCST primary endpoint, est. start `2027-01-01`). `SW033291` has `0` clinical trials.
- **On-target chronic toxicity barrier:** `HPGD` acts as a **GI/colorectal tumor suppressor** opposing COX-2 (`PMID:15574495`); genetic KO increases azoxymethane-induced colon tumors and causes celecoxib resistance (`PMID:25503930`). Human biallelic `HPGD` LOF causes **`PHOAR1` (`MIM:259100`)** — digital clubbing, periostosis, pachydermia, cranioosteoarthropathy, and patent ductus arteriosus (`P15428`). Therefore, **pulse/short-course** (e.g., BMT recovery, `PMID:29472361`) or **local/topical** delivery (e.g., intra-articular OA cartilage regeneration, `PMID:41308124`) carries a far superior risk-benefit profile than chronic daily systemic aging prophylaxis — especially for a compound also perturbing **HIF-1α**, which impairs hypoxia adaptation/angiogenesis in ischemic aging tissues.

---

## 6. Consolidated FTO & Liability Matrix

| Liability Domain | Status / Severity | Verified Evidence | Required Gate / Mitigation |
| :--- | :---: | :--- | :--- |
| **Patent / FTO (CoM & Use)** | **HIGH RISK (CN) / Prior-Art Blocked** | `PMID:31556611` destroys CoM novelty; 3/3 `≥0.70` analogs in `CN-110407824-A/B`; 183 SW033291 patents (`US-9789116-B2` etc.) + `US-11345702-B1`/`US-12559493-B2` | Full CNIPA claim review of `CN-110407824-B` + US/EP method-of-use FTO opinion before investing |
| **Primary Target Potency** | **CRITICAL GAP** | 0 assays on `CHEMBL1293255`; misses `Y151`/`S138`/`Y217` cryo-EM contacts (`PMID:36774348`) | Enzymatic h15-PGDH `IC50`/`Ki` (± detergent, ± NAD⁺/NADH) + SPR/DSF; gate `IC50 < 100 nM` |
| **HIF-1α Off-Target / Assay Artifact** | **HIGH** | `54.1%` inh at `10 μM` (`CHEMBL4356096`, `AID:1558404`); analogs `0.32–9.84 μM` | Orthogonal HIF-1α Western/VEGF qPCR + pure firefly/Renilla luciferase counter-screen + aggregation check |
| **AMES / Genotoxicity** | **UNASSESSED** | No experimental data; non-aminothiazole avoids primary toxicophore (`PMID:32861748`) | Mini-AMES (±S9, TA98/TA100) + micronucleus prior to in vivo |
| **hERG / QT Liability** | **UNASSESSED (HIGH RISK)** | `XLogP = 4.8`, planar 3-ring lipophilic amide; tight `30×C80,u` floor (`1.2–12 μM` if `IC50=10–100 nM`) | Manual/automated patch-clamp hERG (`IC50 > 30 μM` target) + Nav1.5/Cav1.2 |
| **DILI / Reactive Metabolites / CYP** | **UNASSESSED (MOD–HIGH)** | 1,3-thiazole oxidation, benzylic linker; analog `CHEMBL3431039` CYP51 `IC50 = 63.1 nM` | HLM/RLM `CLint`, GSH-trapping LC-MS/MS, CYP1A2/2C9/2C19/2D6/3A4 IC50 & TDI, HepG2/PHH |
| **PK / `fu` / Solubility** | **CRITICAL GAP** | `ALogP 4.44` / `XLogP 4.8`, no PK/PPB data | Kinetic/thermodynamic solubility, MDCK-MDR1, human PPB (`fu`), mouse IV/PO PK |
| **Chronic On-Target Safety** | **HIGH (CLASS)** | `HPGD` colon tumor suppressor (`PMID:15574495`, `25503930`); `PHOAR1` (`MIM:259100`) | Restrict early translation to **pulse or local** regimens; monitor PGE2, colon adenoma markers, HIF-1α |

**Recommendation:** **Downgrade from `PROMISING_NOVEL` to `DOWNGRADE_RISK`.** Do **not** advance to in vivo aging models until (1) enzymatic h15-PGDH potency (`IC50 < 100 nM`, reversible, detergent-insensitive) and orthogonal selectivity vs HIF-1α/luciferase/CYP/hERG are experimentally established, (2) polarity is improved (`ΔLogP −1.5 to −2.0` to raise `LipE ≥ 5` and `fu`), and (3) `CN-110407824-B` Markush claims are cleared by patent counsel.

*Limitations:* Google Patents returned `HTTP 503` (claim text of `CN-110407824-B` uninspected), OpenAlex returned `HTTP 429`, and RDKit was unavailable locally (so automated PAINS/Brenk catalogs were not re-executed). All cited identifiers (`PMID`, `DOI`, `CHEMBL`, `CID`, `NCT`, `PDB`, `UniProt`, patent numbers) were verified directly via live public APIs.