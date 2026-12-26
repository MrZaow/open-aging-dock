# Tier 1 Primary Audit: Silibinin (Silybin A, `BROAD_04013`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Classification:** `CHRONIC_DAILY_CANDIDATE` (standard OTC/phytosome doses; safety-favorable, but **PK- and target-validation-limited** for direct NLRP3 inhibition; megadoses `>1.6–13 g/day` require LFT/bilirubin & DDI monitoring).

---

## 1. Executive Summary

`BROAD_04013` (**silibinin**; exact docked stereoisomer **silybin A**, `CHEMBL431701`, InChIKey `SEBFKMXJBCUCAI-HKTJVKLFSA-N`, MW `482.44 Da`, `C25H22O10`) achieved a strong consensus docking score (`-9.379 kcal/mol`; conf1 `-9.491`, conf2 `-9.267`; 17 contacts, 3 polar) inside the canonical **human NLRP3 NACHT allosteric (CRID3/MCC950) pocket** (`Q96P20`: `ALA227, ALA228, ILE411, LEU413, PHE575, ARG578, PHE579, GLN624, LEU628, GLU629`), with low chemical similarity to known NLRP3 inhibitors (`max_tanimoto = 0.1842`).

However, **three critical translational barriers prevent a `PROMISING_NOVEL` call without new experimental data**:
1. **Unverified direct binding & prior indirect literature:** Although *pathway-level* NLRP3 inflammasome suppression is well published (23 EuropePMC `TITLE_ABS` hits) and one HepG2 study ran AutoDock claiming NLRP3 binding (`PMID:37731666`), that study docked to **Lys26/Lys48** (not the validated NACHT/MCC950 cavity) and reported **zero biophysical engagement data** (no SPR/MST/ITC/CETSA/DARTS or recombinant ATPase `IC50`). In ChEMBL (`CHEMBL1741208`), silibinin/silybin A/silybin B have **0 NLRP3 activity rows**.
2. **Severe oral PK / free-exposure gap:** Pure silybin has **~0.95% absolute oral bioavailability** in rats (`PMID:29125572`), undergoes heavy first-pass glucuronidation/sulfation (~83% conjugated vs ~17% free near `tmax`, `PMID:17913795`), and clears rapidly (`t1/2,free = 1–3 h`). Estimated unbound plasma `Cmax,u` at OTC/standard phytosome doses (**13–88 nM**) is **~57–385× below** the cellular concentration suppressing NLRP3 in HepG2 (`5 µM`, `PMID:37731666`) and **>500–3,800× below** primary human monocyte assays (`50 µM`, `PMID:31010153`).
3. **Poor CNS/drug-like properties & missing MD validation:** `TPSA = 155.14 Å²`, `HBD = 5`, `HBA = 10`, `QED = 0.3742` (`alogP = 2.36`), active efflux (`ABCB1`/`BCRP`/`MRP2`), and **no MD simulation** (`md_verdict: null`) leave both NACHT pose stability and central microglial exposure unproven.

---

## 2. Structural Identity, Stereochemistry & Docking Audit

| Field | Value / Verification |
| :--- | :--- |
| Input ID / Source | `BROAD_04013` · BroadHub (`MacBook-Air-de-Robin`) |
| Exact Docked Stereoisomer | **Silybin A** (`CHEMBL431701`, max phase 3.0, NP likeness `1.96`, `Ro5` viol `0`) |
| Stereoisomer / Mixture Caveat | Commercial OTC **silibinin** (`CHEMBL9509`, InChIKey `SEBFKMXJBCUCAI-DBMPWETRSA-N`) is a ~1:1 diastereomeric mixture of **silybin A** + **silybin B** (`CHEMBL592675`, `SEBFKMXJBCUCAI-WAABAYLZSA-N`); IV Legalon® SIL is **silibinin dihemisuccinate disodium** (`CHEMBL4298011`) |
| Canonical SMILES | `COc1cc([C@H]2Oc3cc([C@H]4Oc5cc(O)cc(O)c5C(=O)[C@@H]4O)ccc3O[C@@H]2CO)ccc1O` |
| CAS Numbers | **`22888-70-6`** (silibinin/silybin); `65666-07-1` (silymarin); `84604-20-6` (milk thistle extract, NTP TR-565); `134499-06-2` (silipide/IdB 1016) |
| Physicochemical Descriptors | MW `482.44` · `C25H22O10` · `aLogP 2.36` · `TPSA 155.14 Å²` · `HBD 5` · `HBA 10` · `RotB 4` · `QED 0.37` (ChEMBL) |
| Target Verification | Human NLRP3 (`UniProt Q96P20`, 1,036 aa; NACHT domain `220–536`; Walker A/nucleotide motif `226–234`) |
| Docked Pocket & Benchmark | `ALA227, ALA228, ILE411, LEU413, PHE575, ARG578, PHE579, GLN624, LEU628, GLU629` — verified exact `Q96P20` residues spanning the inactive-state NACHT/CRID3 (MCC950) intramolecular-glue cavity (`PDB:7PZC`, 3.9 Å cryo-EM, `PMID:35114687`; `PDB:7ALV`, 2.835 Å crystal, `PMID:34687713`) |
| Potency Benchmark (`CHEMBL1741208`) | `MCC950/CRID3` (`CHEMBL3183703`): `IC50 = 5.0–8.1 nM` (human MDM/THP-1); `NT-0796` (`CHEMBL5409389`): `IC50 = 0.32 nM` (human PBMC). **Silibinin: 0 records.** |
| Novelty / MD Status | `max_tanimoto = 0.1842` (distinct flavonolignan vs diarylsulfonylureas); **MD not run** (`md_verdict: null`) |

