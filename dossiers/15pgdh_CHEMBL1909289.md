# Tier 1 Primary Audit — Xenazoic Acid (`CHEMBL1909289`) vs. 15-PGDH (`CHEMBL1293255`)

**Candidate:** `15pgdh_CHEMBL1909289` | **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, UniProt `P15428`, `CHEMBL1293255`)
**Verdict:** **`REJECTED_CLINICAL_SAFETY`** | **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** *(disqualified from `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`)*

## 1. Executive Summary

Xenazoic acid (`CHEMBL1909289`; INN *xenazoic acid*, syn. *xenalamine*, *Xenovis*, `CV-58903`, `SKF-8318`; CAS `1174-11-4`; PubChem CID `239062`) is a legacy 1960s synthetic antiviral **withdrawn in 1965 in France and Belgium due to hepatotoxicity / drug-induced liver injury (DILI)** (ChEMBL `withdrawn_flag: true`, `warning_id: 4105` & `4379`; Fung et al., 2001, `DOI:10.1177/009286150103500134`; WHO `CL12.pdf`). In FDA **DILIrank** it carries the **maximum severity score (`Class 8`)** and **`Most-DILI-Concern`** status (`PMID:26948801`, `CHEMBL4029349`/`CHEMBL4029350`), backed by clinical reports of **cholestatic hepatitis** (`PMID:4953066`, `PMID:5942143`).

Chemically, xenazoic acid is an **acyclic *N,O*-acetal (hemiaminal ether)** derived from *p*-aminobenzoic acid (PABA), ethanol, and **4-biphenylylglyoxal** (`xenyglyoxal`, CAS `4974-58-7`; `PMID:13808568`). This labile motif can collapse in aqueous acid or metabolically to liberate a **reactive electrophilic α-ketoaldehyde**, creating severe DILI and assay-artifact liabilities. Coupled with **zero `15-PGDH` bioactivity records**, **zero analog hits** (≥40% Tanimoto), **zero clinical trials**, and **no modern human PK**, it is unambiguously **rejected**.

## 2. Chemical Identity, Structural Alerts & Physicochemical Profile

| Property | Value | Source / Audit Note |
| :--- | :--- | :--- |
| Name / Synonyms | Xenazoic acid / Xenalamine, Xenovis, `CV-58903`, `SKF-8318`, `NSC-43842`, `NSC-58991`, `NSC-59182` | ChEMBL `CHEMBL1909289` |
| CAS / PubChem CID / InChIKey | `1174-11-4` / `239062` / `BPOMPTVRBWXZBY-UHFFFAOYSA-N` | Registry cross-check |
| SMILES | `CCOC(Nc1ccc(C(=O)O)cc1)C(=O)c1ccc(-c2ccccc2)cc1` | Racemic (1 undefined stereocenter) |
| Formula / MW | `C23H21NO4` / `375.42 g/mol` | ChEMBL (`3` aromatic rings) |
| ALogP / TPSA / RTB | `4.71` / `75.63 Å²` / `8` | Lipophilic benzoic acid |
| HBD / HBA / Ro5 / QED | `2` / `4` / `0` violations / `0.4405` (ChEMBL `0.44`) | `NP-likeness: -0.34` |
| Structural Alert | **Hemiaminal ether (*N,O*-acetal)** masking α-ketoaldehyde + aniline-type PABA + biphenyl | Severe instability / reactive metabolite |

**Reactive-Metabolite Liability:** Cavallini et al. synthesized xenazoic acid from **4-biphenylylglyoxal** (CAS `4974-58-7`) + PABA + ethanol (`PMID:13808568`, `DOI:10.1021/jm50008a008`; `PMID:14180595`). The central `-CH(OEt)-NHAr-` carbon next to the aryl ketone is an **acid-labile *N,O*-acetal**. In gastric fluid, aqueous assay buffer, or hepatic microsomes, elimination yields iminium/oxocarbenium intermediates and releases **4-biphenylylglyoxal** (`-CO-CHO`), a lipophilic α-ketoaldehyde electrophile known to covalently modify arginine/lysine residues, deplete glutathione, induce dicarbonyl/oxidative stress, and trigger idiosyncratic toxicity. Cavallini's group explicitly termed these *"ketoaldehyde derivatives of biphenyl"* (`PMID:13682765`, `PMID:14204956`), implying legacy antiviral effects likely reflected non-specific electrophilic reactivity rather than reversible target binding. Docking also evaluates one arbitrary enantiomer of a configurationally labile racemate.

