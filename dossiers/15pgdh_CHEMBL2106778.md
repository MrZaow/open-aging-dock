# OpenAgingLab Tier 1 Primary Audit — Flufylline (`CHEMBL2106778`) vs 15-PGDH (`CHEMBL1293255`)

## Executive Decision & Regimen Classification
- **Overall Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` human repurposing)*
- **Key Boundary Statement:** Direct experimental measurements for **flufylline itself** on 15-PGDH (`IC50`/`Ki`), hERG (`IC50`), DILI, and human oral pharmacokinetics (`%F`, `fu`, `Cmax`, `t1/2`, CYP/UGT) are **absent** across ChEMBL, PubChem, FDA/EMA, ClinicalTrials.gov, and PubMed. Rejection rests on **translational clinical disqualifiers**: (1) flufylline carries the exact `1-[2-(4-(4-fluorobenzoyl)piperidin-1-yl)ethyl]` pharmacophore of **ketanserin** (open-channel hERG blocker, `IC50 = 0.11 µM`, clinical QT prolongation / torsades de pointes [TdP]); (2) its intended pharmacology is **long-lasting antihypertensive, 5-HT2, histamine, and α1-adrenoceptor antagonism**; (3) it is an **abandoned 1980s Siegfried AG compound** (`Sgd 195/78`) with zero FDA/EMA approvals, zero registered clinical trials, and research-only access; and (4) chronic systemic 15-PGDH blockade carries on-target genetic/oncologic liabilities.

---

## 1. Compound & Target Identity (Verified)

| Attribute | Value / Identifier | Source |
| :--- | :--- | :--- |
| **INN / Code Names** | Flufylline; `Sgd 195/78` (`Sgd-19578`); Flufilina; Flufyllinum | PubChem `CID 71255`, NCATS, MCE |
| **IUPAC Name** | `7-[2-[4-(4-fluorobenzoyl)piperidin-1-yl]ethyl]-1,3-dimethylpurine-2,6-dione` | PubChem `CID 71255` |
| **SMILES** | `Cn1c(=O)c2c(ncn2CCN2CCC(C(=O)c3ccc(F)cc3)CC2)n(C)c1=O` | Task / PubChem (achiral, 0 stereocenters) |
| **InChIKey** | `PMEYQPKJAPXGPS-UHFFFAOYSA-N` | PubChem `CID 71255` |
| **CAS / UNII / DrugBank** | `82190-91-8` / `O8G173034U` / `DB21020` | PubChem, FDA G-SRS, Wikidata `Q27285478` |
| **Other Registry IDs** | `CHEMBL2106778`; `BDBM81981`; `DTXSID60231611`; `EVMPD SUB07689MIG`; `INN 5282` (WHO Proposed List 48); `MeSH C040398`; `PDSP1_000838` / `PDSP2_000825` | NCATS Inxight Drugs, PubChem |
| **Formula / MW / Physicochem** | `C21H24FN5O3`, `413.45 g/mol` (exact `413.1863 Da`); `XLogP3 = 1.5`; `TPSA = 78.8 Å²`; `HBD = 0`; `HBA = 6`; `RotBonds = 5`; `HeavyAtoms = 30`; formal charge `0` | PubChem `CID 71255`, NCATS |
| **Drug-Likeness & Alerts** | Lipinski/Veber pass; task `QED = 0.5867`. **Structural alerts:** tertiary piperidine amine linked via ethyl spacer to `p-fluorobenzoyl` (classic butyrophenone/ketanserin hERG & aminergic GPCR toxicophore); methylxanthine core (potential PDE / adenosine off-targets). | Structural inspection |
| **Development Status** | Labeled `Phase 2` (ChEMBL/PubChem) / `Clinical` (NCATS), but **`0`** FDA labels, **`0`** Drugs@FDA approvals, **`0`** FAERS reports, **`0`** ClinicalTrials.gov records, **`0`** ChEMBL indications/MoAs/warnings. | ChEMBL, openFDA (404), ClinicalTrials.gov |
| **Target** | Human 15-hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH`, gene `HPGD`, `CHEMBL1293255`, `UniProt:P15428`, `ENSG00000164120`). | ChEMBL, UniProt, OpenTargets |

---

## 2. Literature Novelty, ChEMBL Pharmacology & Structural Audit