---

## 3. PubMed / EuropePMC Novelty & Mechanism Audit

- **Prior NLRP3 publications (`23` EuropePMC `TITLE_ABS` hits; `569` full-text hits):** Silibinin is *not* novel as a pathway-level NLRP3 modulator, though **direct NACHT-pocket engagement remains unproven**:
  - **`PMID:37731666` (`PMC10507139`, *Biochem Biophys Rep* 2023):** `5 µM` silibinin (non-cytotoxic at `2.5–10 µM`) attenuated DCA/OA/PA-induced pyroptosis and NLRP3 activation in HepG2 cells. AutoDock 4.2.6 docking reported `-7.37 kcal/mol` (NLRP3/silibinin) vs `-6.08 kcal/mol` (NLRP3/MCC950), citing **Lys26 and Lys48** — **outside** the canonical NACHT/CRID3 pocket (`ALA227–GLU629`). No SPR/MST/ITC/CETSA/ATPase confirmation.
  - **`PMID:37261627` (*Inflammopharmacology* 2023):** CB-Dock blind screen of 34 flavonoids flagged silibinin among hits for NLRP3 (in silico only).
  - **`PMID:41996954` (*Cell Immunol* 2026):** **CETSA-confirmed direct binding to TREM2** in BV2 microglia; restores mitochondrial quality control and *indirectly* dampens STING and NLRP3 pathways.
  - **`PMID:40773896` (*Int Immunopharmacol* 2025):** Silybin, silychristin, and silydianin act as **Pannexin1 (Panx1)** channel inhibitors, lowering extracellular ATP, IL-1β, and NLRP3-linked pyroptosis.
  - **`PMID:28970254` (*FASEB J* 2018):** Blocks NLRP3 assembly in NAFLD mice via **NAD+/SIRT2** (abolished by SIRT2 silencing or AGK2).
  - **`PMID:41358532` (2026):** Modulates **HDAC6/NF-κB/NLRP3** in cisplatin AKI (`100 mg/kg` in mice).
  - **`PMID:31010153` (*Molecules* 2019):** **`50 µM` silibinin** downregulates TLR4/MyD88/NF-κB and NLRP1/NLRP3 in monocytes from preeclamptic women & THP-1 cells.
  - **`PMID:28350048` / `PMID:28483599` (2017):** Mouse LPS-ALI models (`50–100 mg/kg` p.o./i.g.) suppressing NF-κB and NLRP3 expression.
- **ChEMBL Known Pharmacology (`CHEMBL9509`: 290 rows; `CHEMBL431701`: 218 rows; `CHEMBL592675`: 96 rows):** Polypharmacologic profile dominated by `≤10 µM` hits on **Tyrosinase** (`Ki = 0.7 µM`, `IC50 = 1.7 µM`), **OATP1B3** (`Ki = 3.27 µM`; silybin A `IC50 = 2.7 µM`), **OATP1B1** (`Ki = 3.37 µM`; silybin A `IC50 = 9.7 µM`), **OATP2B1** (silybin A `IC50 = 4.5 µM`), **Trypsin** (`IC50 = 3.7 µM`), **CYP2C9** (`Ki = 5.0 µM`, `kinact = 0.14 min⁻¹`), **ABCB1/P-gp** (`Kd = 6.8 µM`), and **HUVEC** (`IC50 = 8.8–10.0 µM`). **Caveat:** Such broad micromolar affinity plus catechol/polyphenol features elevate promiscuity/PAINS-adjacent false-positive risk for docking hits.

---

## 4. Human Oral PK, Metabolism & Free-Concentration Gap