## 3. Target Novelty, ChEMBL Pharmacology & Structural Assessment

**Target Biology:** `15-PGDH` (`HPGD`, UniProt `P15428`, 266 aa) degrades `PGE2`; inhibiting it potentiates tissue regeneration (`Zhang et al., 2015`, `PMID:26068857`, `DOI:10.1126/science.aaa2340`) and rejuvenates aged muscle mass and strength in mice (`Palla et al., 2021`, `PMID:33303683`, `DOI:10.1126/science.abc8059`). Key structures include **`2GDZ`** (1.65 Å, NAD+), **`8CVN`** (2.4 Å, `SW209415`; `PMID:36774348`, `DOI:10.1038/s41467-023-36463-7`), `8CWL`, `8FD8`, `9PFL`, and `9PFM`. Canonical active-site/substrate residues (`P15428`) are **`Tyr151`** (proton acceptor), **`Ser138`**, and **`Gln148`**, within a hydrophobic induced-fit lid pocket (`Phe185`, `Leu139`, `Ala140`, `Ile190`, `Leu191`, `Met213`).

- **PubMed / EuropePMC Novelty:** **`0`** papers link xenazoic acid to `15-PGDH`/`HPGD`/prostaglandin degradation. Of `42` EuropePMC hits (`26` PubMed records), the only hit matching the prostaglandin query is a **drug-induced cholestasis review** (`PMID:21480339`, `DOI:10.1002/hep.24229`, Padda et al., 2011).
- **ChEMBL Pharmacology:** **`0`** records on `CHEMBL1293255`; **`0`** `15-PGDH` hits among `20` nearest analogs (≥40% Tanimoto). **All `23` ChEMBL activity records** for `CHEMBL1909289` are **hepatotoxicity/DILI annotations**—zero enzymatic `IC50`/`Ki`/`Kd`/`EC50` values exist on any target, and mechanism (`mec_id: 6322`) is `"Unknown"` (`target_chembl_id: null`).

| Metric | Xenazoic Acid (`CHEMBL1909289`) | `SW033291` (`CHEMBL4061483`) | Top Bicyclic Leads (`CHEMBL6115043`) |
| :--- | :--- | :--- | :--- |
| Experimental `15-PGDH` Potency | **None** (`0` records) | `IC50 = 1.23–2.53 nM`; `Ki = 0.1 nM` | `IC50 = 0.05–0.06 nM` (A549); `0.22–0.30 nM` (rec.) |
| Docking / Contacts | `-9.957 kcal/mol` (`-10.116`/`-9.797`); `16` contacts, `2` polar | Validated reversible tight binder | Validated nM SAR (`PMID:40104792`) |
| Key Catalytic Contacts | `GLN148_A`, `PHE185_A`, `NAD302_A`; **misses `Tyr151` & `Ser138`** | Engages catalytic pocket / induced-fit lid | Optimized 5,6-/6,6-fused scaffolds |
| Max Tanimoto / MD | `0.2059` / `md_verdict: null` | Benchmark tool (`PMID:26068857`) | `DOI:10.1021/acsmedchemlett.5c00010` |

*Structural caveat:* The `-9.957 kcal/mol` score reflects lipophilic biphenyl packing (`LEU139_A`, `ALA140_A`, `PHE185_A`, `ILE190_A`, `LEU191_A`, `MET213_A`) rather than catalytic dyad (`Tyr151`/`Ser138`) engagement, on an unstable racemic acetal.

## 4. Human Oral PK, Free-Concentration Math & Clinical Safety

### 4.1 Oral PK & Free-Concentration Comparison

Historical early-1960s trials dosed xenalamine orally as **`250 mg` capsules** (typically `250 mg` QID = **`1,000 mg/day` / `2.66 mmol/day`** in adults; `~50 mg/kg/day` in pediatrics; `PMID:14021836`, `DOI:10.1136/bmj.1.5333.794`). ChEMBL lists `oral: false` due to missing modern approval metadata despite oral trial use. **Zero ClinicalTrials.gov studies** exist, and **no quantitative human PK** (`%F`, `Cmax`, `AUC`, `Tmax`, `Vss`, `t1/2`, `fu`, CYP/UGT/SULT metabolism, BBB) was ever reported.

