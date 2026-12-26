<!-- task_key=deep_red_team:nnmt_NNMT_W1_02:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `NNMT_W1_02` (Tier 6, Round 3)

**Candidate ID:** `nnmt_NNMT_W1_02` | **Target:** Human NNMT (`CHEMBL2346486`, UniProt `P40261`, EC `2.1.1.1`, 264 aa)
**SMILES:** `NC(=O)c1c(CO)[nH]c2cc(Cl)ccc12` (**6-chloro-2-(hydroxymethyl)-1H-indole-3-carboxamide**)
**Formula / MW:** `C10H9ClN2O2` | MW **224.647 Da** (exact mass `224.0353 Da`) | **15 heavy atoms (HA)**
**Prior Status:** `PROMISING_NOVEL` (`consensus_kcal = -9.397`, `QED = 0.7213`, `SA = 2.46`, `max_tanimoto = 0.2157`, `md_verdict = null`, 0 assays)
**Red-Team Verdict:** **`DOWNGRADE_RISK`** *(no confirmed patent block, but severe MoA, reactive-metabolite, metabolite-repurposing/NMDA, INMT-selectivity, PK/safety, and validation gaps preclude `CONFIRMED`)*

---

## 1. Executive Synthesis & Verification Scope

`NNMT_W1_02` is a compact neutral fragment (`MW 224.65 Da`, Ertl `TPSA = 79.11 Å²` [primary amide `43.09` + indole NH `15.79` + primary OH `20.23`], Lipinski `HBD = 3` [4 donor H atoms], `HBA = 4`, estimated qualitative `cLogP` uncomputed locally due to absent RDKit). While it avoids the 2-carboxylic acid of its closest ChEMBL neighbor (`CHEMBL42415`) and shows **no exact patent match** or ChEMBL analog at `>= 0.70` Tanimoto, six red-team findings force a **`DOWNGRADE_RISK`**:

1. **Mechanistic mismatch vs. docking templates (`9GVW`/`9GVM`):** Both PDB structures co-crystallize AstraZeneca *turnover* substrates/products whose nucleophilic pyridine sp² nitrogen undergoes NNMT/SAM methylation into a cationic pyridinium (`PMID:40209950`). Indole `N1` is non-nucleophilic (`10-π` aromatic sextet), breaking the turnover mechanism and making the docking-implied **`Kd = 129.4 nM` (`LE = 0.626 kcal/mol/HA`)** suspiciously optimistic without MD (`md_verdict = null`) or binding data.
2. **Metabolic re-emergence of the NMDA/GluN1 off-target liability:** Stepwise ADH/CYP/ALDH oxidation of the `2-CH2OH` alcohol yields **`CHEMBL42415`** (`3-carbamoyl-6-chloro-1H-indole-2-carboxylic acid`), an established **NMDA/GluN1 glycine-site antagonist (`IC50 = 810 nM`, `CHEMBL330`)** — negating the claimed "sans 2-COOH NMDA" de-risking if hepatic oxidation occurs in vivo, while introducing acyl-glucuronide DILI risk.
3. **Unflagged reactive electrophile (`0 PAINS/Brenk` false negative):** `2-(Hydroxymethyl)-1H-indoles` (analog class: `1H-indole-2-methanol`, CAS `24621-70-3`) can dehydrate or undergo phase-II activation (sulfation/acetylation) to transient electrophilic **indole-2-methide / aza-fulvene** species capable of nucleophilic trapping or oligomerization.
4. **High homology selectivity risk against `INMT`:** Human `NNMT` (`P40261`) shares **54.1% global identity** (`144/266` aligned positions) with `INMT` (`O95050`, 263 aa), which specifically methylates endogenous **indoles** (tryptamine/serotonin).
5. **Unproven free-concentration safety margin:** Scaling from oral benchmark `JBSNF-000088` (`6-MNA`), realistic fragment potency (`2–10 µM`) would demand exposures overlapping potential hERG and NMDA-metabolite liability zones.
6. **Public database gaps:** Live `PubChem` REST returned `HTTP 429` (pre-fetch + retry), so `CID:0` novelty could not be independently re-verified against live PubChem, though `ChEMBL`, `EuropePMC`, and exact-name web/Google Patents queries returned 0 matches.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