- **Absorption & `%F`:** Pure silybin shows **`~0.95%` absolute oral bioavailability** in rat models (`PMID:29125572`). Notably, human Phase 1 absolute bioavailability study **`NCT02633696`** (IV Legalón Sil `350 mg` vs oral silybin-PC `360 mg`, `n = 8`, completed 2013) has **no posted results** (`HasResults: False`).
- **First-pass metabolism & clearance:** Extensive gut/liver Phase II conjugation produces **~55% glucuronides, ~28% sulfates, and only ~17% free parent** near peak (conjugated `AUC0–∞` **4–30×** higher than free; `PMID:17913795`). Elimination is fast (`t1/2,free = 1–3 h`; `t1/2,conj = 3–8 h`; `PMID:17913795`, `PMID:7874377`, `PMID:30108644`). Biliary/enterohepatic excretion dominates: **1–3% urinary recovery** (`PMID:6513680`, `PMID:2088770`; 3–8% total cited in `PMID:29125572`), while bile reaches **11–47 µg/mL (~23–97 µM)** — ~100× serum (`PMID:6513680`). Nonlinear PK occurs at high oral doses (5× dose → **11× silybin A**, **38× silybin B** exposure; `PMID:19841158`), with stereoselective clearance (`CL/F` **B > A**, `PMID:23835761`).
- **Plasma protein binding (`fu`):** Rat ultrafiltration PPB = **`70.3 ± 4.6%`** (`fu ≈ 0.30`, `PMID:17692492`). **Verified human `fu` was not retrievable in primary abstracts/tables queried**; therefore, unbound `Cmax,u` below is presented across a transparent sensitivity band (`fu = 0.05`, `0.10`, and `0.30` rat upper bound).
- **CNS/BBB penetration:** Unlikely efficient passive CNS delivery given `TPSA = 155.14 Å²` (`>>90 Å²`), `HBD = 5`, and efflux via **ABCB1/P-gp** (`Kd = 6.8 µM`), **BCRP**, and **MRP2** (`PMID:30668388`). Active oncology trial `NCT05689619` (`1 g/day` p.o. in single brain metastasis) has not posted CSF/brain PK results. In prostatectomy patients given `13 g/day` phytosome (`PMID:20127732`), max tissue concentration was only **`496.6 pmol/g`** (~40× below 1 h blood peak).

