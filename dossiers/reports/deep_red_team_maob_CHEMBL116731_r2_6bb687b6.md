<!-- task_key=deep_red_team:maob_CHEMBL116731:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `CHEMBL116731` vs. Human MAO-B (`CHEMBL2039` / UniProt `P27338`)

**Verdict: `DOWNGRADE_RISK`** *(No blocking active MAO-B/aging patent, so NOT `PATENT_BLOCK`; however, Round 1's `PROMISING_NOVEL` rests on an incomplete API query that missed legacy antimalarial prior art, severe close-analog toxicity, zero target validation, and major physicochemical/ADME liabilities.)*

---

## 1. Identity Correction & Critical Round-1 Audit

| Field | Value (Verified) | Source / Red-Team Note |
| :--- | :--- | :--- |
| **Candidate ID** | `CHEMBL116731` (`CID 633102`, Cpd **`8ccc`**) | ChEMBL `CHEMBL1126276` |
| **IUPAC (enol / keto)** | 7-fluoro-9-hydroxy-3-[4-(trifluoromethyl)phenyl]-3,4-dihydroacridin-1(2H)-one / **7-fluoro-3-(4-trifluoromethyl-phenyl)-3,4-dihydro-2H,10H-acridine-1,9-dione** | Unresolved **C3 racemate** & **enol/quinolone tautomer** |
| **SMILES / InChIKey** | `O=C1CC(c2ccc(C(F)(F)F)cc2)Cc2nc3ccc(F)cc3c(O)c21` / `MTAUAWKHMHWPLS-UHFFFAOYSA-N` | Formula `C20H13F4NO2`; **7-F, N10-H floxacrine congener** |
| **Primary Properties** | MW `375.32`, ALogP **`5.01`** (1 Ro5 violation), TPSA `50.19 Å²`, HBD `1`, HBA `3`, RTB `1`, `3` aromatic rings, `27` heavy atoms, QED `0.61`, NP-likeness `-0.66` | ChEMBL API |
| **Structural Alerts** | `MLSMR:Ketone` *(absent: `Dundee:N-hydroxyl pyridine`, present in floxacrine)* | ChEMBL Alert API |
| **Prior-Art Origin** | Kesten et al., *J. Med. Chem.* 1992, 35(19):3429–3447 | `PMID:1404226`, `DOI:10.1021/jm00097a001` |

**Material Blind Spot Corrected from Round 1:** The prior rationale asserted `"0 ChEMBL off-targets, 0/3 PubChem hits, 0 PubMed hits"`. That resulted from filtering ChEMBL strictly for `nM` records (`chembl_total_nM_records: 0`). Direct ChEMBL retrieval shows **`CHEMBL116731` already carries 3 *in vivo* antimalarial bioactivity records** (`CHEMBL1126276`, *Plasmodium berghei* `CHEMBL612653` in mice: **`5/5` cured at `640 mg/kg` SC**; **`ΔMST = 8.9 d` at `160 mg/kg` SC**; **`ΔMST = 7.1 d` at `40 mg/kg` SC**). It is **not** a virgin catalog compound, but a legacy **Warner-Lambert/Parke-Davis** dihydroacridinedione from the **floxacrine (HOE 991)** lineage (`PMID:1404226`, `PMID:6998488`, `PMID:3311052`). *(Note: PubChem PUG REST returned `HTTP 429` in both pre-fetch and verification retry; PubChem assay inactivity could **not** be independently confirmed.)*

**Structural/Docking Caveat:** The reported docking pose (`-12.748 kcal/mol`, **no MD run**: `md_verdict: null`) contacts `CYS172`, `FAD600`, `GLN206`, `LEU171`, `TYR326`, `PHE343` (substrate cavity) across the `ILE199` gating residue into `ILE198`, `PHE168`, `TRP119` (entrance cavity). While spatially consistent with bipartite reversible MAO-B binders, two unmodeled variables invalidate trusting this score without experiments: **(i) C3 stereocenter** (`3R` vs `3S` unspecified) and **(ii) 9-OH/pyridine vs 9-one/10-NH tautomer**, which flips H-bond donor/acceptor polarity facing `GLN206`/`TYR326`, alters pKa and logD7.4, and changes redox/photophysical behavior.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

| Patent / Publication | Status / Dates | Owner / Authors | Scope & Relevance to `CHEMBL116731` (MAO-B / Aging) | FTO Impact |
| :--- | :--- | :--- | :--- | :--- |
| **`PMID:1404226`** (`DOI:10.1021/jm00097a001`) | Published 1992 *(public domain)* | Kesten et al. (Warner-Lambert / Parke-Davis) | Explicitly discloses **`CHEMBL116731` (cpd `8ccc`)** + *P. berghei* *in vivo* data | **Destroys CoM novelty**; enables prior-art defense vs later patents |
| **`US3947449`** (prio `DE2337474`; `GB1473169`, `FR2238494`, `CA1037043`, `CH602655`, `BE818048`) | Issued Mar 30, 1976 *(**expired**)* | Hoechst AG (Dürckheimer, Raether, Seliger) | Tetrahydroacridones / floxacrine (`HOE 991`) chemotherapeutic agents | **No block** (expired >30 yr ago) |
| **`WO2024258904A1`** (`PCT/US2024/033508`) | Filed Jun 12, 2024; pub Dec 19, 2024 *(**pending**)* | UGA Research Foundation & Northeastern Univ. (Kyle et al.) | Novel **tetrahydroacridinone / 3,4-dihydroacridine-1,9(2H,10H)-dione analogues** (incl. fluoro/CF3-aryl variants) **for malaria** | **Low direct block** on unmodified `8ccc` (1992 prior art; malaria indication); **monitor** Markush claims if designing **novel** C3/C6/C7 analogs |
| **`US7205311B2`** | Granted *(check maintenance/expiry)* | Acridone / acridine therapeutics | Broad perfluoroalkyl/aryl acridones & acridines (non-1,9-dihydroacridinedione focus) | **Low**; verify claim boundaries only for C9-shifted acridone redesigns |
| **`US5484792A` / `EP0539154A1`** | 1990s *(expired)* | 1,8-acridinedione agents | **1,8-dione** regioisomer (9-CF3-phenyl-hexahydroacridinediones), distinct from 1,9-dione | **No block** |
| Google Patents: `"3,4-dihydroacridine-1,9(2H,10H)-dione"` + MAO/Parkinson/Alzheimer/aging | **0 hits** | — | No indexed patent claiming this scaffold for MAO-B or aging | **Clear whitespace** for method-of-use only |

**FTO Conclusion:** **No blocking active patent** covers unmodified `CHEMBL116731` for MAO-B inhibition or aging/neurodegeneration. However, **composition-of-matter (CoM) IP is dead** due to Kesten 1992 (`PMID:1404226`). Translationally, only weak **method-of-use, single-enantiomer, or salt/polymorph IP** would be obtainable unless medicinal chemistry redesigns a novel scaffold — at which point **`WO2024258904A1`** must be audited in national phase for Markush overlap.

---

## 3. ChEMBL Close-Analog Selectivity (`≥ 0.70` Tanimoto + Key Class Analogs)

All **`9` ChEMBL analogs at `≥ 0.70` Tanimoto** (`16` at `≥ 0.60`) originate exclusively from `CHEMBL1126276` (`PMID:1404226`, *P. berghei* murine efficacy — **0 enzymatic human target assays**). Expanding the radius to **`≥ 0.40` Tanimoto returned `61` compounds and `0` MAO-B (`CHEMBL2039`) bioactivity records.** Thus, **scaffold-level MAO-B potency and selectivity over MAO-A (`CHEMBL1951`) are completely unproven.**

| ChEMBL ID | Tanimoto | C7 / Mod (vs `8ccc`) | MW / ALogP | ChEMBL Alerts | Verified ChEMBL Data (`CHEMBL1126276` / `CHEMBL1799910`) | Key Red-Team Flag |
| :--- | :---: | :--- | :---: | :--- | :--- | :--- |
| **`CHEMBL116731`** | 1.00 | **7-F**, N10-H | 375.3 / **5.01** | `MLSMR:Ketone` | 5/5 cured @640 mg/kg SC; ΔMST 8.9 @160, 7.1 @40 mg/kg | 0 human target assays; Ro5=1 |
| `CHEMBL114618` | 0.857 | 7-CF3, N10-H | 425.3 / 5.89 | `MLSMR:Ketone` | Inactive (ΔMST -0.1 to +0.1 up to 640 mg/kg) | Extreme lipophilicity |
| `CHEMBL116789` | 0.792 | 7-Cl, N10-H *(10-deoxyfloxacrine)* | 391.8 / 5.53 | `MLSMR:Ketone` | 5/5 cured @160–640; 4/5 @80; 2/5 @40; 1/5 @20 mg/kg SC | More potent antimalarial; very low solubility (0.75 µM ESOL) |
| `CHEMBL333153` | 0.792 | 7-Br, N10-H | 436.2 / 5.63 | `MLSMR:Ketone` | 4/5 cured @640; 3/5 @320; 1/5 @160 mg/kg SC | High lipophilicity |
| `CHEMBL113664` | 0.792 | 7-I, N10-H | 483.2 / 5.48 | `Dundee:iodine`, `MLSMR:unacceptable atoms` | Inactive (ΔMST 0.2–0.4) | Heavy halogen alert |
| `CHEMBL115112` | 0.750 | 7-OMe, N10-H | 387.4 / 4.88 | `MLSMR:Ketone` | Weak (ΔMST 4.4 @640 mg/kg) | — |
| `CHEMBL115061` | 0.750 | 7-Et, N10-H | 385.4 / 5.43 | `MLSMR:Ketone` | Inactive (ΔMST 0.0–0.4) | — |
| `CHEMBL116188` | 0.750 | 7-H, N10-H | 357.3 / 4.87 | `MLSMR:Ketone` | 5/5 cured @320–640; 4/5 @160 mg/kg SC | Unsubstituted core active |
| `CHEMBL117100` | 0.737 | 7-NO2, N10-H | 402.3 / 4.78 | `Dundee:nitro group`, `O-N bond`, `Dye 16` | 1/5 cured @640 mg/kg SC | Classic Ames nitro alert |
| **`CHEMBL326628`** | 0.621 | **7-F + C1 `=N(CH2)3NMe2`** | — | *(1-imino prodrug/analog)* | **5/5 toxic deaths @640 mg/kg SC; 4/5 toxic deaths @160 mg/kg SC**; 4/5 cured @40 | **Direct 7-F core acute lethality!** |
| **`CHEMBL333634`** *(Floxacrine)* | N10-OH analog | **7-Cl, N10-OH** (`max_phase: 2.0`, 0 trials) | 407.8 / 4.82 | `Dundee:N-hydroxyl pyridine`, `MLSMR:Ketone` | *P. falciparum* D6 `270 nM`, W2 `478 nM`; J774 ratio `≥100`; 5/5 cured @40–320 mg/kg SC | **Halted: periarteritis & bleeding** (`PMID:21673977`) |
| **`CHEMBL116408`** *(WR 243251)* | imino analog | 7-Cl, 2,4-diCl-Ph, 1-imino | 476.8 / 6.37 | `Dundee:imine`, long chain | *P. falciparum* W2 `25 nM`, TM90-C2B `300 nM` (`12×` shift) | **Mitochondrial Complex III / cyt *b* target** |

*(Note: Literature also reports separate acridone/alkaloid hybrids hitting MAO-B in the 0.03–18 µM range, confirming tricyclic heterocycles can enter the MAO-B cavity — but none share the 3-aryl-3,4-dihydroacridine-1,9-dione core.)*

---

## 4. Safety, Structural Alerts, Assay-Interference & Mechanism-Based Liabilities

1. **Historical Class Toxicity — Floxacrine (`CHEMBL333634`) & `CHEMBL326628`:** Floxacrine (`HOE 991`, listed `max_phase: 2.0` in ChEMBL with `0` drug indications and `0` ClinicalTrials.gov records) was **abandoned prior to routine clinical deployment** due to **dose-dependent chronic periarteritis (vascular inflammation/polyarteritis) and bleeding tendency** in rats and dogs, compounded by poor aqueous solubility and rapid resistance (`PMID:117747`, `PMID:21630666`, `PMID:21673977`). Crucially, `CHEMBL116731` **lacks the N10-OH** (`Dundee:N-hydroxyl pyridine` alert; note endocyclic N-OH heterocycles differ mechanistically from acyclic N-OH, `PMID:25466924`), so it *might* avoid N-OH-driven tox — **yet `CHEMBL326628` (N10-H, 7-F, 1-imino derivative of `CHEMBL116731`) caused `5/5` toxic deaths at `640 mg/kg` and `4/5` at `160 mg/kg` SC** in mice (`CHEMBL1126276`), while `CHEMBL116731` itself showed no acute lethality at `640 mg/kg` SC (likely exposure-capped by insolubility/slow SC depot absorption!). Whether chronic vascular/coagulation pathology tracks with the N10-H core is **completely untested**.
2. **Mitochondrial Complex III (Cytochrome *bc₁*) Off-Target Liability:** Dihydroacridinediones (e.g., WR 249685, `PMID:25176157`, `PMID:22547613`) and `CHEMBL116408` (WR 243251, `12×` shift on atovaquone-resistant TM90-C2B; also inhibits hematin polymerization, `PMID:11504401`) are potent *Plasmodium* cytochrome *bc₁* inhibitors. Although WR 249685 displays favorable parasite-vs-mammalian selectivity, **human mitochondrial Complex III inhibition (OCR/Seahorse, isolated Complex III, HepG2 galactose-vs-glucose shift)** has never been measured for `CHEMBL116731` — unacceptable for chronic aging administration.
3. **AMES / Genotoxicity / Phototoxicity / DNA Intercalation:** **Zero experimental Ames, micronucleus, comet, or phototoxicity data** exist for `CHEMBL116731`. While the saturated C2–C4 ring with bulky C3-(4-CF3-phenyl) disrupts full acridine planarity, the tricyclic acridinone/quinoline chromophore still mandates **Ames ±S9, MNT, Topoisomerase II (`PMID:36768852`), and 3T3 NRU phototoxicity** screening.
4. **hERG / QT / DILI / CYP:** **Zero experimental data** exist for `CHEMBL116731`. High lipophilicity (`ALogP 5.01`), flat tricyclic aromaticity, and potential weak ionization carry elevated **hERG inhibition**, **CYP2D6/CYP3A4/CYP1A2 inhibition & TDI**, **biliary/reactive-metabolite DILI** (check glutathione trapping of any quinone-like/epoxide oxidation on the 7-F ring or C2–C4 enone tautomer!), and **high tissue accumulation / phospholipidosis** risk during chronic dosing.
5. **Assay Interference (PAINS / Fluorescence / Aggregation):** No RDKit/ChEMBL PAINS hit, **but** acridinediones are established **fluorescent, BSA-binding dyes** (`PMID:39855466`) and planar hydrophobic cores form **colloidal aggregates** near their `~2 µM` solubility limit. Standard **Amplex Red / HRP coupled MAO-B fluorescence assays** are highly vulnerable to **inner-filter quenching, autofluorescence, HRP inhibition, and light-driven resorufin artifacts**. Mandatory controls: detergent (`0.01%` Triton X-100) titration, DLS/nephelometry, and an **orthogonal non-coupled LC-MS/HPLC kynuramine or benzylamine assay**.

---

## 5. Solubility, Clinical PK Benchmarking & Free-Concentration Math (`Cmax,u` vs `IC50`/`Ki`)

**Estimated Aqueous Solubility (Delaney ESOL, `PMID:15154768`, `DOI:10.1021/ci034243x`)** using ChEMBL ALogP (`logS = 0.16 − 0.63·ALogP − 0.0062·MW + 0.066·RB − 0.74·AP`):

| Compound | MW | ALogP | AP (arom/heavy) | ESOL `logS` | Est. Aq. Solubility | Ratio vs `CHEMBL116731` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`CHEMBL116731` (7-F, enol)** | 375.32 | **5.01** | `16/27` (`0.593`) | **`-5.696`** | **`2.02 µM` (`0.76 µg/mL`)** | `1.0×` *(class brick-dust)* |
| `CHEMBL333634` (Floxacrine, 7-Cl) | 407.77 | 4.82 | `12/28`–`16/28` | `-5.66` to `-5.76` | `1.73–2.21 µM` (`0.71–0.90 µg/mL`) | `0.9–1.1×` *(insoluble, `PMID:37367621`)* |
| `CHEMBL116789` (7-Cl, N10-H) | 391.78 | 5.53 | `16/27` | `-6.125` | `0.75 µM` (`0.29 µg/mL`) | `0.37×` |
| `CHEMBL114618` (7-CF3, N10-H) | 425.33 | 5.89 | `16/30` | `-6.516` | `0.31 µM` (`0.13 µg/mL`) | `0.15×` |
| **Safinamide** (`CHEMBL396778`, Ph4) | 302.35 | 2.37 | `12/22` | `-3.215` | **`609 µM` (`184 µg/mL`)** | **`302×`** |
| **Selegiline** (`CHEMBL972`, Ph4) | 187.29 | 2.18 | `6/14` | `-2.428` | **`3,735 µM` (`699 µg/mL`)** | **`1,854×`** |
| **Rasagiline** (`CHEMBL887`, Ph4) | 171.24 | 1.90 | `6/13` | `-2.308` | **`4,918 µM` (`842 µg/mL`)** | **`2,441×`** |

**Benchmark Approved MAO-B Inhibitors (OpenFDA / EMA EPAR + ChEMBL):**

| Drug (MoA) | Human MAO-B `IC50` / `Ki` | MAO-A Selectivity | Clinical Dose & `Cmax,total` | Plasma `fu` | `Cmax,u` & `Cmax,u / IC50` | Key Label Safety Notes |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| **Safinamide** (rev.) | `7.67–9.0 nM` rec. (`CHEMBL2380255`); ~`79 nM` brain mito (FDA); `Ki 450 nM` | **`>1,000×`** (MAOA `IC50 45–365 µM`) | `100 mg` QD (`F=95%`, `t1/2 20–26 h`, `CL 4.6 L/h`) | **`0.11–0.12`** (FDA) | **`~400 nM`** (EMA EPAR) → **`5.1×`** (brain) / **`52×`** (rec.) | Thorough QTc neg. @`350 mg` (`3.5×`); no tyramine restriction ≤`100 mg` |
| **Rasagiline** (irrev.) | `14.0 nM` (`Ki 700 nM`, `kinact 0.0533 min⁻¹`, `CHEMBL1149122`) | ~`14×` (`Ki`) / `50×` (`IC50`) | `1 mg` QD: `Cmax 5.9–8.5 ng/mL` = **`34.5–49.6 nM`** (`F=36%`, `t1/2 3 h`) | **`0.06–0.12`** (FDA; PPB 88–94%) | **`2.07–5.96 nM`** → **`0.15–0.43×`** *(sufficient via covalent trap)* | CYP1A2 substrate; no CYP inh. @`160× Cmax` |
| **Selegiline** (irrev.) | `19.6–20.0 nM` (`Ki 970 nM`, `CHEMBL1156572`) | ~`3,400×` (`67.3 µM`) | `10 mg` PO: `Cmax ~1 ng/mL` = **`5.3 nM`** (`t1/2 2 h`→`10 h` SS) | ~`0.10` *(illustrative lit. est.)* | `~0.53 nM` → `~0.03×` *(covalent)* | Amphetamine metabolites `4–20×` parent `Cmax` |

**`CHEMBL116731` Hypothetical Free-Concentration Math (Reversible Competitive Mode; `fu = 0.01`, typical for `ALogP 5.01`):**
For 50% target occupancy (`Cmax,u = IC50`) and 90% occupancy (`Cmax,u = 9 × IC50`, comparable to clinical safinamide >90% MAO-B inhibition at >20 mg):
- If `IC50 = 10 nM`: **50% occ** requires `Cmax,total = 1.00 µM` (`0.38 µg/mL`); **90% occ** requires **`9.00 µM`** (`3.38 µg/mL`, **`4.5×` above ESOL `2.02 µM`!**).
- If `IC50 = 100 nM`: **50% occ** requires `10.0 µM` (`5.0×` ESOL); **90% occ** requires **`90.0 µM`** (`33.8 µg/mL`, **`45×` above ESOL!**).
- If `IC50 = 1,000 nM`: **50% occ** requires `100 µM` (`50×` ESOL); **90% occ** requires **`900 µM`** (`338 µg/mL`, **`447×` above ESOL!**).
- **Worse with `fu = 0.005` or CNS `Kp,uu < 1`:** Required `Cmax,total` doubles (or increases by `1/Kp,uu`). Moreover, **achieving a `≥30×` hERG / Complex III safety margin** requires those off-target `IC50,u` values to stay **`≥270 nM`** even in the optimistic `10 nM` MAO-B case, and **`≥2.7 µM`** at `100 nM`. Chronic dosing is therefore **high-risk** unless potency is `<10–30 nM` *and* ALogP/solubility are dramatically improved (or a selective pulse/reversible indication exists — yet MAO-B neuroprotection/geroscience is inherently **chronic**, competing against low-cost generics selegiline/rasagiline and QTc-clean safinamide).

---

## 6. Consolidated FTO & Liability Gate Table

| Dimension | Rating | Key Quantitative Evidence / Citation | Required De-Risking Experiment |
| :--- | :---: | :--- | :--- |
| **FTO / Patents** | **PASS (Weak IP)** | `PMID:1404226` (1992 prior art); `US3947449` expired; `WO2024258904A1` malaria-only | Counsel check if redesigning novel analogs vs `WO2024258904A1` |
| **Target Validation** | **RED (Gap)** | `0` MAO-B hits across 61 analogs (`≥0.40` Tanimoto); `md_verdict: null`; racemate/tautomer unresolved | Enantiopure `3R`/`3S` orthogonal LC-MS MAO-B & MAO-A `IC50`/`Ki` + reversibility |
| **Assay Interference** | **AMBER-RED** | Acridinedione fluorescence/BSA binding (`PMID:39855466`); ESOL `2.02 µM` aggregation risk | Triton X-100 titration, DLS, Amplex Red counter-screen |
| **Solubility / PK** | **RED** | `ALogP 5.01` (Ro5=1), ESOL `2.02 µM` (`302–2,441×` worse than approved drugs), `fu` risk | Kinetic/thermodynamic solubility (pH 7.4/FaSSIF), `logD7.4`, PPB, HLM/MLM, `Kp,uu` |
| **Class Toxicity (Vascular)** | **RED** | Floxacrine periarteritis & bleeding (`PMID:21673977`); `CHEMBL326628` 4–5/5 toxic deaths @160–640 mg/kg SC | 14–28 d rat/dog repeat-dose histopathology + coagulation (PT/aPTT) **if potency <30 nM** |
| **Mito Complex III** | **AMBER-RED** | Acridinediones inhibit *P. falciparum* `bc₁` (`CHEMBL116408`, `PMID:22547613`, `PMID:25176157`) | Human Complex III enzymatic `IC50` + HepG2 Glu/Gal Seahorse |
| **Ames / hERG / CYP / DILI** | **RED (Untested)** | `0` datasets; tricyclic chromophore + `ALogP 5.01` + F/CF3 | Ames ±S9, MNT, Topo II (`PMID:36768852`), 3T3 phototox, manual hERG, CYP panel, GSH trap |

## 7. Prioritized Go / No-Go Decision Path
**Deprioritize for direct repurposing/advancement (`DOWNGRADE_RISK`).** Spend minimal gating budget only in strict sequence: **(1)** verify/run 100 ns MD on **both enantiomers and both tautomers**; **(2)** measure **kinetic solubility + orthogonal LC-MS hMAO-B / hMAO-A `IC50` + human Complex III** (Go threshold: **`MAO-B IC50 ≤ 50 nM`, `MAO-A/B ≥ 100×`, `Complex III ≥ 10 µM`**); **(3)** only if Go, execute **Ames ±S9, hERG, CYP TDI, MLM/HLM, and polarity-lowering SAR** (target `ALogP ≤ 3.5`, ESOL `≥ 50 µM`, novel CoM space clear of `WO2024258904A1`). Otherwise **terminate**.