No exact claims covering `6-chloro-2-(hydroxymethyl)-1H-indole-3-carboxamide` or `2-(hydroxymethyl)-1H-indole-3-carboxamide` were indexed on Google Patents, WIPO, or EuropePMC (`0` hits for `6-chloro-1H-indole-3-carboxamide`). However, the NNMT IP landscape is densely populated by **distinct heterocyclic and bisubstrate scaffolds**, and broad Markush coverage in `WO2023129513` (and non-NNMT indole-3-carboxamide filings) requires professional structure-based FTO clearance before synthesis.

| Patent / Reference | Assignee / Lead | Core Scaffold & Mechanism | Relevance / FTO Assessment vs. `NNMT_W1_02` |
| :--- | :--- | :--- | :--- |
| **`WO2025149628A1`** *(pub. Jul 2025; prio. Jan 2024)* | AstraZeneca AB | Piperidine derivatives with pyrazole & bicyclic heteroaromatics (e.g., quinoline / pyrido-pyrimidine); clinical lead **`AZD4248`** (`NCT07024823`) | **Low direct overlap** (no 6-Cl-2-CH2OH-indole-3-CONH2 core); defines commercial bar in CKD/DKD and flags hERG/DDI hurdle. |
| **`WO2022211627A1`** | N.I. Martin et al. *(Leiden)* | Nucleoside/nucleotide bisubstrate SAM–NAM mimetics (`CHEMBL4553052` / `II559` class) | **Low direct overlap**; bisubstrate scaffolds, not neutral indole fragments. |
| **`WO2021025975A1`** | Eli Lilly & Co. | Pyrimidine-5-carboxamide NNMT inhibitors (e.g., 2-chloro-4-{[1-(hydroxymethyl)cyclopropyl]amino}pyrimidine-5-carboxamide) | **Low-moderate conceptual overlap** (shares chloro + hydroxymethyl + primary carboxamide motifs on pyrimidine, not indole). |
| **`WO2023129513`** | Harvard College | Small-molecule NNMT inhibitors (oncology/tumor growth) | **Unresolved Markush risk**; full claims must be reviewed via SureChEMBL/CAS Formulus for fused bicyclic 3-carboxamides. |
| **`WO2025129168A1`** | *Triazolone series* | Triazolone-piperidine oral NNMT inhibitors | **Low direct overlap** (non-indole core). |
| **JBSNF series** (`PMID:29483571`, `PMID:36104373`) | Sanofi / Jubilant | `JBSNF-000088` (6-methoxynicotinamide) & `JBSNF-000028` (tricyclic NNMT inhibitor) | **Prior art benchmark**; confirms NAM-pocket binding via Tyr204/Leu164 stacking and slow-turnover methylation. |
| **1992 NMDA literature** (`CHEMBL1126381`, `DOI:10.1016/S0960-894X(00)80444-8`) | Academic / Legacy | 6-Cl-1H-indole-2-carboxylic acids (`CHEMBL42415`, `CHEMBL43307`) | **Expired IP** (>20 yrs), but critical **chemical/safety prior art** (`2-COOH` NMDA glycine-site pharmacophore). |

**Bottom-line FTO:** **Not a `PATENT_BLOCK`**, but **incomplete Markush clearance** (`WO2023129513`, PAI-1 `2-hydroxymethylindole` filings, and `6-Cl-indole-3-carboxamide` intermediates such as `PF-06409577` kinase/AMPK class `CHEMBL3891221`) warrants a paid structure-searchable patent audit prior to lead nomination.

---

## 3. Structural Validity, `9GVW`/`9GVM` MoA Audit & ChEMBL Close Analogs

