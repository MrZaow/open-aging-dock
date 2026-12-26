<!-- task_key=deep_red_team:15pgdh_AI_DES_da3af841:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 6 Deep Red-Team Dossier: `15pgdh_AI_DES_da3af841` (`DESNAPHTYL-AMIDE-ACID`)

- **Verdict:** **`DOWNGRADE_RISK`** *(downgraded from r1 `PROMISING_NOVEL`; NOT `PATENT_BLOCK`)*
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD+] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, UniProt `P15428`, 266 aa)
- **Candidate SMILES:** `O=C(NC1CCN(c2cccc(C(F)(F)F)c2)C1)c1ccc(C(=O)O)cc1`
- **Systematic Name:** 4-({1-[3-(trifluoromethyl)phenyl]pyrrolidin-3-yl}carbamoyl)benzoic acid *(racemic; unassigned C3 stereocenter)*
- **Physicochemical Profile (exact stoichiometry from SMILES; PubChem returned HTTP 429):** `C19H17F3N2O3` | MW **378.35 Da** (exact mass **378.1191 Da**) | Heavy atoms **27** | HBD **2** | Lipinski `N+O` **5** | Ertl TPSA **69.64 Å²** | Fsp3 **0.263** (5/19; 0.211 ex-CF3) | Rings **3** (2 aromatic, 1 saturated pyrrolidine) | Chiral centers **1** (unassigned) | Docking score **-9.756 kcal/mol** (`LE = 0.361 kcal/mol/HA`) | Prior `QED`: **0.8556** | Prior `max_tanimoto`: **0.3623** (vs. known 15-PGDH ligands) | **MD:** `null`

---

## 1. Executive Red-Team Critique & Prior-Round Corrections

1. **Structural misidentification in r1:** `prior_reason` called `AI_DES_da3af841` a *"piperidine-terephthalamide acid."* Parsing the SMILES (`NC1CCN(c2cccc(C(F)(F)F)c2)C1`) confirms a **5-membered `1,3-disubstituted pyrrolidine`**, not a 6-membered piperidine. It also harbors an **unassigned stereocenter at pyrrolidine C3** (racemate). Because tight-binding 15-PGDH inhibitors are strongly stereospecific—activity resides almost exclusively in single enantiomers such as `(+)-SW033291` and `(+)-SW209415` (`PMID:29472361`)—docking an unspecified stereoisomer leaves potency, clearance, and off-target risk split across two uncharacterized enantiomers.
2. **Missing SDR catalytic triad & induced-fit lid hinge contacts (no MD):** Verified on UniProt `P15428`, the canonical SDR catalytic triad is `SER138 / TYR151 / LYS155`, and cryo-EM complexes (`PDB:8CVN` [2.4 Å, SW209415], `PDB:8CWL` [2.9 Å, SW222746]; `PMID:36774348`) show that **`PHE185` and `TYR217`** act as dual hinges stabilizing a dynamic induced-fit lid closure responsible for sub-nanomolar affinity. The candidate's reported contact list (`ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`) touches `PHE185_A` and `NAD302_A` (likely modeled from rigid open-state `PDB:2GDZ`, 1.65 Å X-ray + NAD+) **but lacks `SER138`, `TYR151`, `LYS155`, and `TYR217`**. With `md_verdict: null`, pose stability, carboxylate desolvation penalty, and lid-closure free energy remain unverified.
3. **Docking potency gap & `CHEMBL1293255` SAR context:** Out of **534 unique `CHEMBL1293255` compounds** with `IC50`/`Ki`/`Kd`, `16` contain `-COOH`, `10` contain `-CF3`, `8` are pyrrolidine-like, and `1` is naphthyl. Crucially, the two peripheral fragments *do* appear in potent 15-PGDH inhibitors: a *para*-benzoic acid on the SW033291 thienopyridine core (`CHEMBL4070888`, `IC50 = 3.4 nM`, `PMID:28398755`) and a `meta-CF3-phenyl` group on benzimidazole/pyrrole cores (`CHEMBL3103035`, `CHEMBL3102998`, both `IC50 = 48.0 nM`, `PMID:24360556`; naphthyl analog `CHEMBL3103010`, `IC50 = 108.0 nM`). However, direct core carboxylic acids lose potency (`CHEMBL4079951`, `IC50 > 7,500 nM`). All structurally validated potent ligands—including **SW033291** (`Ki = 0.1 nM`, ΔG = -13.64 kcal/mol at 298 K), **MF-300 / MF-DH-300** (`CAS 2673403-86-4`, pyrrolopyridine-5-carboxamide, `C20H18N4O`, MW 330.38), and Nimbus co-crystal leads **`PDB:9PFL`** (1.65 Å, ligand `A1CH2`, dihydro-1,4-benzoxazine triazolopyridinone; `PMID:40864846`) and **`PDB:9PFM`** (1.88 Å, `SWL`)—are **neutral/weakly basic, planar bicyclic cores**. Replacing that bicyclic core with a flexible monoanionic aminopyrrolidine-benzamide gives a docking score (`-9.756 kcal/mol`) ~**3.9 kcal/mol weaker** than SW033291, corresponding to implied `Kd ≈ 70.6 nM` at 298.15 K (`35.3 nM` eutomer if 100% eudysmic).

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

