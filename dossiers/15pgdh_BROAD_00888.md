# Tier 1 Primary Audit — Camicinal (`GSK962040` / `BROAD_00888`) × 15-PGDH (`CHEMBL1293255`)

**Verdict:** `UNCERTAIN_NEEDS_DATA` | **Regimen Fit:** `INTERMITTENT_PULSE_ONLY`
**Summary:** Camicinal (`GSK962040`, `CHEMBL489095`, CAS `923565-21-3`) is a novel, drug-like investigational motilin receptor (`MLNR`/`GPR38`, `EC50=12.6 nM`) agonist with clean outpatient Phase 2 safety through 12 weeks (25 mg QD) and 4 weeks (125 mg QD), yielding unbound `Cmax,u=213–682 nM`. **Blocking gaps:** (1) zero experimental 15-PGDH or MD data, with an apolar docking pose (`-9.981 kcal/mol`, `1/15` polar, misses catalytic `TYR151`/`SER138`/`LYS155`); (2) clinical `Cmax,u` sits **4.2–54× above `MLNR` `EC50`**, driving obligatory GI prokinetic effects absent in rodents; (3) unpublished human absolute `%F` (`NCT01267071`), ketoconazole DDI (`NCT01039974`), and TQT data, plus `CYP3A4` TDI (`26 µM`), `CYP3A7` inhibition (`3.38 µM`), and a `23.2×` hERG margin at 125 mg QD D28.

## 1. Identity, Physicochemistry & Access

|Property|Value (Verified Source)|
|---|---|
|**Names / IDs**|Camicinal (USAN/INN); `GSK962040`, `GSK962040B`, `BROAD_00888`; CID `15984937`; `CHEMBL489095` (base), `CHEMBL489679` (HCl); UNII `3C8348951H`; CAS `923565-21-3`|
|**InChIKey / Formula**|`RZKDEGZIFSJVNA-IBGZPJMESA-N` / `C25H33FN4O`|
|**SMILES**|`C[C@H]1CN(Cc2ccc(CC(=O)N3CCC(Nc4cccc(F)c4)CC3)cc2)CCN1`|
|**Properties**|MW `424.56`; ALogP `3.27` (XLogP `3.3`); TPSA `47.61 Å²`; HBD `2`; HBA `4` (ChEMBL)/`5` (PubChem); RotB `6`; QED `0.7474`; `0` Ro5 violations|
|**Regulatory Status**|Investigational only; **not FDA/EMA-approved, not OTC, not generic**. 11 CT.gov trials (6 Ph1, 5 Ph2; *no Ph3 registered despite ChEMBL `max_phase:3.0` / PubChem `"Phase 3"` flag*).|
|**Supply / Patents**|**40 vendors** in PubChem (TargetMol, Adooq, Molport, AstaTech, AbaChemScene, Biorbyt, Alfa Chemistry). `141` PubChem-linked patents (e.g., `CA-2616513-C`, `BR-PI0613987-A2`, `AU-2017261372-B2`); FTO review needed.|

## 2. Novelty, Docking Critique & Pharmacology

**Target Novelty (`15-PGDH` / `HPGD`, UniProt `P15428`, `CHEMBL1293255`):**
- **PubMed / EuropePMC:** `0/70` EuropePMC records for `camicinal`/`GSK962040` mention `15-PGDH`, `HPGD`, `hydroxyprostaglandin`, `PGE2`, or `SW033291` in title/abstract (13 full-text hits are broad GPCR/GI reviews).
- **ChEMBL / PubChem:** `0` bioactivities on `CHEMBL1293255` for camicinal (`34` ChEMBL records) or `11` close analogs (≥70% sim., e.g., `CHEMBL474130`, `CHEMBL489094`, `CHEMBL489480`, `CHEMBL523933`). **Inactive** in 5 PubChem ALDH screens (`ALDH2/1A3/1A2/3A1`: `AID:2061308`, `2061312`, `2061315`, `2202376`, `2202377`)—no pan-dehydrogenase promiscuity seen, though 15-PGDH is an SDR, not ALDH.
- **Chemotype:** `max_tanimoto=0.20`. Chiral 3-methylpiperazinylmethyl phenylacetyl 4-(3-fluoroanilino)piperidine is distinct from canonical 15-PGDH inhibitors: `SW033291` (`CHEMBL4061483`, `IC50=2.2 nM`, `Ki=0.1 nM`, `PMID:28398755`, `PMID:26068857`), quinoxalines (`CHEMBL5214995`, `PMID:36322935`), and 2025 bicyclics (`CHEMBL6151495`, `IC50=0.05 nM`, `PMID:40104792`).