| Formulation / Dose (Reference) | Plasma `Cmax` (Total / Free) | Molar `Cmax` (MW `482.44`) | Est. `Cmax,u` (`fu = 0.05 / 0.10 / 0.30`) | `t1/2` | Ratio vs. `5 µM` HepG2 NLRP3 (`PMID:37731666`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| OTC silymarin `200 mg` TID × 14 d (`PMID:16278402`) | `0.025–0.257 µM` (range) | `0.257 µM` max | `13 / 26 / 77 nM` | `1–3 h` | **65–385× below** |
| Silipide / phytosome `80 mg` SD (`PMID:7874377`) | `141 ± 31 ng/mL` (**free**) | `0.292 µM` | `15 / 29 / 88 nM` | `~2 h` | **57–333× below** |
| Legalon 70 (`240 mg` silibinin eq., `PMID:6513680`) | `0.18–0.62 µg/mL` (serum) | `0.37–1.29 µM` | `64 / 129 / 385 nM` (at high) | `<4 h` | **13–78× below** |
| SMEDDS silymarin `140 mg` SD (`PMID:30108644`) | `812.4 ng/mL` (mean) | `1.68 µM` | `84 / 168 / 505 nM` | `1.91 h` | **10–60× below** |
| Phase II phytosome `13 g/day` (`PMID:20127732`) | `19.7 µM` (1 h) / `1.2 µM` (trough) | `19.7 µM` peak | `0.99 / 1.97 / 5.91 µM` (peak) | short | **0.2–1.2× peak; 14–83× below trough** |

**Delivery Takeaway:** Standard oral silymarin cannot sustain systemic or CNS free exposure for micromolar targets. **Phytosome (`IdB 1016`/Siliphos)**, **SMEDDS**, **solid-dispersion/self-micellizing**, or **methylated/prodrug analogs** (blocking glucuronidation; e.g. `PMID:23260576`, `PMID:43031350`) are required to improve plasma exposure — though **hepatocyte/GI** local levels are far higher than systemic plasma due to first-pass and biliary concentration.

---

## 5. Clinical Safety, DDI & Regulatory Profile

| Safety Domain | Findings & Quantitative Evidence | Risk Level |
| :--- | :--- | :--- |
| **Acute / Chronic Tolerability** | `Fried 2012` (`PMID:22797645`, SyNCH RCT, `n=154`): `420–700 mg` TID (`1.26–2.1 g/d`) × 24 wks well tolerated (GI upset minor; ALT primary endpoint negative, `P ≥ .99`). `Flaig 2007` (`PMID:17077998`): RP2D `13 g/d` phytosome; mild diarrhea (`4/6` in `PMID:20127732`), 1 grade 4 post-op thromboembolism. | **Low** (std dose) / **Mod** (megadose) |
| **DILI / Hepatic / Bilirubin** | LiverTox (`PMID:31644124`): *not implicated in causing liver injury*. However, **megadose** phytosome caused **grade 1–2 asymptomatic hyperbilirubinemia in 9/13 (69%)** + 1 grade 3 ALT (`PMID:17077998`), consistent with potent *in vitro* **`UGT1A1` inhibition (`IC50 = 1.4 µM`, `PMID:15155549`)**. | **Low** (std) / **Monitor bilirubin** (`>1.6 g/d` / Gilbert's) |
| **hERG / Cardiac / QTc** | **0** ChEMBL `hERG` (`CHEMBL240`) records; no published human QTc/torsades clinical signal identified in EuropePMC. | **Low / Data gap** (no formal TQT) |
| **Carcinogenicity & Genotoxicity** | **NTP TR-565** (`PMID:21685957`): **no evidence of carcinogenic activity** in 2-yr F344/N rat & B6C3F1 mouse feed studies up to `50,000 ppm`; **silybin Ames-negative ± S9** & micronucleus negative (crude extracts positive TA98/TA100 +S9). `PMID:41534860` (2026): 6 polarity-bracketed dry extracts show no mutagenicity. | **Low** (clean for pure silybin) |
| **CYP / Transporter DDIs** | *In vitro:* MBI of `CYP2C9` (`KI = 5 µM`, `kinact = 0.14 min⁻¹`) & `CYP3A4` (`KI = 32 µM`, `PMID:15155549`); reversible `CYP2C9` (`Ki = 4.8 µM` silybin B vs `10 µM` silybin A, `PMID:19934397`; `Ki,c = 18–19 µM`, `PMID:10895987`); `OATP1B1/1B3/2B1` (`IC50 2.7–9.7 µM`); `hOAT1/3` (`IC50 6.26 / 17.6 µM`, `PMID:43083260`). ***In vivo* human:** `200 mg` TID had no effect on irinotecan (`PMID:16278402`); **`1,650 mg/d × 7 d`** produced minimal effects (midazolam AUC `+9%`, `(S)-warfarin` AUC `+13%`, within `0.75–1.33` bioequivalence; `PMID:24670388`). | **Low** (std) / **Caution** w/ narrow-TI `OATP`/`CYP2C9` drugs |
| **Reproductive / Regulatory** | Not FDA-approved as an oral drug (dietary supplement); EU/Germany herbal medicinal product (`Legalon®` oral, `Legalon® SIL` IV antidote for *Amanita* amatoxin poisoning; `45` CT.gov studies for silibinin/silybin/siliphos, `108` for silymarin). Limited pregnancy data (`PMID:31069872` advises caution). | **Safe OTC profile; caution in pregnancy** |

---

## 6. Lab/OTC Access & Decisive Go/No-Go Experiments

- **Access:** Pure **silibinin** (`CAS 22888-70-6`; Sigma-Aldrich cited in `PMID:31010153`, widely sold as research reagent) and inexpensive OTC **silymarin / silybin-phytosome** (`Siliphos`, `Legalon®`, generic milk thistle) are readily accessible. Note: test **enantiopure silybin A** separately from racemic/diastereomeric silybin A/B mixtures.
- **Required experiments to upgrade from `UNCERTAIN_NEEDS_DATA`:**
  1. **MD simulation (200 ns × 3)** of `Silybin A` (`CHEMBL431701`) vs `Silybin B` (`CHEMBL592675`) vs `MCC950` in `PDB:7ALV`/`7PZC` to test pocket stability (`ARG578`, `ALA227/228`, `GLU629`).
  2. **Direct biophysical binding** (SPR/MST/ITC or recombinant NLRP3-NACHT ATPase `IC50` & thermal shift/CETSA) comparing **silybin A**, **silybin B**, and **MCC950** positive control — include detergent/aggregation counter-screen (`+0.01% Triton X-100`).
  3. **Target-specificity assay** in `TREM2`/`Panx1`-knockout or `NLRP3`-reconstituted THP-1/BMDM cells measuring IL-1β `IC50` vs cytotoxicity (`CC50`), plus **human `fu` equilibrium dialysis** to replace rat proxy.