### 3.1 Critical Docking & Mechanism Check (`9GVW` / `9GVM`)
* **`9GVW`** (1.241 Å, `SAH` + `A1IPO` = `4-methoxy-2,3-dimethyl-pyridine`, MW `137.18 Da`) and **`9GVM`** (1.67 Å, `SAH` + `A1IPM` = `1,4-dimethyl-6-(methylamino)pyridine-3-carboxamide`, MW `180.23 Da`) both derive from **Åkerud et al., *J. Biol. Chem.* 2025 (`PMID:40209950`, `DOI:10.1016/j.jbc.2025.108492`)**.
* All verified active residues cited in the task (`LEU164`, `ASP167`, `ALA168`, `ASP197`, `ALA198`, `SER201`, `TYR203`, `TYR204`, `SER213`, `ALA247`) match UniProt `P40261`. In `JBSNF-000028`, stacking occurs between `TYR204` and `LEU164` (`PMID:36104373`), while `A1IPM`/`JBSNF-000088` are **positively charged N-methylpyridinium products** tightly stabilized with **SAH**.
* **Fatal mechanistic caveat:** `NNMT_W1_02` cannot mimic the N-methylation turnover mechanism of `9GVW`/`9GVM` because indole `N1` is **non-basic / non-nucleophilic** (lone pair delocalized in aromatic sextet). Moreover, **0 of 593** `CHEMBL2346486` bioactivity entries correspond to simple `1H-indole-3-carboxamide` small fragments.
* **Thermodynamic sanity check:** At `298.15 K`, `ΔG = -9.397 kcal/mol` implies:
  $$K_d = \exp\!\left(\frac{-9.397}{0.0019872 \times 298.15}\right) = 1.294 \times 10^{-7}\,\text{M} = 129.4\,\text{nM}\quad (\text{LE} = 0.626\,\text{kcal/mol/HA})$$
  An LE of `0.626` for a **neutral, non-covalent, non-turnover 15-HA fragment** exceeds typical physical binding efficiency (~`0.30–0.45 kcal/mol/HA` for non-covalent NAM-pocket hits; contrast `JBSNF-000088`, `MW 152.15 Da`, `11 HA`, `hNNMT IC50 = 1.8–2.4 µM` even *with* slow turnover!).

### 3.2 ChEMBL Close-Analog & Substructure Analysis
Notice why the prior task reported `max_tanimoto = 0.2157`: that score likely compared `NNMT_W1_02` solely against **known NNMT actives** (pyridines, quinolines, tricyclics, bisubstrates). Across **all of ChEMBL**, **0 compounds reach `>= 0.70` similarity**, yet **closest analogs (`47–62.5%`) expose the exact NMDA/GluN1 legacy series**:

| ChEMBL ID | ChEMBL Sim. | Key Change vs. `NNMT_W1_02` | Primary Verified Target & Activity | Doc / Ref |
| :--- | :---: | :--- | :--- | :--- |
| **`CHEMBL42415`** | **62.5%** | `2-CH2OH` → **`2-COOH`** *(exact metabolic oxidation product!)* | `CHEMBL330` (NMDA/GluN1 Gly site): **`IC50 = 810 nM`** (`pChEMBL = 6.09`) | `CHEMBL1126381` (1992) |
| **`CHEMBL285694`** | 59.5% | `3-CONH2` → `3-CH2COO- Na+` *(keeps `2-CH2OH`)* | `CHEMBL1907608` (NMDA Gly site): `Ki > 30,000 nM` | `CHEMBL1125656` |
| **`CHEMBL1206584`** | 59.5% | `3-CONH2` → `3-CH2COOH` *(keeps `2-CH2OH`)* | No bioactivities deposited | — |
| **`CHEMBL43307`** | 51.2% | Swaps `2-COOH` / `3-CH2OH` | `CHEMBL330` (NMDA/GluN1 Gly site): **`IC50 = 9,000 nM`** (`pChEMBL = 5.05`) | `CHEMBL1126381` (1992) |
| **`CHEMBL280179`** | 47.8% | `2-CH2OH` → `2-COOH`, `3-CONH2` → `3-CH2CONH2` | `CHEMBL1907608` (NMDA Gly site): **`Ki = 1,180 nM`** (`pChEMBL = 5.93`) | `CHEMBL1125656` |
| **`CHEMBL3416861`** | *Substr.* | `6-Cl-indole-3-CONR2` *(2-H)* | `LogD = 3.7`, Aq. sol. `4.0 µg/mL` (pH 6.5); Oxytocin `Ki = 7,524 nM` | `CHEMBL3414481` |
| **`CHEMBL312729`** | *Substr.* | `N1-PhSO2-6-Cl-indole-3-CONH2` | MT4 `CC50 = 200 µM` (low cytotoxicity) | `CHEMBL1145983` |