**Nominal Affinity vs. Illustrative Unbound Exposure (`ΔG = RT ln Kd`, `R = 1.9872e-3 kcal/(mol·K)`):**
- **25 °C (298.15 K):** `-9.957 kcal/mol` → nominal `Kd = 50.3 nM` (`conf1`: `38.5 nM`; `conf2`: `65.9 nM`).
- **37 °C (310.15 K):** `-9.957 kcal/mol` → nominal `Kd = 96.4 nM` (`conf1`: `74.4 nM`; `conf2`: `124.9 nM`).
- **Illustrative exposure (unmeasured):** At MW `375.42`, **`1 μg/mL` total = `2.66 μM`**. For a lipophilic carboxylic acid (`ALogP 4.71`), typical protein binding implies `fu = 0.01–0.05` (assumed, not measured), yielding **`Cmax,u ≈ 26.6–133 nM`** (`0.28–1.38×` nominal 37 °C `Kd`). Actual **intact parent** `Cmax,u` is likely far lower owing to gastric *N,O*-acetal hydrolysis, first-pass acyl glucuronidation/oxidation, and poor solubility. Delivery formulations (liposomal/phytosome/sublingual) **cannot mitigate** systemic DILI or electrophile release.

### 4.2 PK & Safety Matrix

| Parameter | Verified Status / Estimate | Source / Citation |
| :--- | :--- | :--- |
| Market / Regulatory | **Withdrawn 1965 (France, Belgium)** — hepatotoxicity; `max_phase: 4`, `withdrawn_flag: true`, `black_box_warning: 0` (legacy) | ChEMBL `warning_id: 4105`/`4379`; Fung 2001 `DOI:10.1177/009286150103500134`; WHO `CL12.pdf`; `PMID:26843061` |
| DILI / Liver Safety | **FDA DILIrank: `Most-DILI-Concern`, Severity Class `8` (max)**; LTKB-BD; DILIps `= 1.0`; Hepatox `AIGUE = 2/2` refs *(sub-flags `CHOLE`/`CYTOL` encoded `0` in ChEMBL, though case titles specify cholestatic hepatitis)* | `PMID:26948801` (`CHEMBL4029349`/`50`), `PMID:21624500`, `PMID:22194678`, `PMID:15646539`, `PMID:4953066`, `PMID:5942143` |
| Human Dose (Legacy) | `250 mg` oral capsules (`~1 g/day` adults; `~50 mg/kg/day` children) in acute viral infections | `PMID:14021836` (Cobban et al., 1963) |
| `%F` / `Cmax,u` / `t1/2` | **ND** (no modern human PK); hypothetical `1 μg/mL` @ `fu 0.01–0.05` → `27–133 nM` | 0 ClinicalTrials.gov records |
| First-Pass / Reactivity | Acid/metabolic *N,O*-acetal cleavage → **4-biphenylylglyoxal** + PABA + EtOH; likely acyl glucuronidation | `PMID:13808568`, `PMID:14180595` |
| CNS / BBB | **ND**; ionized acid (`TPSA 75.63 Å²`) disfavors passive BBB permeation | Physicochemical inference |
| hERG/QT, CYP/DDI, Repro | **ND** (pre-ICH era); only legacy rat hemopoiesis paper (`PMID:13757930`) | Literature audit |
| Regimen Classification | **`REJECTED_CLINICAL_SAFETY`** (unfit for chronic daily or pulsed dosing) | Withdrawn hepatotoxin |

## 5. Commercial Access & Final Verdict

- **CAS & Access:** CAS **`1174-11-4`**; PubChem CID **`239062`**. **Not OTC**, **not a generic**, and **not stocked by Sigma-Aldrich**. Available only as a Research-Use-Only reagent (e.g., MedChemExpress **`HY-100268`**, quote-based).
- **Verdict — `REJECTED_CLINICAL_SAFETY`:** Disqualified from `15-PGDH` repurposing (which requires safe repeat/chronic dosing) by (1) **market withdrawal for DILI** (1965, France/Belgium) and maximum FDA DILIrank severity (`Class 8`, `Most-DILI-Concern`), (2) **cholestatic hepatitis case reports**, (3) **labile *N,O*-acetal structure** releasing electrophilic **4-biphenylylglyoxal**, and (4) **zero experimental target activity or modern PK**. Do not advance to MD or wet-lab testing; focus instead on stable, non-hepatotoxic scaffolds benchmarked to `SW033291` (`CHEMBL4061483`) and recent bicyclic leads (`PMID:40104792`).