**Pose Audit (PDB `2GDZ`, `8CVN`/`8CWL`; `PMID:36774348`):**
- Consensus **`-9.981 kcal/mol`** (`conf1=-10.129`, `conf2=-9.833`; `15` contacts, **`1` polar**).
- Contacts: `GLN148_A` (essential NAD+/PGE2 binding site; mutagenesis abolishes activity), `NAD302_A`, `LEU139_A`/`ALA140_A`/`MET143_A` (adjacent to catalytic `SER138`), and `GLY184_A`/`PHE185_A`/`ILE190_A`/`LEU191_A`/`ILE194_A` (hydrophobic pocket flanking `PRO186–GLY187`).
- **False-Positive Risk:** Misses catalytic proton acceptor **`TYR151`**, **`SER138`**, and **`LYS155`**. With `14/15` apolar contacts, rigid docking onto `2GDZ` risks lipophilic-packing bias (`ALogP 3.27`, 31 heavy atoms), lacks MD (`md_verdict:null`), and ignores induced-fit dimer pocket dynamics (`8CVN`/`8CWL`, `PMID:36774348`). Target benchmark potency is `0.05–2.5 nM`.

|Target (ID / UniProt)|Assay / Source|Potency|Implication|
|---|---|---|---|
|**Motilin receptor** (`CHEMBL2203`/`O43193`)|CHO FLIPR (`PMID:19191554`)|`EC50=12.6 nM` (IA `0.9`)|**Confounder:** `4.2–54×` exceeded in humans|
|Motilin receptor (2°)|COS-7 (`PMID:35051575`)|`EC50=970 nM` (rabbit `42 nM`)|Assay-dependent; PD confirmed in vivo|
|**Ghrelin receptor** (`CHEMBL4616`/`Q92847`)|Agonist (`PMID:19191554`)|`EC50>1,000 nM`|`>80×` selective vs `MLNR`|
|**hERG / KCNH2** (`CHEMBL240`/`Q12809`)|Binding (`PMID:19191554`)|`IC50=15.85 µM` (`pChEMBL 4.80`)|`23.2×` at 125 mg D28; QTc-negative|
|**CYP3A4** (`CHEMBL340`/`P08684`)|TDI DEF/7BQ (`PMID:19191554`)|`IC50=26 / 69 µM` (`1.4×` shift)|MBI/DDI risk; keto trial unpublished|
|**CYP3A7** (GeneID `1551`)|Cell qHTS (`AID:1963596`)|`AC50=3.38 µM` (`51%` eff.)|Fetal/extrahepatic CYP3A inhibition|
|**CYP2D6** (`CHEMBL289`/`P10635`)|Biochem/qHTS (`AID:1645840`)|`IC50=34 µM` / `AC50=11.99 µM`|Low systemic risk (`≥18×` > `Cmax,u`)|
|**CYP1A2/2C9/2C19**|Biochem (`PMID:19191554`)|`IC50>100 µM`|Negligible DDI risk|
|**HDAC6** (`CHEMBL1865`)|Enzymatic (`CHEMBL4808148`)|`44.9%` vs `-0.8%` (custom)|Substrate artifact|
|**Cytotoxicity qHTS**|`AID:1296008` (`PMID:31498718`), `1296009`|`AC50=18.4–20.6 µM` (partial)|High-µM amine tox (`27–97×` > `Cmax,u`)|

## 3. Quantitative Human Oral PK & Free-Concentration Math