*(Note: 59 ChEMBL molecules contain the `6-Cl-1H-indole-3-carboxamide` core, none tested against `CHEMBL2346486`.)*

### 3.3 Methyltransferase Selectivity Risk (`NNMT` vs `INMT` / `PNMT`)
* Pairwise global sequence alignment (verified from UniProt FASTA):
  * `NNMT` (`P40261`, 264 aa) vs **`INMT`** (`O95050`, 263 aa): **54.1% identity (`144/266`)** — `INMT` (`CHEMBL2131`) endogenously methylates **indoles** (tryptamine, serotonin, dopamine; `PMID:41008295`).
  * `NNMT` (`P40261`) vs **`PNMT`** (`P11086`, 282 aa): **38.2% identity (`109/285`)**.
* Benchmark potent NNMT inhibitors highlight how delicate MT selectivity is: `CHEMBL5194905` (`hNNMT IC50 = 1.1 nM`, HEK293 `400 nM`, `INMT > 100 µM`, `PMID:35904556`), `CHEMBL5408922`/`II559` (`Ki = 1.2 nM`, `769-P IC50 = 140 nM`, PAMPA `0.5×10⁻⁶ cm/s`, `PMID:37523719`), and `LL320`/`II399` (`Ki,app = 6.8/5.9 nM`, chemoproteomic off-targets `RNMT`, `DPH5`, `SAHH`, `SHMT2`, `MEPCE`, `PMID:38181447`). An **unadorned indole fragment** carries elevated `INMT` off-target risk until counter-screened.

---

## 4. Benchmark PK, Free-Concentration Math & Clinical Context

**Reference NNMT Inhibitors & Clinical Bar:**
* **`JBSNF-000088` (`CHEMBL4206972`, 6-MNA, `MW 152.15 Da`):** `hNNMT IC50 = 1.39–2.37 µM` (`1,388 nM` `CHEMBL5214992`; `1,800 nM` `CHEMBL5223061`; `2,365 nM` `CHEMBL4184280`), `mNNMT = 5.0 µM`, `U2OS = 1.6 µM`, `3T3-L1 = 6.3 µM` (`PMID:29483571`). Mouse PO `10 mg/kg`: `F ~40%`, `Tmax ~0.5 h`, `t1/2 ~0.4–0.5 h`, `Cmax = 3,568 ng/mL = 23.45 µM` *(high clearance necessitates `50 mg/kg BID` in DIO studies)*.
* **`JBSNF-000028` (`PMID:36104373`):** Improved glucose tolerance **even in *NNMT-KO* mice** — proving non-NNMT pharmacology can confound small-molecule efficacy readouts!
* **Non-SAM-mimetic bisubstrate `16` (`PMID:41982718`, 2026):** `IC50 = 8.4 nM` with renal distribution.
* **Clinical NNMT benchmark — `AZD4248` (`NCT07024823`, AstraZeneca, Phase 1 `RECRUITING`, started `2025-06-09`, `n = 192`):** Oral SAD/MAD + IV in healthy volunteers & CKD/T2D (`DKD`). Crucially, Part E explicitly tests **midazolam (`CYP3A4`) and metformin (`OCT2`/`MATE1`/`MATE2-K`) DDI** plus serum **creatinine** monitoring — reflecting endogenous **1-MNA**'s role as an OCT2/MATE biomarker (`PMID:39997705`, `PMID:39497599`, `PMID:42746801`). Notably, **hERG liability** was cited as a central medicinal-chemistry hurdle in optimizing AstraZeneca's NNMT series to `AZD4248`.

