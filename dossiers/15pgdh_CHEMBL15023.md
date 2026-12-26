# Primary Audit Dossier: Trifluperidol (`CHEMBL15023`) vs. 15-PGDH (`CHEMBL1293255`)

**Task Key:** `primary_audit:15pgdh_CHEMBL15023` | **Tier:** 1 (Deep Research Pro)  
**Audit Verdict:** **`REJECTED_CLINICAL_SAFETY`**  
**Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`)*

> **Executive Summary:** Trifluperidol is a high-potency, discontinued/withdrawn butyrophenone antipsychotic (never FDA-approved; WHO ATC `N05AD02`) with **zero experimental evidence** linking it to human 15-PGDH (`HPGD`, UniProt `P15428`) inhibition. Its docking score (`-9.849 kcal/mol`) reflects a lipophilic basic-amine pocket fit lacking catalytic `Tyr151`/`Ser138` engagement (`LE = 0.340 kcal/mol/HA`, `LLE = 2.43`, `max_tanimoto = 0.2933`). Critically, checking the hydrochloride salt (`CHEMBL1257039`) reveals **potent hERG (`KCNH2`) blockade at `63.1 nM`** (PubChem AID `588834`), corroborated by severe in vivo guinea pig **QTc prolongation (`Emax = 74.7 ms`, `PMID:18262683`)**. Combined with **sub-nanomolar `DRD2` (`~0.4–0.44 nM`) and `Sigma-1` (`0.83 nM`) affinity**, irreversible EPS/tardive dyskinesia/NMS risk, the butyrophenone elderly-dementia mortality **Black Box Warning** class liability, **CYP2D6 inhibition (`Ki = 170 nM`)**, **EBP inhibition (`Ki = 165 nM`)**, and a **>115-fold unbound-PK shortfall** vs. even an idealized docking `Kd`, trifluperidol is unambiguously disqualified.

---

## 1. Chemical Identity, Regulatory Status & Commercial Access

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **Preferred Name / Class** | Trifluperidol — typical butyrophenone antipsychotic (3-CF3 analog of haloperidol) | `CHEMBL15023`, DrugCentral `2741` |
| **Synonyms / Brands** | Triperidol, Psicoperidol, Psychoperidol, Trisedyl, `R-2498`, `MCN-JR-2498`, `NSC-170978` | ChEMBL, DrugCentral |
| **CAS Numbers** | Free base: **`749-13-3`**; HCl salt (`CHEMBL1257039`): **`2062-77-3`** | DrugCentral, Sigma-Aldrich |
| **DB / ATC / InChIKey** | `DB13552` / **`N05AD02`** (WHO oral DDD: **`2 mg/day`**) / `GPMXUUPHFNMNDH-UHFFFAOYSA-N` | DrugBank, WHO ATC/DDD |
| **SMILES** | `O=C(CCCN1CCC(O)(c2cccc(C(F)(F)F)c2)CC1)c1ccc(F)cc1` | Task JSON / ChEMBL |
| **Physicochemical** | MW `409.42 g/mol`; Formula `C22H23F4NO2`; `ALogP = 4.79`; `TPSA = 40.54 Å²`; HBD `1`, HBA `3`, RTB `6`, Heavy Atoms `29`; Ro5 violations `0`; `QED = 0.5509` | ChEMBL `CHEMBL15023` |
| **Regulatory Status** | **Never FDA-approved** (OpenFDA labels: 0); historically marketed in UK/Europe (`Triperidol`), now withdrawn/discontinued from mainstream clinical markets. `max_phase = 4.0` reflects legacy ex-US marketing. `ClinicalTrials.gov`: **0 trials**. | DrugCentral `2741`, ClinicalTrials.gov |
| **OTC / Vendor Access** | **NOT OTC, NOT a cheap generic.** Research chemical / analytical standard only (HCl salt): **Sigma-Aldrich/Merck `T103` ~\$431 / 25 mg**; **Santa Cruz `sc-253757` ~\$273 / 25 mg**. | Vendor catalogs |

---

## 2. Target Novelty, Literature Audit & Structural Critique

- **ChEMBL Bioactivity Audit:** **0 recorded assays** against human 15-PGDH (`CHEMBL1293255`, UniProt `P15428`) for trifluperidol parent (`CHEMBL15023`; 51 total records), its HCl salt (`CHEMBL1257039`; 61 total records), or close analog haloperidol (`CHEMBL54`). (By contrast, ChEMBL holds `475` potent 15-PGDH inhibitors with `pIC50 ≥ 7.0`.)
- **EuropePMC Novelty Cross-Check:** Querying `trifluperidol AND ("15-PGDH" OR "15-hydroxyprostaglandin" OR HPGD OR "SW033291" OR prostaglandin)` returned **9 hits**, **none** reporting experimental 15-PGDH inhibition or prostaglandin modulation by trifluperidol (matches were unrelated reviews/indexes, e.g. `PMID:11437235`, `PMID:25073644`, `PMID:35656298`, `PMID:39907868`). Querying butyrophenones (`haloperidol`/`droperidol`) + 15-PGDH returned **17 non-specific co-occurrence hits** with **zero validated butyrophenone 15-PGDH inhibitors**.
- **Aging Target Benchmark (`SW033291`):** The validated tool inhibitor **SW033291** (`CHEMBL4061483`) suppresses 15-PGDH with **`Ki = 0.1 nM`** and **`IC50 = 1.23–2.53 nM`** (`pChEMBL = 8.60–10.00`; `PMID:26068847`, `PMID:28398755`, `PMID:36322935`), rescuing aged muscle mass/strength (`PMID:33303683`) and cartilage (`PMID:41308124`). Trifluperidol shows minimal chemical similarity (**`max_tanimoto = 0.2933`**).
- **Docking Pose & MD Status:** Consensus score **`-9.849 kcal/mol`** (`conf1 = -10.014`, `conf2 = -9.685`; `18` contacts, `5` polar; **no MD validation: `md_verdict = null`**). Comparing docking contacts (`ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET143_A, PHE185_A`) to human 15-PGDH (`PDB:2GDZ`, 1.65 Å, `PMID:21072165`; UniProt `P15428`):
  - Contacts overlap the **hydrophobic substrate channel** (`Leu139`, `Ala140`, `Met143`, `Phe185`, `Ile190`, `Ile194`, `Ile210`) and cofactor/substrate-edge residue **`Gln148`**, **but miss direct contacts with the catalytic proton-acceptor `Tyr151` and `Ser138`**, which anchor authentic inhibitors such as `SW033291`.
  - Theoretical equilibrium conversion of `-9.849 kcal/mol` implies an idealized `Kd` of **`60.3 nM` (298.15 K)** or **`114.8 nM` (310.15 K)**. In practice, empirical scoring functions routinely overestimate binding of lipophilic (`ALogP = 4.79`), protonated piperidines by 10–1,000× (`LE = 0.340 kcal/mol/HA`; **`LLE = 2.43`**, far below the `≥5` drug-likeness threshold). Real-world affinity is likely `≥0.5–10 µM` (or inactive).

---

## 3. Polypharmacology & Experimental Off-Target Profile

*(Compiled from `CHEMBL15023`, salt `CHEMBL1257039`, and primary literature. Notice why auditing the HCl salt was essential: the hERG and HepG2 hits reside exclusively under `CHEMBL1257039`.)*

| Target (ChEMBL ID) | Species / Assay | Potency / Type | Source | Translational Impact |
| :--- | :--- | :--- | :--- | :--- |
| **15-PGDH / `HPGD`** (`CHEMBL1293255`) | Human (`P15428`) | **No data (0 hits)** | ChEMBL, EuropePMC | Unvalidated docking-only hypothesis |
| **Dopamine `D2` (`DRD2`)** (`CHEMBL217`) | Mammalian/human radioligand; D2/D1 selectivity = `10` | **`Ki ~0.4–0.44 nM`** (literature consensus; vs. haloperidol `0.16–8.5 nM`) | PMC/PDSP literature; `PMID:1060115`; `PMID:21413808` | **Primary liability:** EPS, dystonia, TD, hyperprolactinemia, NMS |
| **Sigma-1 (`SIGMAR1`)** (`CHEMBL287`, `CHEMBL3602`) | Radioligand displacement (`[3H](+)-pentazocine`) | **`Ki = 0.83 nM`** (`pChEMBL = 9.08`); rat liver **`0.8 nM`** | `PMID:16033255`; `PMID:19673530` | Potent CNS/ER chaperone modulation; sigma-mediated cytotoxicity at high µM (`PMID:7823122`) |
| **hERG (`KCNH2`)** (`CHEMBL240`) | Human NCGC confirmatory qHTS thallium-flux (`AID 588834`) | **`Potency = 63.1 nM` (Active)** *(DrugCentral in silico `pIC50 = 6.528` ≈ 296 nM)* | `CHEMBL1257039` / `CHEMBL1794573`; DrugCentral `2741` | **FATAL SAFETY FLAG:** Torsadogenic QT risk (haloperidol hERG `IC50 = 28.1–32.0 nM`, `CHEMBL1135758`) |
| **ERG2 sterol isomerase** (`CHEMBL3224`) | *S. cerevisiae* radioligand | **`Ki = 0.15 nM`** (`pChEMBL = 9.82`) | `PMID:16033255`; `PMID:9146879` | High affinity for sterol isomerase pharmacophore |
| **Human EBP** (`CHEMBL4931`) | Human Δ8,Δ7-sterol isomerase | **`Ki = 165.0 nM`** (`pChEMBL = 6.78`) | `PMID:16033255` | Cholesterol biosynthesis disruption / endocrine off-target |
| **CYP2D6** (`CHEMBL289`) | Human liver microsomes / qHTS confirmatory | **`Ki = 170.0 nM`** (`pChEMBL = 6.77`); qHTS **`AC50 = 501.2 nM`** (Active) | `PMID:8487254`; `CHEMBL1201862` | **Moderate-to-strong DDI liability** (co-administered drugs) |
| **CYP3A4** (`CHEMBL340`) | Human qHTS panel | `AC50 = 39.8 nM` (**Inconclusive**; activator: Not Active) | `CHEMBL1201862` | Unconfirmed alert requiring orthogonal IC50 check |
| **BSEP** (`CHEMBL6020`) | Sf21 vesicles (`[3H]`-taurocholate) | **`IC50 = 19.7 µM`** (`pChEMBL = 4.71`) | `PMID:22961681` | Moderate cholestatic DILI mechanism risk at high exposure |
| **HepG2 Cytotoxicity** (`CHEMBL3879801`) | Cell-based qHTS (`AID 743395`) | **`AbsAC35 = 22.22 µM`** (Active); separate TGF-β cytotox counterscreen inactive at `11.2 µM` | `CHEMBL1257039` / `CHEMBL1201862` | Micromolar hepatocyte cytotoxicity signal |
| **mTORC1 pathway** (`CHEMBL2842`) | MEF cell-based qHTS | `13.1 µM` (Active cytometry) / `14.7 µM` (Inconclusive HCI) | `CHEMBL1201862` | Non-specific autophagy/lysosomotropic stress (`PMID:27168224`) |
| **ALOX15B / MAPK1** (`CHEMBL2457`, `CHEMBL4040`) | Human qHTS | Inactive (`15.8 µM` / `4.0 nM` Not Active) | `CHEMBL1201862` | No eicosanoid lipoxygenase hit |

---

## 4. Human Pharmacokinetics, Bioavailability & Free-Concentration Math

| PK Parameter | Trifluperidol Status / Estimate | Haloperidol Reference (Class Comparator) |
| :--- | :--- | :--- |
| **Oral Dose Regimen** | WHO DDD: **`2 mg/day` oral** (historical `0.5–6 mg/day`, up to `8 mg/day`) | WHO DDD `8 mg/day` (4× lower mg potency than trifluperidol) |
| **Oral Bioavailability (`%F`)** | **Human `%F` unpublished** in modern FDA/EMA compendia; early distribution studies only (`PMID:5536974`, `PMID:5113569`) | `60–70%` oral (significant hepatic first-pass) |
| **Absorption / BBB** | Lipophilic weak base (`ALogP = 4.79`, `TPSA = 40.54 Å²`); **extensive CNS/BBB penetration** (required for antipsychotic action) | `Tmax ~2–4 h` oral; high BBB entry |
| **Metabolism (Phase I/II)** | Hepatic N-dealkylation & carbonyl reduction (`CYP3A4`/`CYP2D6`); **piperidine-OH glucuronidation**; **MPTP-like pyridinium dehydration bioactivation risk** (analogous to haloperidol → `HPP+`, `PMID:19812350`) | `CYP3A4`/`CYP2D6`, carbonyl reductase, `UGT` glucuronidation; neurotoxic `HPP+` |
| **Human PPB / `fu`** | **`92.32%` bound → `fu = 0.0768`** (equilibrium dialysis, AstraZeneca `CHEMBL3301361`; rat `89.05%` bound) | `89–93%` bound (`~90%`) |
| **Elimination Half-Life (`t1/2`)** | Exact modern human consensus **not formally established** (secondary sources cite ~10–24 h) | `14–37 h` oral (~24 h mean) |
| **Total / Unbound `Cmax`** | **No verified modern human `Cmax` dataset.** *Analog-scaled estimate* from `2 mg` haloperidol (`0.8–2.8 ng/mL`) using `MW = 409.42` & `fu = 0.0768`: **`Cmax,tot ≈ 1.95–6.84 nM`**, **`Cmax,u ≈ 0.150–0.525 nM`** | `2 mg` single oral: `0.8–2.8 ng/mL`; chronic TDM window: `1–10 ng/mL` |

### Free-Concentration Gap & Safety Index (`Cmax,u` vs. Potency & Toxicity)

*(Formulas: `Ctotal (nM) = (ng/mL ÷ 409.42) × 1000`; `Cmax,u = Ctotal × 0.0768`. Note: `Cmax,u` below is an **analog-scaled bound** from haloperidol `2 mg` and `10 ng/mL` upper TDM, explicitly labeled because direct human trifluperidol `Cmax` is unpublished.)*

| Scenario (Plasma Level) | `Cmax,u` | `DRD2` Occ. (`Ki = 0.4 nM`) | `Sigma-1` Occ. (`Ki = 0.83 nM`) | Gap vs. Ideal 15-PGDH `Kd` (`60.3 nM` / `114.8 nM`)* | Gap vs. Realistic `IC50` (`0.5–5 µM`) | **hERG SI** (`63.1 nM ÷ Cmax,u`)† |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Analog `2 mg` low (`0.8 ng/mL`)** | `0.150 nM` | `27.3%` | `15.3%` | **`402×` / `765×` short** | `3,333× – 33,333×` short | `421×` |
| **Analog `2 mg` high (`2.8 ng/mL`)** | `0.525 nM` | **`56.8%`** | `38.8%` | **`115×` / `219×` short** | `952× – 9,520×` short | `120×` |
| **Upper TDM proxy (`10 ng/mL`)** | `1.876 nM` | **`82.4%`** | `69.3%` | **`32×` / `61×` short** | `267× – 2,665×` short | **`33.6×`** *(borderline!)* |
| **Required for 50% Ideal 15-PGDH** | `60.3–114.8 nM` | **`99.3–99.7%`** | `98.6–99.3%` | `1×` *(hypothetical best case)* | `0.01×–0.23×` | **`0.55× – 1.05×`** *(FATAL!)* |

*\*Theoretical `Kd = exp(ΔG/RT)` from `-9.849 kcal/mol` (`60.3 nM` at `298.15 K`, `114.8 nM` at `310.15 K`). †Redfern provisional cardiac safety benchmark requires **`SI ≥ 30×`** (`PMID:12667944`).*

- **Delivery / Reformulation Check:** Poor bioavailability is **not** the failure mode. Trifluperidol is lipophilic, orally absorbed, and strongly BBB-penetrant. Phytosomal, liposomal, or sublingual delivery would **not** create a therapeutic window — it would simply elevate free exposure toward **`DRD2` saturation (`>80–99%`), hERG blockade (`SI ≤ 1–34×`), and lethal arrhythmia**.

---

## 5. Clinical Safety, Cardiotoxicity & Target-Level Risk Assessment

| Safety Domain | Verified Evidence | Severity |
| :--- | :--- | :--- |
| **hERG / QTc / TdP** | Active human hERG inhibitor **`63.1 nM`** (`AID 588834`, `CHEMBL1257039`). In vivo anesthetized Dunkin-Hartley guinea pig (`CHEMBL1154445`, `PMID:18262683`): **`QTc Emax = 74.7 ms`** at `10 mg/kg` i.v.; **`EC50 = 7.65 µmol/kg` (~`3.13 mg/kg` i.v.)** for `50 ms` QTc prolongation *(note: ChEMBL also displays a unit-conversion artifact of `3,090,295.43 nM` from `pEC50 = 2.51` g/kg — excluded as non-molar)*. Haloperidol comparator triggers FDA QTc/TdP warnings. | **CRITICAL (Disqualifying)** |
| **CNS / EPS / TD / NMS** | Ultra-high potency `DRD2` antagonist (`Ki ~0.4 nM`); severe acute dystonia, parkinsonism, akathisia, and life-threatening **neuroleptic malignant syndrome (NMS)** risk. Prospective elderly cohorts on first-generation butyrophenones exhibit **`~20–25%` 1-yr and `42–53%` 3-yr cumulative tardive dyskinesia** (high irreversible burden). | **CRITICAL (Disqualifying)** |
| **FDA Black Box Class Warning** | Although trifluperidol itself was never FDA-approved (`black_box_warning = 0` in ChEMBL), its structural class comparator **haloperidol (`CHEMBL54`)** carries **3 US Black Box Warnings** (ChEMBL IDs `872`, `2514`, `5108`), including **`1.6–1.7×` increased mortality in elderly patients with dementia-related psychosis**. | **CRITICAL (Geriatric Cohort)** |
| **Neurotoxic Bioactivation** | Shares the 4-phenyl-4-hydroxypiperidine motif susceptible to dehydration/oxidation to MPTP-like **pyridinium metabolites (`HPP+` analogs)** associated with mitochondrial Complex I inhibition and nigrostriatal toxicity (`PMID:19812350`). | **HIGH** |
| **DILI / Cytotoxicity / BSEP** | HepG2 cytotoxicity `AbsAC35 = 22.22 µM` (`AID 743395`); sigma-ligand cytotoxicity in C6 glioma cells (`100 µM`, 24 h; `PMID:7823122`); human BSEP `IC50 = 19.7 µM` (`PMID:22961681`). Margin is wide at `0.5 nM` unbound but compresses sharply at supratherapeutic exposure. | **MODERATE** |
| **DDI / Endocrine / Repro** | **CYP2D6 `Ki = 170 nM`** (`PMID:8487254`); **EBP `Ki = 165 nM`** (`PMID:16033255`); chronic `DRD2` blockade causes sustained **hyperprolactinemia** (galactorrhea, bone density loss, rodent mammary/pituitary hyperplasia). Crosses placenta; neonatal EPS/withdrawal risk. No IARC human carcinogen classification identified. | **HIGH** |
| **On-Target 15-PGDH Caveat** | Systemic chronic 15-PGDH suppression elevates `PGE2`, which acts as a tumor-promoter in **colon cancer metastasis** (`PMID:36288851`; 15-PGDH is a tumor suppressor). Any valid longevity program requires tissue-targeted, non-oncologic strategies. | **MODERATE (Target-level)** |

---

## 6. Clinical Repurposing Checklist & Recommendation

1. **PubMed novelty:** **CONFIRMED NOVEL (but unvalidated)** — 0 ChEMBL assays (`CHEMBL1293255`) and 0 EuropePMC experimental reports linking trifluperidol to 15-PGDH.
2. **Oral bioavailability & delivery check:** Human `%F`/`Cmax`/`t1/2` are unpublished; verified human **`fu = 0.0768`** (`92.32%` PPB, `CHEMBL3301361`). High lipophilicity/BBB entry means reformulation **cannot** solve safety — it worsens CNS/cardiac risk.
3. **Clinical PK/dose realism:** Analog-scaled `2 mg` oral `Cmax,u` (`0.15–0.53 nM`) is **`115×–402×` below** even the optimistic docking `Kd` (`60.3 nM` at `298 K`) and **`>950×–33,000×` below** realistic binding potencies.
4. **Regimen & safety fit:** **`REJECTED_CLINICAL_SAFETY`** — fails hERG/QTc, `DRD2`/EPS/TD/NMS, elderly-mortality BBW, CYP2D6 DDI, and pyridinium neurotoxicity checks. Do **not** test clinically or advance to MD.
5. **Lab & OTC access:** Free base CAS `749-13-3` / HCl `2062-77-3`; **not OTC**, discontinued clinically, expensive lab standard only (`~\$273–\$431 / 25 mg`).

**Recommendation:** **STOP / ARCHIVE.** Reallocate 15-PGDH aging-research effort toward **non-CNS, hERG-clean, selective chemotypes** with verified enzymatic `Ki`/`IC50` (e.g., orally bioavailable quinoxaline amides such as `PMID:36322935` or `SW033291` derivatives) with oncology-aware intermittent/local dosing.

---

## Key Verified References
- `CHEMBL15023` (Trifluperidol), `CHEMBL1257039` (HCl salt), `CHEMBL1293255` (`P15428`), `CHEMBL4061483` (`SW033291`), `CHEMBL54` (Haloperidol), `CHEMBL3301361` (AstraZeneca PPB), `CHEMBL1201862` / PubChem `AID 588834` & `AID 743395`; DrugCentral `2741`; DrugBank `DB13552`.
- Cardiotoxicity / Safety: `PMID:18262683` (guinea pig QTc), `PMID:12667944` (Redfern 30× hERG margin), `PMID:22961681` (BSEP), `PMID:7823122` (sigma cytotoxicity), `PMID:19812350` (haloperidol pyridinium/UGT metabolism).
- Off-targets & PK: `PMID:8487254` (CYP2D6), `PMID:16033255` & `PMID:19673530` (Sigma-1/EBP/ERG2), `PMID:9146879` (ERG2), `PMID:21413808` (D2/D1 selectivity), `PMID:1060115` (striatal D2), `PMID:5536974` & `PMID:5113569` (legacy butyrophenone PK), `PMID:27460622` (DDD method).
- 15-PGDH Biology & Structure: `PMID:21072165` (`PDB:2GDZ`), `PMID:26068847` (`SW033291`, *Science* 2015), `PMID:28398755`, `PMID:33303683` (aged muscle, *Science* 2021), `PMID:36322935` (quinoxaline inhibitors), `PMID:41308124` (cartilage, *Science* 2026), `PMID:36288851` (colon cancer metastasis caveat).