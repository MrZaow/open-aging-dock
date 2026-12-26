<!-- task_key=pk_cmax_audit:ephx2_CHEMBL160293 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 10 PK / Cmax Audit — Amesergide (`ephx2_CHEMBL160293`)

**Audit Verdict:** `PK_LOW_EXPOSURE` *(with conditional `PK_SAFETY_BLOCK` upon dose escalation to force target engagement ≥100 nM free)*  
**Target:** Soluble epoxide hydrolase / bifunctional epoxide hydrolase 2 (`EPHX2`, `UniProt:P34913`, `HYES_HUMAN`, 555 aa, 141 PDB entries, `CHEMBL2409`)  
**Docking / MD Prior:** Consensus ΔG = `-11.662 kcal/mol`; MD verdict = `STABLE_BINDER`; **Experimental EPHX2 bioactivity = 0 records** (ChEMBL, PubChem, EuropePMC)

---

## 1. Compound Identity & Regulatory / Label Status

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **INN / USAN / Code** | Amesergide (`LY237733`, `LY-237733`, `LY 237733`) | `CHEMBL160293`, PubChem `CID:9821951` |
| **CAS / UNII / Cross-IDs** | `121588-75-8` / `EJL329H95R` / `DrugBank:DB20635` / `GTPL199` | PubChem PUG-View, NCATS Inxight |
| **InChIKey / Formula / MW** | `KEMOOQHMCGCZKH-JMUQELJHSA-N` / `C25H35N3O` / `393.58 g/mol` (`393.6` PubChem) | `CHEMBL160293`, `CID:9821951` |
| **Canonical SMILES** | `CC(C)n1cc2c3c(cccc31)[C@H]1C[C@@H](C(=O)NC3CCCCC3)CN(C)[C@@H]1C2` | `CHEMBL160293` |
| **Originator / Class** | Eli Lilly; synthetic N1-isopropyl ergoline-8β-carboxamide (lysergamide family) | `PMID:1731051`, `PMID:2299630` |
| **Development Status** | Max Phase 2 (`max_phase: 2.0`); **never approved/marketed** (`first_approval: None`); discontinued | `CHEMBL160293`, PubChem |
| **FDA / DailyMed / EMA** | **0 prescribing labels** (OpenFDA HTTP 404; DailyMed SPLs = `0`; no EMA/marketed label) | OpenFDA, DailyMed (2026-12-25) |
| **Boxed Warning / Withdrawn** | `black_box_warning: 0`; `withdrawn_flag: False` (never marketed, not a withdrawal) | `CHEMBL160293` |
| **ClinicalTrials.gov** | **0 trials** for `amesergide`, `LY237733`, or `LY-237733` (predates FDAMA/CT.gov registry) | ClinicalTrials.gov v2 |
| **PubMed / EuropePMC Depth** | **15 PubMed records** (1990–2004); 26 EuropePMC hits; **0 human PK parameter papers** | PubMed, EuropePMC |

*Note on primary literature error:* `PMID:21440001` (`PMCID:PMC3179857`) groups amesergide in a list referring to "FDA-approved" 5-HT2B antagonists; ChEMBL, OpenFDA, and DailyMed confirm it was **never FDA-approved**.

---

## 2. Human & Translational Pharmacokinetics Parameter Table

**Key Finding:** No human quantitative PK parameters (`mg` regimen, `%F`, food effect, `Cmax`, `Tmax`, `AUC`, `fu`, `t1/2`, `CL/F`, `Vz/F`, or excretion fractions) are publicly available in FDA/EMA labels, DailyMed, ChEMBL, or PubMed/EuropePMC. Bioavailability and human dosing were confirmed only qualitatively via oral CNS pharmacodynamic blockade in humans.