Exact IUPAC/formula web searches and ChEMBL similarity queries (`0` hits at `≥ 0.70` Tanimoto) identified **no exact published composition-of-matter match** for `4-({1-[3-(trifluoromethyl)phenyl]pyrrolidin-3-yl}carbamoyl)benzoic acid`. Thus, this is **not** a confirmed `PATENT_BLOCK`. However, **full-text patent-counsel FTO clearance is mandatory** due to crowded surrounding Markush and method-of-use (MoU) estates:

| Patent / Pub ID | Assignee / Applicant | Title / Scope | Overlap & FTO Risk for `AI_DES_da3af841` |
| :--- | :--- | :--- | :--- |
| `WO2020160151A1` / `US12304897B2` | Kyorin Pharmaceutical Co., Ltd. | *15-PGDH inhibitors* (aryl/heterocyclic cores, benzoic acids, pyrrolidines, fluorinated motifs) | **Medium–High:** Adjacent Markush coverage of benzoic-acid / pyrrolidine / CF3 motifs; full claim chart required. |
| `WO2021151014A1` | Myoforte Therapeutics | *PGDH inhibitors and methods of making and using* (pyrrolopyridine MF-300 series) | **Medium:** Distinct bicyclic core, but broad therapeutic claims in muscle/tissue repair. |
| `WO2024254599A1` | Nimbus Discovery, Inc. | *Hpgd inhibitors and uses thereof* (SBDD/FEP+ series; cf. `PMID:40864846`, `PDB:9PFL`) | **Medium:** Recent PCT; confirm whether acyclic/monocyclic diamide-acids fall inside Markush genus. |
| `WO2024254601A1` | PCT/US2024/033275 | *HPGD inhibitors and uses thereof* | **Medium:** Recent PCT filing; verify assignee & Markush scope before synthesis scale-up. |
| `WO2015065716A1` | Case Western Reserve / UT Southwestern | Thienopyridines & bicyclic 15-PGDH modulators (SW033291 lineage; Rodeo/Amgen) | **Low (CoM) / Medium (MoU):** Distinct scaffold, but foundational regeneration claims. |
| `WO2025006810` | 15-PGDH intermittent dosing | *Intermittent dosing methods for treating a condition associated with increased 15-PGDH* | **High (MoU):** Direct threat to pulse/intermittent aging regimens. |
| `WO2025042785` | 15-PGDH therapeutic methods | *Methods and compositions for treating a subject with 15-PGDH inhibitors* | **High (MoU):** Potential dosing/indication overlay with sarcopenia/aging use. |
| `US9556139B2` (2017) | Array BioPharma Inc. | *6-substituted phenoxychroman carboxylic acid derivatives* (DP2/CRTH2) | **Low (CoM):** Exemplifies exact `N-(1-(3-CF3-Ph)pyrrolidin-3-yl)benzamide` tail (`CHEMBL5839099`); core phenoxychroman absent. |

---

## 3. ChEMBL Close-Analog Selectivity & Structural-Alert Audit

ChEMBL similarity search vs. `AI_DES_da3af841` returned **`0` compounds at `≥ 0.70` Tanimoto** and **`29` compounds at `≥ 0.50` Tanimoto** (max `59.6%`). Because exact substructure `N-(1-(3-(trifluoromethyl)phenyl)pyrrolidin-3-yl)benzamide` retrieves **only 1 compound in all of ChEMBL (`CHEMBL5839099`)**—and it hits a **prostanoid receptor in the same eicosanoid axis**—target selectivity is a critical red flag:

| ChEMBL ID | Tanimoto / Match | Target (UniProt / ChEMBL) | Activity (`nM` / `%`) | Source / Translational Significance |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL5839099` | **58.9%** *(exact warhead)* | **DP2 / CRTH2 (`PTGDR2`, `Q9Y5Y4`, `CHEMBL5071`)** | **`EC50 = 242.0 nM`** *(binding inhib., 4% HSA)* | `US9556139B2`; **pathway-adjacent eicosanoid liability**; retains potency despite 4% albumin! |
| `CHEMBL5748429` | **52.0%** | **DP2 / CRTH2 (`CHEMBL5071`)** | **`EC50 = 259.0 nM`** *(4% HSA)* | `US9556139B2`; piperidine homolog preserves sub-µM DP2 binding. |
| `CHEMBL5868946` | **52.0%** | **DP2 / CRTH2 (`CHEMBL5071`)** | `EC50 = 4,315.0 nM` *(4% HSA)* | `US9556139B2`; azetidine homolog 18-fold weaker—ring size modulates DP2 affinity. |
| `CHEMBL4633654` | **59.6%** *(nearest overall)* | **NOTUM (`CHEMBL3714531`)** | `IC50 = 11,000 nM` | `PMID:32787107`; 1-phenylpyrrolidine acid fragment inhibits WNT-deacylase NOTUM. |
| `CHEMBL6168500` | **56.7%** | **LAG-3 (`CHEMBL4630881`)** | `Kd = 1,230 / 8,570 nM` | `PMID:39563794`; positional isomer (`meta`-COOH, `CF3`-pyridyl-piperidine). |
| `CHEMBL2177730` / `3903578` / `4104392` | Substructure `4-(pyrr-3-yl-CONH)BzOH` | **SYK kinase (`CHEMBL2599`)** | `IC50 = 42.15–47.0 nM` | Driven by bicyclic hinge binder, yet warrants kinase panel spot-check. |
| `CHEMBL187804` / `372770` | **50.8% / 50.0%** | **D4 (`CHEMBL219`)** / `5-HT2A` | `Ki = 17.0 / 22.0 nM`; `5-HT2A` 76% | `PMID:15341937`; D2 `Ki = 8,000 nM` (note: basic benzyl-pyrr absent in our acid). |
| `CHEMBL4125688` / `4127153` | **50.8%** | **CaSR (`CHEMBL2516`)** & **CYP2D6 (`CHEMBL289`)** | CaSR `IC50 = 9.7–13.1 nM`; **CYP2D6 `60–87.5%`** | `PMID:29724589` (evocalcet series); high metabolic CL (`171–421 mL/min/g`). |
| `CHEMBL5401631` / `5406868` | **54.8% / 54.0%** | **Exportin-1 / CRM1 (`CHEMBL5661`)** | Ratio `0.28–0.29` | `PMID:38105606`; diaryl-piperazine CF3-acid scaffold. |

**Structural alerts, reactive metabolites & assay-interference risks:**
- **Acyl glucuronide / DILI:** The *para*-benzoic acid (pKa ~4.0–4.3; monoanion at pH 7.4 since the *meta*-CF3 tertiary aniline is nearly neutral, pKa ~1–2) undergoes Phase II 1-O-β-acyl glucuronidation. Spontaneous acyl migration and protein haptenation predict **idiosyncratic DILI risk**, inversely scaled with acyl-glucuronide half-life (`PMID:20606003`, `PMID:32525307`), amplified if daily oral doses exceed ~100 mg.
- **`N`-arylpyrrolidine CYP bioactivation & masked aniline:** Oxidative α-C hydroxylation of cyclic tertiary amines yields electrophilic **iminium ions** (cf. pemigatinib CYP3A MBI, `PMID:35153194`) and ring-opened 4-(arylamino)butanals. Cleavage or *N*-hydroxylation exposes **`3-(trifluoromethyl)aniline` (CAS `98-16-8`)**, a blood toxin causing **methemoglobinemia**; although `3-(trifluoromethyl)aniline` can test Ames-negative individually, CYP1A2 *N*-hydroxylation and open *para*-position hydroxylation → **quinoneimine** (cf. `PMID:20382753`) remain class alerts requiring KCN/GSH trapping + Ames ± S9.
- **Assay interference (`PAINS 0` is insufficient):** Substituted `N`-arylpyrrolidine-benzamide push-pull chromophores can absorb/fluoresce near **NADH (`Ex 340 / Em 460 nm`)**, risking **inner-filter / fluorescence-quenching artifacts** in standard 15-PGDH biochemical screens. Orthogonal **LC-MS/MS `15-keto-PGE2`** quantitation (or SPR/ITC and A549/LNCaP HTRF `PGE2` readouts, cf. `CHEMBL3102731` / `PMID:24360556`) is mandatory, alongside detergent-shift aggregation checks (monoanionic lipophilic acids can form micelles at high µM).

---

## 4. Clinical PK Precedent, Free-Concentration (`Cmax,u`) Math & Chronic-Use Safety

### Clinical Benchmark (`MF-300`, Epirium Bio)
- **Phase 1 (`NCT07613684`, COMPLETED 2025-10-09, n=100):** SAD 75–800 mg; MAD 75, 125, 200 mg QD × 5 days. Rapid absorption (`Tmax` 1.17–2.58 h), `T1/2` **12.2–15.9 h** (QD-compatible), >dose-proportional `Cmax`/AUC, dose-dependent urinary **`PGE-MUM` reduction** and urinary `PGE2` rise; mild-to-moderate AEs, no DLTs/SAEs (`PMID:43176735`, `PMID:43017731`).
- **Phase 2 (`NCT07921420`, NOT_YET_RECRUITING, start 2027-01-01, n=225):** **75 mg & 200 mg QD × 24 weeks** in age-related sarcopenia (≥65 y). **Zero human efficacy or >5-day chronic safety data exist yet.**

### Quantitative `Cmax,u` & Target-Occupancy Sensitivity Model (MW = 378.35 Da)
Lipophilic CF3-benzoic acids are strongly albumin-bound (typical `f_u,p = 0.005–0.05`). Assuming equilibrium free-drug occupancy (`C_u = Kd · RO / (1 - RO)`), the table below exposes the **severe PPB compression** if true `IC50` matches docking (`~70–100 nM`) versus an optimized `10 nM` lead:

| Assumed `IC50` (`nM`) | Assumed `f_u,p` | `Cmax,u` for 80% RO | `Cmax,tot` for 80% RO | `Cmax,tot` for 90% RO | Lower-bound oral dose* (`Vd/F = 21 L`) | Margin vs. `hERG` (30 µM) | Margin vs. `DP2` (`242 nM`†) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **10** | 0.050 | 40 nM | 0.80 µM (0.30 µg/mL) | 1.80 µM (0.68 µg/mL) | ~6.3 mg | 750× | **6.1×** |
| **10** | 0.010 | 40 nM | 4.00 µM (1.51 µg/mL) | 9.00 µM (3.41 µg/mL) | ~32 mg | 750× | **6.1×** |
| **50** | 0.010 | 200 nM | 20.00 µM (7.57 µg/mL) | 45.00 µM (17.03 µg/mL) | ~159 mg | 150× | **1.2×** |
| **70** *(docking Kd)* | 0.050 | 280 nM | 5.60 µM (2.12 µg/mL) | 12.60 µM (4.77 µg/mL) | ~44.5 mg | 107× | **0.86×** |
| **70** *(docking Kd)* | 0.010 | 280 nM | **28.00 µM (10.59 µg/mL)** | **63.00 µM (23.84 µg/mL)** | **~222 mg** | 107× | **0.86×** |
| **100** | 0.010 | 400 nM | **40.00 µM (15.13 µg/mL)** | **90.00 µM (34.05 µg/mL)** | **~318 mg** | 75× | **0.60×** |
| **500** | 0.010 | 2,000 nM | 200.0 µM (75.67 µg/mL) | 450.0 µM (170.3 µg/mL) | ~1.59 g | 15× | **0.12×** |

*\*Lower bound `Dose ≈ Cmax,tot · Vd/F` (ignoring absorption-phase elimination; typical acidic `Vdss` = 0.3 L/kg = 21 L; at `Vd/F = 70 L`, doses multiply by 3.3×). †Illustrative worst-case margin if `AI_DES_da3af841` retains the DP2 potency of `CHEMBL5839099` (`242 nM`, 4% HSA).*

**Key PK/Toxicity takeaway:** Anionic acids generally carry **lower hERG/QT risk** than basic amines (note ≥75× free margin up to `IC50 = 100 nM` if `hERG IC50 ≥ 30 µM`), **but** at `IC50 = 70–100 nM` and `f_u,p ≤ 0.01`, maintaining 80–90% 15-PGDH engagement demands **28–90 µM total plasma exposure** and **≥220–320+ mg/day** oral burden—driving **acyl-glucuronide DILI**, **OATP1B1/1B3 hepatic uptake DDI**, **OAT1/3/MRP2/BCRP** clearance variability, and **<1× selectivity** against a `242 nM`-like DP2 off-target. Passive permeability and CNS penetration will be modest (pH 7.4 anion + TPSA 69.64 Å²), which may fortuitously spare CNS PGE2 signaling.

### On-Target Mechanism-Based Liabilities (Chronic vs. Pulse Dosing)
- **Tumor-suppressor paradox:** `15-PGDH` suppresses colon carcinogenesis via PGE2 degradation (`PMID:24837432`, `PMID:25503930`, `PMID:27522468`), and expression is lost in colorectal, lung, and prostate cancers. Although `(+)-SW209415` did not promote AML/myeloma xenograft growth acutely (`PMID:29472361`), **chronic 24-week+ dosing** in adults ≥65 y carries occult solid-tumor promotion risk.
- **Human germline *HPGD* loss-of-function genetics:** Biallelic LoF mutations cause **primary hypertrophic osteoarthropathy (PHO / pachydermoperiostosis)**—digital clubbing, periostosis, palmoplantar hyperhidrosis, and delayed cranial-suture closure (`PMID:18500342`, `PMID:21426412`, `PMID:37705574`). Sustained systemic PGE2 elevation also risks pro-thrombotic/vascular prostanoid imbalance, edema, and hyperproliferation.
- **Chronic vs. pulse feasibility:** **Pulse / intermittent dosing** (e.g., short cycles targeting muscle stem-cell bursts or acute injury) is far safer than continuous maximal suppression—making `WO2025006810` MoU FTO an acute strategic constraint.

---

## 5. Integrated FTO & Liability Gate Matrix

| Risk Domain | Severity | Evidence Basis | Mandatory Go / No-Go Gate Experiment |
| :--- | :---: | :--- | :--- |
| **On-target cancer / PHO / thrombosis** | **HIGH** | Tumor suppressor (`PMID:24837432`, `27522468`); *HPGD* LoF → PHO (`PMID:18500342`, `21426412`) | Pulse-dosed PK/PD (`PGE-MUM`), tumor-bearing / APC^min safety study, strict oncology exclusions |
| **No wet-lab potency, MD, or chirality** | **HIGH** | `md_verdict: null`; racemate; omits `S138/Y151/K155/Y217` | Separate `(R)`/`(S)` enantiomers; induced-fit MD (`8CVN`/`9PFL`); LC-MS/MS `15-keto-PGE2` `IC50` (≤10 nM gate) |
| **DP2 (`PTGDR2`) & SDR selectivity** | **HIGH** | `CHEMBL5839099` (`58.9%`) DP2 `EC50 = 242 nM` (4% HSA); SDR homology | Counter-screen **DP2/EP1–EP4**, **SDR panel** (`11β-HSD1`, `17β-HSD1/2`, `CBR1`), **NOTUM**, **LAG-3**, **SYK**, **CaSR** |
| **Acyl glucuronide / DILI & MBI** | **MEDIUM–HIGH** | `COOH` (`PMID:20606003`, `32525307`); `N`-arylpyrr (`PMID:35153194`); `m-CF3-aniline` | Human hepatocyte acyl-glucuronide `t1/2` (>3 h buffer/HSA target), KCN/GSH trapping, CYP3A4/2D6 MBI, Ames ± S9 |
| **Low `f_u,p` / `Cmax,u` & transporter DDI** | **MEDIUM–HIGH** | Acidic CF3-benzamide; 28–90 µM tot at `IC50=70–100 nM`, `f_u=0.01` | Equilibrium dialysis PPB (`h/m/r`), Caco-2 efflux, `OATP1B1/1B3` & `OAT1/3` `IC50`, human `hERG` patch-clamp (≥30 µM) |
| **Patent / FTO (Markush & MoU)** | **MEDIUM–HIGH** | Crowded `WO2020160151A1`, `WO2021151014A1`, `WO2024254599A1`, `WO2025006810` | External patent counsel full-text Markush + intermittent-dosing MoU FTO opinion prior to med-chem spend |
| **Assay interference (NADH / aggregation)** | **MEDIUM** | Push-pull aniline-benzamide near `340/460 nm` | Detergent-shift + orthogonal LC-MS/MS `15-keto-PGE2` & SPR/ITC binding |
| **hERG / QT direct cardiotoxicity** | **LOW–MEDIUM** | Acidic monoanion mitigates hERG vs. basic amines | Manual patch-clamp hERG (`IC50 / Cmax,u ≥ 30×`; ≥100× preferred for ≥65 y sarcopenia) |