- **Bioavailability (`%F`) & First-Pass:** Rat **`48%`**, dog **`51%`**; human `CLint=0.6 mL/min/g` (low, `CHEMBL1140927`, `PMID:19191554`). **Human absolute `%F` is unpublished** despite completed `[14C]`-IV microtracer trial `NCT01267071` (`n=8`, 2010). Trials report linear, dose-proportional absorption (`PMID:26924243`)—**no phytosome/liposomal delivery needed**. Severe ICU gastroparesis delayed/ablated early absorption in `2/15` patients (`PMID:27476581`).
- **Protein Binding & `t1/2`:** Human PPB **`83.0%` (`fu=0.17`)**, rat `63.0%` (`PMID:19191554`). Terminal `t1/2` is unposted in CT.gov (`not analyzed` in `NCT01262898`; `AUC(0-t)` likely spans `0–24 h` given `4,083 ng·h/mL` at `50 mg` vs `NCT01602549` `AUC(0-5.5)=1,633`). From QD accumulation (`Rac=1.72–2.23×`) and D28 `Cmax→Ctrough` decay (`21.9 h`), **implied effective `t1/2 ≈ 15–28 h`** (`19.1–28.0 h` from `AUC Rac`; `14.5–20.4 h` from `Cmax/Ctrough`). Steady-state holds flat D28–D84 (`NCT02210000`).
- **BBB / CNS:** Unmeasured experimentally. Physicochemistry (`MW 424.6`, `TPSA 47.61 Å²`, `HBD 2`, `ALogP 3.27`) permits passive BBB crossing; P-gp efflux unknown.