### Quantitative Free-Concentration (`Cmax,u`) Scenario Table *(Assumed Benchmark Scaling — ZERO Experimental PK for `NNMT_W1_02`)*
Scaling `JBSNF-000088`'s `10 mg/kg PO` `Cmax` (`3,568 ng/mL`) by MW (`224.65 Da`) gives an illustrative `Cmax,total = 15.88 µM` (`10 mg/kg`) or **`79.4 µM` (`50 mg/kg`)**.

| Assumed `fu` *(plasma)* | `Cmax,u` @ `10 mg/kg` | `Cmax,u` @ `50 mg/kg` | `Cmax,u / Kd` *(dock `0.13 µM`, @10)* | `Cmax,u / IC50` *(frag `2 µM`, @10)* | `Cmax,u / IC50` *(frag `10 µM`, @10)* | `hERG 30 µM / Cmax,u` *(@50 mg/kg)* | `Cmax,u(@50) / NMDA` *(`0.81 µM`, if full conv.)* |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`0.10`** | `1.59 µM` | `7.94 µM` | `12.3×` | `0.79×` | `0.16×` | **`3.8×`** *(fails ≥30×)* | `9.8×` *(5% conv. = `0.40 µM`)* |
| **`0.20`** | `3.18 µM` | `15.88 µM` | `24.5×` | `1.59×` | `0.32×` | **`1.9×`** *(fails ≥30×)* | `19.6×` *(5% conv. = `0.79 µM`)* |
| **`0.30`** | `4.76 µM` | `23.82 µM` | `36.8×` | `2.38×` | `0.48×` | **`1.3×`** *(fails ≥30×)* | `29.4×` *(5% conv. = `1.19 µM`)* |

**Interpretation:** Unless `NNMT_W1_02` proves genuinely sub-micromolar (`IC50 <= 0.1–0.3 µM`), chronic dosing targeting `Cmax,u/IC50 >= 3×` pushes exposures directly into **`hERG < 4×` margin territory** (unacceptable for aging) and **CNS NMDA/GluN1 engagement** even at **5–10% metabolic conversion** to `CHEMBL42415`!

---

## 5. Master FTO, Assay-Interference & Safety Liability Matrix