| PK Parameter | Verified Human Value | Preclinical / Qualitative Evidence & Source |
| :--- | :--- | :--- |
| **Standard Oral Dose** | **Not published** (unapproved; regimen absent from indexed abstracts) | Evaluated in healthy volunteers (`PMID:8853213`, `PMID:7981017`) and 12-wk double-blind MDD trials (`PMID:8736463`, `PMID:9127826`, `PMID:15377745`). Preclinical rat active range: `<1 mg/kg` sexual behavior (`PMID:1731051`); `0.01–0.1 mg/kg i.v.` vascular 5-HT2 blockade (`PMID:8410979`). |
| **Oral Bioavailability (`%F`)** | **Not reported** | Orally active in humans (complete blockade of oral d-fenfluramine `0.5 mg/kg` prolactin response, `PMID:8853213`) and in rats (`PMID:8027933`). |
| **Food Effect** | **Not reported** | Lipophilic basic ergoline (`XLogP 4.1`, `ALogP 4.63`); food effect uncharacterized. |
| **Plasma Protein Binding (`fu`)** | **Not reported** | Modeled sensitivity range `fu = 0.01–0.10` (high lipophilicity `XLogP 4.1–4.63`, basic ergoline amine; class-typical high PPB). |
| **Peak Plasma `Cmax,total`** | **Not reported** | Close Lilly ergoline plasma HPLC assay (sergolexole & LY215840, `PMID:9174275`) had LLOQ `10 ng/mL` (range `10–1000 ng/mL`), framing low-to-mid `ng/mL` assay expectations. |
| **Unbound Peak `Cmax,u`** | **Not reported** *(modeled: `0.025–12.7 nM`)* | See exact arithmetic sensitivity matrix (Section 4) over `1–50 ng/mL` total and `fu = 0.01–0.10`. |
| **`AUC`, `Tmax`, `Vd`, `CL`** | **Not reported** | No published human NCA or compartmental PK parameters. |
| **Terminal Half-life (`t1/2`)** | **Not reported** | Described as having a "long duration of action" orally (`PMID:8027933`) and "much longer serum half-life than sergolexole" preclinically (`PMID:1731051`); active metabolite may extend PD duration. |
| **Major Metabolism / CYP** | **4-Hydroxylation** (cyclohexyl C4) + **CYP2D6 probe interaction** | Major active metabolite: `4-hydroxyamesergide` (`CID:129457`, `CAS:121566-75-4`, `PMID:8027933`), ~3× more potent than parent for rat i.v. 5-HT2 blockade, orally active with similar/longer duration. Human dextromethorphan phenotyping letter (`PMID:7981017`, `PMCID:PMC1364862`, MeSH: `Cytochrome P-450 CYP2D6`, `Cytochrome P-450 Enzyme Inhibitors`); abstract not indexed—exact metabolic ratio unverified. |
| **BBB / CNS Penetration** | **High (qualitative, confirmed)** | Physicochemically CNS-favorable (`TPSA 37.27 Å²`, `HBD 1`, `MW 393.58`). Confirmed centrally active in humans: blocks d-FEN prolactin release (`PMID:8853213`) and alters ACC/mPFC cerebral perfusion in MDD (`PMID:15377745`). `4-OH-amesergide` also blocks central quipazine-induced corticosterone in rats (`PMID:8027933`). |
| **Excretion / Mass Balance** | **Not reported** | No radiolabeled ADME study published. |

---

## 3. Physicochemical & Ergoline Comparator Profile

| Compound (IDs) | Formula / MW | XLogP / ALogP | TPSA (Å²) | HBD / HBA / RTB | Ro5 / CNS Filter | Max Phase |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Amesergide** (`CHEMBL160293`, `CID:9821951`) | `C25H35N3O` / `393.58` | `4.1` / `4.63` | `37.27` | `1` / `2–3` / `3` | Pass / Favorable | 2 (disc.) |
| **4-OH-Amesergide** (`CID:129457`, `121566-75-4`) | `C25H35N3O2` / `409.6` | `3.0` / — | `57.5` | `2` / `3` / `3` | Pass / Favorable | Metabolite |
| **Sergolexole** (`CHEMBL3991393`, `CID:60262`) | `C26H36N2O3` / `424.59` | `4.1` / `4.68` | `43.7` | `0` / `4–5` / `4–5` | Pass / Favorable | 2 (disc.) |
| **Methysergide** (`CHEMBL1065`, `CID:9681`) | `C21H27N3O2` / `353.47` | `2.3` / `1.94` | `57.5` | `2` / `3–4` / `4` | Pass / Favorable | 4 |

*Note:* Both amesergide (`QED 0.83`) and `4-hydroxyamesergide` (`TPSA 57.5 Å²`, `HBD 2`, `MW 409.6`) satisfy Lipinski Ro5, Veber, and standard passive-BBB cutoffs (`MW < 450`, `TPSA < 90 Å²`, `HBD ≤ 2`).

---

## 4. Free-Concentration Arithmetic (`Cmax,u`) & Target-Engagement Ratios