### 2.1 Novelty vs 15-PGDH
- **Direct hits (`flufylline` OR `Sgd 195/78` OR `82190-91-8` + `15-PGDH`/`HPGD`):** **`0` PubMed**, **`0` EuropePMC**. The repurposing hypothesis is computationally **novel** (`max_tanimoto = 0.2533` vs known 15-PGDH inhibitors).
- **Total direct flufylline literature:** Only **`2` PubMed articles** (`6` EuropePMC records total, including generative AI / ReFRAME library mentions such as `PMID:37366644` and `PMID:38669269` [`PMC11078545`], plus `PMID:8282781`):
  1. **`PMID:6608355`** (Thiele K, Jahn U, Geissmann F, Zirngibl L; *Arzneimittel-Forschung* 1984;34(1):1–4, German): Original synthesis of `Sgd 19578` (flufylline) and propyl analog `Sgd 14480` (fluprofylline, `CAS 85118-43-0`, `CID 65636`, `CHEMBL2106362`, `DB20160`). Reports long-lasting antihypertensive, serotonin/histamine antagonistic, and broncholytic activity in preclinical screens.
  2. **`PMID:2872314`** (Korstanje C et al.; *J. Pharm. Pharmacol.* 1986;38(5):374–379, `doi:10.1111/j.2042-7158.1986.tb04590.x`): Evaluated pithed-rat postjunctional α1-, α2-, and 5-HT2-receptor antagonism and rat brain `[3H]mianserin`, `[3H]prazosin`, and `[3H]yohimbine` binding versus ketanserin, ritanserin, and butanserin. Fluprofylline was a selective though weak α1 antagonist; **flufylline was less active and less selective** across these aminergic receptors. None of the 19 EuropePMC citing papers report human PK or 15-PGDH activity.
- **Xanthine/Theophylline class precedent against 15-PGDH (negative):**
  - **`PMID:6581288`** (Baer PG et al.; *JPET* 1983, `doi:10.1016/s0022-3565(25)22039-0`): **Neither theophylline nor enprofylline inhibited rat renal 15-PGDH** in high-speed supernatant (elevated urinary `PGE2` reflected synthesis, not impaired catabolism).
  - **`PMID:26207746`** (Yang SM et al.; *J. Med. Chem.* 2015, `doi:10.1021/acs.jmedchem.5b00577`): Theophylline-based ALDH1A1 inhibitor series (`NCT-501`) was explicitly reported as selective *over* `HPGD` (15-PGDH), indicating that the xanthine core alone lacks intrinsic 15-PGDH inhibition.

### 2.2 ChEMBL & PubChem Bioactivity
- **`CHEMBL2106778` total curated bioactivities:** **`2` records only** (both from `CHEMBL4651403` / PubChem `AID 1671498`, document `CHEMBL4651402`, IMI-CARE SARS-CoV-2 VERO-6 cytotoxicity assay at `10 µM` × 48 h, target `CHEMBL4303835`): **`IC50 > 20,000 nM`** and **`IC50 > 19,952.62 nM`** (inactive/unspecified; indicates no overt Vero E6 cytotoxicity up to `20 µM`, **not** 15-PGDH potency or cardiac/hepatic safety).
- **15-PGDH (`CHEMBL1293255`) benchmarks:** `783` curated ChEMBL activities; top-potent ChEMBL IC50 entries are benzylidene thiazolidinediones (`CHEMBL1800139`, `IC50 = 8.0 nM`, `pChEMBL = 8.10`; `CHEMBL1800143`, `10.0 nM`; `CHEMBL1800140`, `19.0 nM`; `CHEMBL2414160`, `20.0 nM`). Benchmark preclinical inhibitor **SW033291** exhibits **`Ki = 0.1 nM`** in vitro (`PMID:28398755`, `doi:10.1021/acs.jmedchem.7b00271`) and drives tissue/muscle/cartilage/hematopoietic/BBB regeneration in mice (`PMID:26068857`, `PMID:33303683`, `PMID:40608981`, `PMID:40397680`, `PMID:41308124`, `PMID:42228536`, `PMID:40643509`, `PMID:42398271`; review `PMID:43176735`).