| Liability Domain | Status / Severity | Specific Evidence & Mechanistic Basis | Mandatory De-Risking Assay / Gate |
| :--- | :---: | :--- | :--- |
| **FTO / Patents** | **Moderate** *(uncertain)* | 0 exact hits on Google Patents; distinct from `WO2025149628A1`, `WO2022211627A1`, `WO2021025975A1`; `WO2023129513` Markush unverified. | Paid Markush FTO search (`SureChEMBL` / `CAS`) before med-chem scale-up. |
| **MoA / Docking Validity** | **HIGH** | Indole `N1` cannot undergo `9GVW`/`9GVM` turnover N-methylation (`PMID:40209950`); `LE = 0.626` suspicious; `md_verdict = null`. | SPR/ITC + enzymatic `hNNMT` `IC50`/`Ki` + LC-MS turnover check *(confirm +/- methylation)* + 100 ns MD. |
| **Reactive Metabolite (`0 PAINS/Brenk` miss)** | **HIGH** | `2-CH2OH-indole` can dehydrate/conjugate to electrophilic **indole-2-methide / aza-fulvene**; not flagged by standard PAINS/Brenk SMARTS. | Aqueous pH 2/7.4 stability, **GSH/KCN trapping** in HLM/hepatocytes (+SULT/PAPs), covalent binding. |
| **NMDA/GluN1 Metabolite Liability** | **HIGH** | Metabolic oxidation of `2-CH2OH` → `2-CHO` → **`CHEMBL42415`** (`2-COOH`), known **NMDA/GluN1 `IC50 = 810 nM`** (`CHEMBL330`). | Hepatocyte MetID (quantify `2-CHO`/`2-COOH` + acyl glucuronide); parent + `CHEMBL42415` **GluN1** counter-screen (`10 µM`). |
| **INMT / MT Selectivity** | **HIGH** | `54.1%` global identity `NNMT`–`INMT` (`O95050` methylates indoles, `PMID:41008295`); `38.2%` vs `PNMT`. | Counter-screen **`hINMT` (`CHEMBL2131`)**, `hPNMT` (`CHEMBL4617`), and SAM-MT panel (target `>= 100×` SI). |
| **AMES / Genotoxicity** | **Unassessed (HIGH)** | Potential electrophilic indole-2-methide / aldehyde metabolite; no AMES or micronucleus data. | **Mini-AMES ± S9** (TA98/TA100/TA1535/TA1537) + *in vitro* MNT before any repeat-dose in vivo study. |
| **hERG / QT Liability** | **Unassessed (MOD-HIGH)** | AstraZeneca flagged hERG as major hurdle in NNMT optimization; neutral MW 225 reduces risk vs basic amines, but high frag dose erodes margin. | Automated patch-clamp **hERG** (`IC50` target `> 30 µM` and `IC50/Cmax,u >= 30×`). |
| **DILI / CYP / DDI** | **Unassessed (MOD-HIGH)** | `Indole-3-carboxamides` undergo CYP oxidative clearance (`STS-135`, `PMID:32003945`); `2-COOH` metabolite risks **acyl glucuronide**; `1-MNA` confounds `OCT2/MATE` (`NCT07024823`). | CYP3A4/2D6/2C9 TDI + MBI, **OCT2/MATE1/MATE2-K** inhibition, BSEP, HepG2/primary hepatocyte cytotoxicity. |
| **Assay Interference** | **Low-Mod** | 0 PAINS/Brenk; low MW limits aggregation, but UV-absorbing indole chromophore & potential instability can artifact fluorescence/luminescence readouts. | Orthogonal **RapidFire-MS / LC-MS 1-MNA** readout (non-optical) + detergent sensitivity + DLS check. |
| **Chronic Aging / On-Target Safety** | **HIGH** | **No clinical longevity validation** (`AZD4248` is CKD/T2D Phase 1); chronic SAM/SAH & NAD+ shifts require hepatic, epigenetic, & *NNMT-KO* specificity controls (`PMID:36104373`). | Confirm on-target rescue fails in *NNMT-KO* cells/mice; pulse vs chronic PK/PD dosing comparison. |

---

## 6. Recommended Prioritized Go/No-Go Plan

1. **Gate 1 (Computational, <1 week, low cost):** Run 100 ns MD simulation of `NNMT_W1_02` in `9GVW`/`9GVM` (+SAH & +SAM), dock into **`INMT`**, check live `PubChem` CID novelty when rate limits clear, and audit `WO2023129513` Markush claims.
2. **Gate 2 (Biochemical & Chemical Stability):** Synthesize `NNMT_W1_02` alongside its predicted metabolite **`CHEMBL42415`** as control. Measure orthogonal LC-MS **`hNNMT IC50/Ki`**, **`hINMT`**, **`hPNMT`**, pH 2/7.4 stability, and **NNMT turnover** (confirm methylation or non-turnover). **Kill criterion:** `hNNMT IC50 > 5 µM` without clear growing vector, OR `SI(INMT/NNMT) < 20×`, OR aqueous degradation (`t1/2 < 24 h`).
3. **Gate 3 (Metabolism & Early Safety):** Human/mouse hepatocyte **MetID + GSH/PAPs trapping** (specifically quantifying `CHEMBL42415` and indole-2-methide adducts), **`GluN1` (NMDA) radioligand panel**, **mini-AMES ± S9**, **hERG**, **CYP3A4 TDI**, and **`OCT2/MATE1`**.
4. **Medicinal-Chemistry Pivot (if active):** Replace the metabolically labile **`2-CH2OH`** with a non-oxidizable, non-eliminating H-bond donor/acceptor isostere (e.g., `2-CONH2`? steric; `2-CH2OCH3`, `2-CF2H`, or `2-NHCH3`/pyrazole-fused core) or pivot to a **nucleophilic azaindole/pyridine core** capable of productive `9GVW`/`9GVM` turnover trapping while minimizing `INMT` affinity.