Exact unit conversion at **`MW = 393.58 g/mol`**:  
`1 ng/mL = (1 × 1000) / 393.58 = 2.5408 nM`  |  `1 nM = 0.3936 ng/mL`  
Formula: **`Cmax,u (nM) = Cmax,total (nM) × fu`**

Verified primary off-target anchor: ChEMBL `CHEMBL160293` rat jugular vein 5-HT2 antagonist `-Log KB = 9.67` → **`KB = 10^(9−9.67) = 0.214 nM`** (`PMID:2299630` / `AID:5040`). Canine coronary 5-HT7 `-Log KB = 6.7` → **`KB = 199.5 nM`** (`PMID:8667223`).

### 4a. Modeled Exposure Sensitivity Grid (Unbound `Cmax,u` vs Assumed `EPHX2 IC50`)

| `Cmax,total` | `fu` | **`Cmax,u` (nM)** | `Cmax,u / 100 nM` | `Cmax,u / 1 µM` | `Cmax,u / 10 µM` | `Cmax,u / 5-HT2 KB (0.214 nM)` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `1 ng/mL` (`2.54 nM`) | `0.01` | **`0.025 nM`** | `0.00025×` | `0.000025×` | `0.0000025×` | `0.12×` |
| `5 ng/mL` (`12.70 nM`) | `0.05` | **`0.635 nM`** | `0.00635×` | `0.000635×` | `0.0000635×` | `2.97×` |
| `10 ng/mL` (`25.41 nM`) | `0.05` | **`1.270 nM`** | `0.01270×` | `0.001270×` | `0.0001270×` | `5.94×` |
| `20 ng/mL` (`50.82 nM`) | `0.05` | **`2.541 nM`** | `0.02541×` | `0.002541×` | `0.0002541×` | `11.88×` |
| `50 ng/mL` (`127.04 nM`) | `0.10` | **`12.704 nM`** | `0.12704×` | `0.012704×` | `0.0012704×` | `59.42×` |
| `100 ng/mL` (`254.08 nM`) | `0.10` | **`25.408 nM`** | `0.25408×` | `0.025408×` | `0.0025408×` | `118.84×` |

### 4b. Required Total Plasma `Cmax` to Achieve `Cmax,u = IC50` (1× Coverage)

| Assumed EPHX2 `IC50` | Required `Cmax,total` (`fu = 0.01`) | Required `Cmax,total` (`fu = 0.05`) | Required `Cmax,total` (`fu = 0.10`) | Off-Target 5-HT2 `Cmax,u / KB` |
| :--- | :---: | :---: | :---: | :---: |
| **`100 nM`** | `10,000 nM` (`3,935.8 ng/mL`) | `2,000 nM` (`787.2 ng/mL`) | `1,000 nM` (`393.6 ng/mL`) | **`467×`** |
| **`1 µM` (`1,000 nM`)** | `100,000 nM` (`39.36 µg/mL`) | `20,000 nM` (`7.87 µg/mL`) | `10,000 nM` (`3.94 µg/mL`) | **`4,677×`** |
| **`10 µM` (`10,000 nM`)** | `1,000,000 nM` (`393.58 µg/mL`) | `200,000 nM` (`78.72 µg/mL`) | `100,000 nM` (`39.36 µg/mL`) | **`46,773×`** |

**Interpretation:** Even at a generous `50 ng/mL` total / `fu = 0.10` (`Cmax,u = 12.7 nM`), target engagement reaches only **12.7% (`0.127×`) at `100 nM`**, **1.3% at `1 µM`**, and **0.13% at `10 µM`** — while saturating vascular/central 5-HT2 receptors ~59× above `KB` (`0.214 nM`). Note species caveat: N1-alkyl ergolines display lower affinity at human/monkey vs rat 5-HT2A due to the TM5 `Ala242Ser` substitution (`PMID:8114677`, `PMID:8223886`); secondary compilation (Wikipedia, primary citations not indexed in PubMed API) lists human/literature `Ki = 1.96–15.1 nM` (5-HT2A/2B/2C), `57.9 nM` (5-HT1D), `78.0 nM` (5-HT7), `13 nM` (`4-OH-amesergide` α2), and `150–730 nM` (D1/D2/α1/5-HT1A)—even at `15 nM`, `Cmax,u = 100 nM` still represents severe polypharmacology (>6.7× 5-HT2, >7.7× α2, ~1.3× 5-HT7).