### 2.3 Structural Docking Critique (`PDB:2GDZ` / `P15428`)
- Docking consensus: **`-10.018 kcal/mol`** (`conf1 = -10.874`, `conf2 = -9.162`, `ΔΔG = 1.712 kcal/mol`, `15` contacts, `3` polar, MD **not run**).
- Verified RCSB PDB entries for human `P15428` (`7` total): `2GDZ` (1.65 Å, `NAD+`), `8CVN` (2.4 Å, `SW209415`), `8CWL` (2.9 Å, `SW222746`), `8FD8` (3.3 Å, `NADH`), `9PFL` (1.65 Å, ligand `A1CH2`), `9PFM` (1.88 Å), `12YV` (1.9 Å).
- All 9 reported protein residues (`ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `PHE185_A`) exist in `2GDZ` chain A. However: (a) cofactor `NAD` is indexed **`NAD300_A`** in `2GDZ` vs **`NAD302_A`** in the docking pose (receptor numbering mismatch); (b) contacts omit the canonical catalytic **proton acceptor `TYR151`** and **`SER138` / `LYS155`** hydrogen-bond anchor seen with `PGE2` and `SW033291` (`PMID:34641449`, UniProt `P15428`), engaging mainly hydrophobic lid residues + `GLN148` + `NAD`; and (c) empirical docking scores frequently overestimate affinity in 15-PGDH (`PMID:42894262`, `PMID:43097690`, ordered-water effects).

---

## 3. Quantitative Human PK, Delivery & Free-Concentration Math

Because **no human PK parameters exist** for flufylline, the table compares flufylline against its closest **clinically characterized matched molecular pair, ketanserin** (`CID 3822`, `MW 395.4`, `XLogP 2.6`, `TPSA 69.7 Å²`), which shares the **exact** `2-[4-(4-fluorobenzoyl)piperidin-1-yl]ethyl` moiety (`CN1C...` quinazolinedione core vs 1,3-dimethylxanthine core).

### 3.1 PK & Safety Comparison Table

| Parameter | Flufylline (`CHEMBL2106778`) | Ketanserin (`CID 3822`, analog ref.) | Evidence / Status |
| :--- | :--- | :--- | :--- |
| **Molecular Weight** | `413.45 g/mol` (`1 ng/mL = 2.42 nM`) | `395.4 g/mol` | PubChem verified |
| **Clinical Regimen / Phase** | `Phase 2` label; **0** trials / **no** dose established | `40 mg PO BID` (hypertension) | ClinicalTrials.gov, `PMID:2079001` |
| **Oral Bioavailability (`%F`)** | **Not reported** (no human data) | **`52.7%`** (tablet vs IV; `85.5%` vs soln) | `PMID:3161741` (elderly, n=21) |
| **First-Pass / Metabolism** | **Not reported** (likely CYP/carbonyl reduction) | Hepatic; active metabolite **ketanserin-ol** | `PMID:3161741`, `PMID:3792431` |
| **Human `Cmax` (total)** | **Not reported** | `103.8 ng/mL` (single); `155.1 ng/mL` (SS) | `PMID:3161741` |
| **Plasma Protein Binding (`fu`)** | **Not reported** | High binding *(exact % not verified here)* | Gap flagged; parametric sweep below |
| **Terminal `t1/2`** | **Not reported** | `17.7 ± 7.3 h` (single); `19.1 ± 5.1 h` (SS); ketanserin-ol `21.4–31.0 h` | `PMID:3161741` |
| **CNS / BBB Penetration** | **Moderate–high predicted** (`TPSA 78.8 Å²`, `HBD 0`, `XLogP 1.5`, basic piperidine) | CNS-active (sedation, fatigue; `TPSA 69.7 Å²`) | `PMID:2079001` (descriptor-based) |
| **hERG / QT Liability** | **Unmeasured; SEVERE structural alert** | **`IC50 = 0.11 µM`** (HEK293); **`0.38 ± 0.04 µM`** (*Xenopus*); clinical **QTc / TdP** | `PMID:18574455`, `PMID:18690396`, `PMID:2079190` |
| **Off-Target Pharmacology** | Antihypertensive; 5-HT2, H1, α1 antagonism; broncholytic | 5-HT2A/2C, α1, H1 antagonist (hypotension, dizziness, edema, weight gain) | `PMID:6608355`, `PMID:2872314`, `PMID:2079001` |
| **Cytotoxicity / DILI / BBW** | Vero-6 `IC50 > 20 µM`; DILI/carcinogenicity/reprotox **unknown**; `0` BBW (unapproved) | `PMID:3376840` APD prolongation; QT warning | `CHEMBL4651403`, ChEMBL warnings |

### 3.2 Thermodynamic `Kd` & Unbound Concentration (`Cmax,u`) vs Target and hERG

Idealized docking conversions ($R = 1.9872 \times 10^{-3}$ kcal/(mol·K), `T = 310.15 K`):
- Consensus `-10.018 kcal/mol` → **`Kd,pred ≈ 87.3 nM`** (`pKd ≈ 7.06`; `45.4 nM` at `298.15 K`; docking `LE = 0.334 kcal/mol/HA`). Still **`873×` weaker** than experimental `SW033291` (`Ki = 0.1 nM`, `PMID:28398755`).
- Conformer range: `conf1 (-10.874)` → `21.8 nM`; `conf2 (-9.162)` → **`350.0 nM`** (**`16.1×` spread**).

Parametric `Cmax,u` matrix (using `MW = 413.45` ⇒ `1 ng/mL = 2.4187 nM`; assuming ketanserin-like oral exposure `50–100 ng/mL` up to `500 ng/mL` total, and `fu = 0.05` or `0.15`):

| Hypothetical Total `Cmax` | Total `Cmax` (nM) | Assumed `fu` | `Cmax,u` (nM) | `Cmax,u / Kd,pred` (`87.3 nM`) | Predicted Occupancy | hERG Margin vs Ketanserin (`110 nM`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `50 ng/mL` | `120.9 nM` | `0.05` | **`6.05 nM`** | `0.069` | `6.5%` | `18.2×` *(FAILS 30× Redfern)* |
| `100 ng/mL` (≈40 mg PO 1×) | `241.9 nM` | `0.05` | **`12.1 nM`** | `0.139` | `12.2%` | `9.1×` *(FAILS 30× Redfern)* |
| `100 ng/mL` | `241.9 nM` | `0.15` | **`36.3 nM`** | `0.416` | `29.4%` | `3.0×` *(FAILS 30× Redfern)* |
| `500 ng/mL` | `1,209 nM` | `0.15` | **`181.4 nM`** | `2.08` | `67.5%` | **`0.61×`** *(TdP territory)* |

**Critical quantitative takeaway:** Maintaining a standard **30× Redfern hERG safety margin** against a ketanserin-like `hERG IC50 = 110 nM` caps safe free plasma exposure at **`Cmax,u ≤ 3.67 nM`**—**`23.8×` below** even the optimistic docking `Kd,pred = 87.3 nM`. Moreover, delivery technologies (phytosome/liposomal/sublingual) would **not** fix poor potency, high hERG affinity, or systemic α1/5-HT2/H1 blockade.

---

## 4. Safety Synthesis & On-Target 15-PGDH Caveats

1. **Cardiovascular / Electrophysiology (Primary Disqualifier):** Exact `4-(4-fluorobenzoyl)piperidin-1-yl-ethyl` hERG pharmacophore shared with ketanserin (`IC50 = 0.11 µM`, `PMID:18574455`; clinical TdP with positive rechallenge at `40 mg/day`, `PMID:2079190`). Unacceptable risk in older adults with comorbidities or polypharmacy.
2. **Hemodynamic / CNS Off-Targets:** Preclinically proven antihypertensive, 5-HT2, histamine, and α1-adrenoceptor antagonist (`PMID:6608355`, `PMID:2872314`) → orthostatic hypotension, syncope, falls, sedation, and potential methylxanthine PDE/adenosine interactions.
3. **Chronic Daily On-Target 15-PGDH Liabilities:** Biallelic human *HPGD* loss-of-function causes **primary hypertrophic osteoarthropathy / pachydermoperiostosis** (digital clubbing, pachydermia, periostosis, arthralgia, occasional enteropathy/myelofibrosis phenocopies; `PMID:42332506`, `PMID:42453880`, `PMID:39878145`). In addition, 15-PGDH acts as a **tumor suppressor** in colorectal and other cancers (`PMID:39971253`, `PMID:27522468`), arguing against unmonitored chronic daily systemic blockade even with clean scaffolds.
4. **Missing Safety Packages:** DILI, CYP2D6/3A4 inhibition/DDI, genotoxicity, carcinogenicity, and reproductive toxicology are completely uncharacterized in public databases. Note that direct `US4668786` / `EP0071738A1` / `WO8700841A1` patent full texts could not be retrieved (Google Patents HTTP 503); `99` PatentID xrefs are indexed in PubChem.

---

## 5. Commercial, Generic & Lab Access

- **Not approved, not OTC, and not available as a cheap generic** in any major market (zero Drugs@FDA / openFDA records).
- **Research-chemical availability only:** Confirmed across `61` PubChem SID sources including **MedChemExpress `HY-136880`** (`1 mg`, `5 mg`, `10 mg`, `100 mg` pack labels; *"For research use only. We do not sell to patients."*), **ChemScene `CS-0134225`**, LGC Standards, Enamine, Biosynth, Adooq BioScience, CymitQuimica, Molport, and BOC Sciences (`CAS 82190-91-8`).

## 6. Conclusion & Recommended Disposition
Do **not** advance flufylline for human repurposing or chronic/intermittent aging dosing (`REJECTED_CLINICAL_SAFETY`). Prioritize validated, hERG-clean 15-PGDH chemotypes (e.g., `SW033291` series, `Ki = 0.1 nM`, `PMID:28398755`, or non-basic scaffolds in `PDB:8CVN`/`9PFL`/`12YV`). Only if OpenAgingLab explicitly seeks **in vitro scaffold-discovery benchmarking**, a low-cost biochemical 15-PGDH `IC50` test of `HY-136880` alongside immediate hERG patch-clamp profiling would be mandatory before any medicinal-chemistry redesign removes the `4-fluorobenzoylpiperidine` toxicophore.