|Regimen / Cohort (CT.gov)|Time|`Cmax` (`ng/mL`)|Tot. (`nM`)|`Cmax,u` (`nM`, `fu=0.17`)|`AUC` (`ng·h/mL`)|`MLNR` `Cu/EC50`|`hERG`/`Cu`|`3A4` TDI/`Cu`|
|---|---|---|---|---|---|---|---|---|
|10 mg QD, T1/2D (`NCT01262898`)|D1/D28|`70.2`/`131.7`|`165`/`310`|**`28.1`/`52.7`**|`855`/`1,908` (`0–t`)|`2.2×`/`4.2×`|`564×`/`301×`|`925×`/`493×`|
|25 mg QD, T1/2D (`NCT02210000`)|D28/D84 `Ct`|`171.8`/`166.4`|`405`/`392`|**`68.8`/`66.6`**|—|`5.5×`/`5.3×`|`231×`/`238×`|`378×`/`390×`|
|50 mg QD, T1/2D (`NCT01262898`)|D1/D28|`385.7`/`531.0`|`909`/`1,251`|**`154.5`/`212.6`**|`4,083`/`7,347` (`0–t`)|`12.3×`/`16.9×`|`103×`/`74.5×`|`168×`/`122×`|
|50 mg QD, PD (`NCT01602549`)|D1/D8|`501.0`/`788.3`|`1,180`/`1,857`|**`200.6`/`315.6`**|`1,633`/`3,037` (`0–5.5h`)|`15.9×`/`25.1×`|`79.0×`/`50.2×`|`130×`/`82.4×`|
|125 mg QD, T1/2D (`NCT01262898`)|D1/D28|`1,240`/`1,703`|`2,920`/`4,012`|**`496.4`/`682.0`**|`12,912`/`22,173` (`0–t`)|`39.4×`/`54.2×`|`31.9×`/**`23.2×`**|`52.4×`/`38.1×`|
|50 mg NG, ICU (`NCT01934192`)|D2/D4 (`n=5`)|`952.6`/`1,723`|`2,244`/`4,058`|**`381.4`/`689.8`**|—|`30.3×`/`54.8×`|`41.6×`/**`23.0×`**|`68.2×`/`37.7×`|

*CT.gov note:* `NCT01262898` mislabels `Ctrough` unit as `"Liters"` (corroborated `ng/mL`: D28 `62.6` [10 mg], `205.0` [50 mg], `597.4` [125 mg] vs `NCT02210000` 25 mg `171.8 ng/mL`).
**Dose Realism:** `50–125 mg QD` delivers `Cmax,u=213–682 nM` and `Ctrough,u=82–239 nM`, engaging 15-PGDH **only if experimental `IC50 ≤ 100–200 nM`**. Potencies `≥1 µM` cannot be safely covered by dose escalation.

## 4. Clinical Safety, Toxicology & Regimen Fit

|Domain|Verified Evidence|Assessment|
|---|---|---|
|**Ph2 12-wk Outpatient**|`NCT02210000` (25 mg QD, `n=58` vs `56` PBO): 0 deaths; SAEs `3/58` (2 non-cardiac chest pain, 1 vertigo) vs `2/56`; AE discont. `2/58` (`3.4%`) vs `5/56` (`8.9%`). Primary endpoint **failed** (`26.3%` vs `42.1%` responders).|Clean 12-wk tolerability; failed DG symptom efficacy|
|**Ph2 4-wk Outpatient**|`NCT01262898` (10/50/125 mg QD, `n=58` vs `21` PBO): 0 deaths; SAEs `1/58` (recurrent breast cancer, 50 mg) vs `1/21` (pneumothorax); mild GI/headache/dizziness.|Well tolerated to 125 mg QD × 28 d|
|**PD / ICU Trials**|`NCT01602549` (`PMID:29278279`, 50 mg QD × 7–9 d): OFF time `-2.31 h`, 2 unrelated SAEs (pruritus, circulatory collapse), 2 dyskinesias (faster L-DOPA `Tmax`). `NCT01934192` (`TERMINATED`, `PMID:29957868`): failed (`P=0.21`), ICU-confounded. `PMID:27476581`: 2 unrelated ICU deaths (sepsis, brain herniation).|PD confirms GI PD; ICU AEs disease-confounded|
|**Cardiac / QTc**|`NCT01262898` D28 `1.5 h` `QTcF` Δ: **`-2.17±12.80 ms`** (125 mg) vs `+2.70±20.47 ms` (PBO). `NCT02210000`: `0` CS ECG abnormalities (D14–D84). Sporadic ICU `QTcF>60 ms` (`1/28` D1–2, `1/17` D5 vs `1/10` PBO FU). No TQT published.|Negative clinical QTc; hERG margin `23.2×` at 125 mg|
|**Hepatic / DILI**|Outpatient LFTs flat (`NCT01262898` 125 mg D28 ALT `-4.0±13.6 U/L` vs `-1.5±5.4` PBO; `NCT01602549` D8 ALT `-0.4±5.5`). ICU `NCT01934192` D7 (`n=12–13`) ALP `+74.6±93.1`/GGT `+156±157` (metoclopramide ALT `+194`/AST `+374`).|No outpatient DILI signal; monitor LFTs|
|**Hazard / Long-Term**|ECHA GHS `H302` (Acute Tox. 4, oral). **Max human exposure: 12 wk.** No public 2-yr carcinogenicity, DART, genotox, or black-box warnings.|Blocks `CHRONIC_DAILY_CANDIDATE`|

**Regimen Fit: `INTERMITTENT_PULSE_ONLY`.** Clean 12-week outpatient safety rules out `REJECTED_CLINICAL_SAFETY`, yet obligate `MLNR` agonism (altering gastric emptying, co-drug `Tmax`, glycemia), unpublished `NCT01267071`/`NCT01039974`/TQT data, and absent chronic/DART/carcinogenicity data restrict translational use to intermittent/pulsed regimens (compatible with 15-PGDH muscle-rejuvenation biology, `PMID:33303683`).

## 5. Translational Caveat & Go/No-Go Gate

1. **Rodent Blind Spot:** Rodents **lack a functional motilin system** (`PMID:21895874`); mouse sarcopenia studies (`PMID:33303683`) will miss human dose-limiting GI pharmacology.
2. **Next Experiments:** Run recombinant human 15-PGDH (`P15428`) `IC50` (with `SW033291` control, `~2.2 nM`), A549 cellular `PGE2` assay, and `100 ns` MD on `2GDZ`/`8CVN`.
3. **Go/No-Go:** **GO** if `IC50 ≤ 100–200 nM` (ideally `<50 nM` to enable analoging away from `GPR38`/`CYP3A4` TDI). **NO-GO** if `IC50 > 1 µM`.