---

## 5. Clinical sEH (`EPHX2`) Inhibitor Benchmarks & ClinicalTrials.gov Landscape

No trial evaluates **amesergide** in EPHX2, aging, or inflammation. Active clinical translation of **sEH inhibition** relies on **picomolar-to-low-nanomolar** selective urea/amide inhibitors (`CHEMBL2409`):

| Benchmark Inhibitor | Human EPHX2 Potency (`CHEMBL2409`) | Clinical PK / PD Highlights | Key `NCT` Trials (Aging / Neuro / Cardio-Metabolic) |
| :--- | :--- | :--- | :--- |
| **`EC5026`** (`CHEMBL4752759`) | `Ki < 0.05 nM`; `IC50 = 0.4–1.73 nM` | Ph1a SAD `0.5–24 mg`, `t1/2 = 41.8–59.1 h`; `8 mg` fed: `+66% Cmax`, `+53% AUC` (`PMID:39300734`, `PMCID:PMC11413051`) | `NCT07142044` (Ph1/2 PD, ages 50–80, N=18, recruiting); `NCT06438471` (Ph1 SCI pain, N=36) |
| **`GSK2256294`** (`CHEMBL3818875`) | `IC50 = 0.027–0.028 nM` (enz.); `0.66 nM` (HEK); `6.83 nM` (whole blood) | Ph1 `2–20 mg` SD & `6/18 mg QD ×14 d`, `t1/2 = 25–43 h`; no age/food/sex PK effect; `41.9–99.8%` sEH block for 24 h (`PMID:26620151`) | `NCT02006537` (Ph1 young vs **elderly**, N=28); `NCT03318783` (Ph1/2 SAH); `NCT03486223` (Ph2 IR); `NCT01762774` (Ph1 COPD) |
| **`AR9281`** (`CHEMBL436774`) | `IC50 = 7–15 nM`; `57 nM` (HUVEC); `Ki = 19.5 nM` | Ph1 `10–1000 mg` SD, `100–400 mg q8h ×7 d`, `t1/2 = 3–5 h`; ≥90% sEH block 8–12 h (`PMID:21422238`) | `NCT00847899` (Ph2 HTN/IGT, N=150, completed) |
| **`TPPU`** (`CHEMBL1258904`) | `IC50 = 3.7–12.8 nM`; `Ki = 0.91 nM` | Preclinical tool compound | No human trials *(cf. `NCT05575713` observational MDD/sEH, N=330; `NCT00654966` Ph2 HF)* |

**Takeaway:** Clinical sEH inhibitors achieve ≥90% blood target engagement only because their `IC50`/`Ki` is **`0.03–15 nM`**, ~10×–3,000× more potent than a `100 nM` docking hit assumption.

---

## 6. Safety, Reproductive Toxicology & Dose-Escalation Barriers

1. **Ergoline Fibrotic / Valvulopathy Class Nuance:** Long-term ergot derivatives (methysergide, pergolide, cabergoline, ergotamine) cause retroperitoneal/cardiac valvular fibrosis via **5-HT2B agonism** (`PMID:26712075`, `PMID:38214279`, `PMID:21440001`). **Parent amesergide is a 5-HT2B *antagonist*** (`PMID:21440001`, PubChem `AID:624228`/`1346903`), reducing direct agonist risk. **Critical gap:** the human 5-HT2B functional efficacy (antagonist vs partial agonist) of its major circulating metabolite **`4-hydroxyamesergide`** (`PMID:8027933`) is **unpublished** — directly analogous to methysergide, whose active metabolite drives 5-HT2B valvulopathy.
2. **Clinical Adverse Events & DDI Flags:** One case report documents **rhabdomyolysis** during amesergide treatment following moderate alcohol intake and physical exertion (`PMID:7817348`, *Therapie* 1994). Human dextromethorphan phenotyping (`PMID:7981017`, *Br J Clin Pharmacol* 1994) raises a **CYP2D6 interaction** flag requiring full DDI characterization before chronic polypharmacy in older adults.
3. **Developmental / Maternal Toxicity & FDA BSA HED Scaling (60 kg adult):**
   - **Rat (`PMID:8529820`, `PMID:8118111`):** Oral GD6–17 `NOEL = 10 mg/kg/day` (HED = `1.613 mg/kg` = **`96.8 mg/day`**; 10× MRSD = `9.68 mg/day`); maternal & fetal weight depression at `30 mg/kg/day` (no structural teratogenicity). Reversible lactational progeny weight suppression at `30 mg/kg/day`.
   - **Rabbit (`PMID:8529820`):** Oral GD6–18 **maternal `NOEL = 0.2 mg/kg/day`** (HED = `0.065 mg/kg` = **`3.9 mg/day`**; 10× MRSD = **`0.39 mg/day`**); decreased food consumption at `2 mg/kg/day` (`HED 38.7 mg/day`); developmental `NOEL = 15 mg/kg/day` (`HED 290.3 mg/day`).
4. **Literature Note:** `PMID:15377745` abstract refers to amesergide as acting "as reuptake inhibitors" alongside SSRIs; primary pharmacology papers (`PMID:1731051`, `PMID:2125095`, `PMID:8027933`, `PMID:8853213`) establish it strictly as a **5-HT2 antagonist** (not an SSRI).

---

## 7. Data-Gap Summary & Verdict Justification

**Final Verdict: `PK_LOW_EXPOSURE`**

- **Why NOT `PK_REACHABLE_CHRONIC` / `PK_PULSE_ONLY`:** Human `Cmax`, `%F`, `fu`, `AUC`, and `t1/2` are **completely absent** from public regulatory and peer-reviewed sources, and modeled CNS ergoline unbound peak exposure (`0.025–12.7 nM`) fails to reach even `1×` of a `100 nM` (`≤0.13×`), `1 µM` (`≤0.013×`), or `10 µM` (`≤0.0013×`) assumed `IC50` — with **zero experimental evidence** that amesergide inhibits human `EPHX2`.
- **Why `PK_LOW_EXPOSURE` rather than primary `PK_SAFETY_BLOCK`:** Amesergide carries no FDA boxed warning, no market withdrawal, no structural teratogenicity, tolerated 12-week MDD trials, and parent 5-HT2B antagonism (not agonism). Thus its **primary disqualifier** is unquantified/insufficient free exposure vs target potency. However, **attempting dose escalation to force `Cmax,u ≥ 100 nM` (`394–3,936 ng/mL` total)** *would* cross into **`PK_SAFETY_BLOCK`** territory (massive 5-HT2/α2/5-HT7 saturation, unexcluded `4-OH-amesergide` 5-HT2B agonism, rhabdomyolysis signal, CYP2D6 liability, and rabbit maternal NOEL `0.2 mg/kg/day`).
- **Required Gating Experiments (if pursued as a non-ergoline scaffold cue only):** (1) Recombinant human EPHX2 `IC50`/`Ki` (14,15-EET + CMNPC assays) vs `EC5026`/`GSK2256294`; (2) human `fu`, CYP2D6 IC50/TDI, and hepatocyte clearance; (3) `4-hydroxyamesergide` functional 5-HT2B β-arrestin/Gq agonism screen.

**Key Verified Citations:** `CHEMBL160293` · `CHEMBL2409` · `CHEMBL4752759` (`EC5026`) · `CHEMBL3818875` (`GSK2256294`) · `CHEMBL436774` (`AR9281`) · `CHEMBL1258904` (`TPPU`) · `CHEMBL1065` · `CHEMBL3991393` · `UniProt:P34913` · `CID:9821951` · `CID:129457` · `CAS:121588-75-8` · `CAS:121566-75-4` · `DB20635` · `PMID:2125095` · `PMID:2299630` · `PMID:1731051` · `PMID:8118111` · `PMID:8223886` · `PMID:8410979` · `PMID:8027933` · `PMID:7981017` (`PMCID:PMC1364862`) · `PMID:7817348` · `PMID:8114677` · `PMID:8450835` · `PMID:8529820` · `PMID:8667223` · `PMID:8736463` · `PMID:8853213` · `PMID:9127826` · `PMID:9174275` · `PMID:9864262` · `PMID:15377745` · `PMID:21440001` (`PMCID:PMC3179857`) · `PMID:26712075` · `PMID:38214279` · `PMID:21422238` · `PMID:26620151` (`PMCID:PMC4834590`) · `PMID:39300734` (`PMCID:PMC11413051`) · `NCT07142044` · `NCT06438471` · `NCT02006537` · `NCT03318783` · `NCT03486223` · `NCT01762774` · `NCT00847899` · `NCT05575713` · `NCT00654966`.