# Primary Audit Dossier: NEBENTAN (`CHEMBL2107760`) vs. ROCK2 (`CHEMBL2973`)

## Executive Summary & Regimen Classification
- **Verdict / Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable as a `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/geroprotection repurposing agent).
- **Drug Identity:** **Nebentan** (free acid/base, `CHEMBL2107760`, PubChem `CID 9957262`, CAS **`403604-85-3`**, UNII **`IJ670B0H4A`**, InChIKey `LONWRQOYFPYMQD-DTQAZKPQSA-N`) — developed clinically as the monopotassium salt **Nebentan potassium / YM598 / YM-598** (`HE-11`, PubChem `CID 12093171`, CAS **`342005-82-7`**, UNII **`OK6K3MDZ98`**, `C24H20KN5O5S`, MW `529.6 Da`) by Yamanouchi (now Astellas Pharma).
- **Core Audit Conclusion:** Nebentan is **not** a novel orphan kinase scaffold — it is a **2-phenylethenesulfonamide (styrylsulfonamide) analog of bosentan** (`CHEMBL957`, `50.7%` ChEMBL Tanimoto similarity) and a sub-nanomolar **Endothelin-A (`ET_A`, `CHEMBL252`) receptor antagonist (`Ki = 0.697–0.772 nM`)**. Two Phase 2 prostate cancer trials (`NCT00048659`, `NCT00050297`) were **terminated in 2004 with no posted results** and **zero published human PK or safety data**. Direct **ROCK2** inhibition is **completely unvalidated** (0/20,284 ChEMBL records), while **100% of approved `-entan` class peers carry FDA Boxed Warnings** (embryo-fetal toxicity on 4/4 labels; hepatotoxicity + REMS on bosentan), plus male reproductive toxicity, fluid retention, and anemia. Combined with an untested **α,β-unsaturated styrylsulfonamide** structural alert and an insurmountable **`ET_A`-saturation confound** at any hypothetical ROCK2-active free concentration, nebentan fails clinical repurposing criteria. *(Epistemic note: rejection rests on class-wide regulatory safety liabilities, uncharacterized reactive-motif risk, terminated provenance, and target-inversion pharmacology rather than published compound-specific human DILI/hERG failures, which remain undisclosed.)*

---

## 1. Literature Novelty, Structural Docking & Pharmacology Audit

### 1.1 PubMed / EuropePMC / ChEMBL Novelty Check
- Querying `nebentan` directly retrieves only **1** EuropePMC record (`PMID:27965576`), whereas querying its true literature alias `YM598 OR "YM-598" OR nebentan` retrieves **40 EuropePMC / 22 PubMed** records.
- **Direct ROCK2 binding/inhibition novelty:** **0 published studies** report direct ROCK2 binding, kinase inhibition, or kinome selectivity for YM598/nebentan. Across **`20,284` ChEMBL `CHEMBL2973` (ROCK2) activities**, nebentan has **0 entries**; its sole ChEMBL/PubChem quantitative assay is **pH 7.4 aqueous solubility** (`891,300 nM` / `891.3 µM` ≈ `438.1 µg/mL`, AstraZeneca dataset `CHEMBL3301361`, `AID 1159388`). Neither bosentan (`CHEMBL957`) nor clazosentan (`CHEMBL109648`) has recorded ROCK2 activity.
- **Upstream pathway confounding (critical nuance):** Endothelin-1/`ET_A` activates `Gαq/11` and `Gα12/13` → `RhoGEFs` → `RhoA` → `ROCK1/ROCK2` (e.g., Hippo suppression and YAP/TAZ activation via `Gαq/11`–Rho, `PMID:28249901`). Consequently, any phenotypic antifibrotic, vasodilatory, or anti-hypertrophic response observed with YM598 in cells or *in vivo* (`PMID:15288584`, `PMID:15838319`, `PMID:15838346`, `PMID:12206857`) is overwhelmingly explained by **`0.77 nM` `ET_A` blockade upstream of RhoA/ROCK2**, not direct ROCK2 catalysis blockade.

### 1.2 Docking Plausibility vs. Canonical ROCK2 ATP Pocket (`UniProt O75116`)
- All 10 contacted residues verify **100% against human ROCK2 (`O75116`, kinase domain `92–354`)**:
  - **P-loop / G-loop (`98–106`, `IGRGAFGEV`):** `ARG100`, `GLY101`, `ALA102`, `GLY104`, `GLU105`.
  - **β3 wall:** `ALA119` (N-terminal to catalytic `LYS121`).
  - **αC-helix:** `GLU140`.
  - **Hinge region:** `GLU170` (`MEYMP` motif following gatekeeper `MET169`).
  - **DFG-1 / DFG motif:** `ALA231`, `ASP232` (near catalytic proton acceptor `ASP214`).
- Docking scores (`consensus = -9.887`, `conf1 = -9.893`, `conf2 = -9.881 kcal/mol`; `19` contacts, `3` polar; `md_verdict = null`) map naively at 298 K to **`Kd ≈ 56.6 nM`** (`pKd ≈ 7.25`, `LE = 0.282` across 35 heavy atoms). However, rigid/uncalibrated docking commonly over-scores large, flexible, polar-aromatic sulfonamides (`MW 491.5`, `9` rotatable bonds, `4` aromatic rings, `TPSA 134 Å²`, `QED 0.37`), and `max_tanimoto = 0.1744` reflects absence of canonical kinase hinge-binding chemotypes (isoquinoline sulfonamides or indazole/aminopyrimidine hinges).

### 1.3 Primary Pharmacology & Close-Analog SAR (ChEMBL / PubMed)
| Compound / ID | Sim. to Nebentan | Primary Target (`ET_A`, `CHEMBL252`) | `ET_B` (`CHEMBL1785`) / Selectivity | Notes / Ref |
| :--- | :---: | :--- | :--- | :--- |
| **Nebentan / YM598** (`CHEMBL2107760`) | `100%` | Cloned `Ki = 0.697 nM`; native CASMC `Ki = 0.772 nM` | `569 nM` (`816×`, cloned); `143 nM` (`185×`*, SK-Mel-28) | Phase 2 terminated; `PMID:14555186`, `PMID:15363992`, `PMID:15838329` |
| `CHEMBL4590018` (`6-OCH2CH2OH` analog) | `81.7%` | `IC50 = 1.6 nM` (`CHEMBL4566`, ET-1R) | NR | Retains potency; `CHEMBL4425117` (`PMID:27321813`) |
| `CHEMBL4444693` (phenethyl sulfonamide, `6-OCH2CH2OCH3`) | `55.1%` | `IC50 = 3.6 nM` (`CHEMBL4566`) | NR | Saturated linker tolerated (`PMID:11597477`, `PMID:27321813`) |
| `CHEMBL2163695` (phenethyl, `6-OCH2CH2OH`) | `54.3%` | `IC50 = 25.0–25.7 nM` | `1,131 nM` (`44×`) | `CHEMBL2163289` (`PMID:22862294`) |
| `CHEMBL2163699` (methylsulfonamide, `6-O(CH2)2O-pyr`) | `57.8%` | `IC50 = 739 nM` | `1,765 nM` (`2.4×`) | Loss of aryl-vinyl group drops potency (`PMID:22862294`) |
| `CHEMBL4572634` (phenylsulfonamide, `6-OCH2CH2OH`) | `57.6%` | `IC50 = 1,500 nM` | NR | `CHEMBL4425117` (`PMID:27321813`) |
| `CHEMBL2163696` (methylsulfonamide, `6-OCH2CH2OH`) | `57.8%` | `IC50 = 4,534 nM` | `9,506 nM` (`2.1×`) | `CHEMBL2163289` (`PMID:22862294`) |
| **Bosentan** (`CHEMBL957`, *parent lead*) | `50.7%` | `Ki = 4.75–6.5 nM` | `40.9–340 nM` (`8.6–52×`) | Approved PAH; `PMID:15363992`; BSEP `IC50 22–38 µM` |
| **Avosentan** (`CHEMBL3989834`) | `50.0%` | Selective `ET_A` | — | Structurally parallel `-entan` class peer |
| **Clazosentan** (`CHEMBL109648`) | `<40%` | `Ki = 0.13 nM` | `130–175 nM` (`1,000–1,346×`) | IV aSAH vasospasm (`PMID:33613288`) |
| **Belumosudil** (`CHEMBL2005186`, *ROCK2 ref*) | — | *ROCK2:* `Ki = 100–105 nM`, `IC50 = 60–105 nM` | — | FDA-approved cGVHD (`PMID:35135839`) |
| **Fasudil** (`CHEMBL38380`, *ROCK2 ref*) | — | *ROCK2:* `IC50 = 400–1,900 nM` | — | Approved IV SAH; oral Phase I (`PMID:38416402`) |

*\*Discrepancy noted transparently: `PMID:15363992` reports selectivity ratio `185` (`143/0.772`), whereas `PMID:15838329` reports the same `Ki` values with a stated ratio of `222`.*  
**Discovery SAR insight (`PMID:11383615`, `PMID:11597477`, `PMID:11767080`):** Replacing bosentan's `t`-butylbenzenesulfonamide with `(E)-2-phenylethenesulfonamide` and shortening `6-(2-hydroxyethoxy)` to `6-methoxy` produced YM598 (`6e` in `PMID:11597477`), boosting both `ET_A` selectivity and oral rat potency (≥30× bosentan *in vivo*, `PMID:14555186`).

---

## 2. Physicochemical Properties, Oral PK & Free-Concentration Math

### 2.1 Quantitative PK & Benchmark Table
| Parameter | **Nebentan / YM598** (Measured) | **Bosentan** (`TRACLEER` FDA) | **Atrasentan** (`VANRAFIA` FDA) | **Macitentan** (`OPSUMIT` FDA) | **Ambrisentan** (`LETAIRIS` FDA) | **Belumosudil** (`REZUROCK` FDA, ROCK2) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **MW / LogP / TPSA** | `491.5` (`K+ 529.6`) / `XLogP 3.3` (`ALogP 4.16`) / `134 Å²` (`125.4` ChEMBL) | `551.6` / `ALogP 4.20` / `145.7 Å²` | NR (proprietary) | NR (10 mg QD) | NR (5–10 mg QD) | `452.5` / `ALogP 4.82` / `104.8 Å²` |
| **Aq. Solubility (pH 7.4)** | **`891.3 µM`** (`438.1 µg/mL`, `AID 1159388`) | Lower/weak acid | — | — | — | — |
| **Oral Regimen** | Phase 2 terminated (2004); **dose ND** | `62.5→125 mg BID` | `0.75 mg QD` | `10 mg QD` | `5–10 mg QD` | `200 mg QD` |
| **Oral `%F` / Rat PD** | **Human `%F`: ND**. Rat `DR2 = 0.77 mg/kg p.o.` vs `0.53 mg/kg i.v.` (>6.5 h) | **`~50%`** (food-indep.) | ND (food-indep.) | ND (food-indep.) | ND (food-indep.) | **`64%`** (food ↑2× AUC) |
| **`Tmax` / `t1/2`** | **Human: ND** | `3–5 h` / `~5 h` | `0.5 h` / `24–41 h` (eff.) | `~8 h` / `16 h` (`48 h` met.) | `~2 h` / `15 h` (`9 h` eff.) | `1.3–2.5 h` / `19 h` |
| **Plasma Protein Binding (`fu`)** | **Human: ND** (class proxy `>98–99%`) | **`>98%`** (`fu < 0.02`) | **`>99%`** (`fu < 0.01`) | **`>99%`** (`fu < 0.01`) | **`99%`** (`fu = 0.01`) | **`99.9%` HSA / `98.6%` AGP** |
| **Human `Cmax` / `Cmax,u`** | **Human: ND** | Not stated in FDA snippet | Not stated in FDA snippet | Not stated in FDA snippet | Not stated in FDA snippet | **`2,390 ng/mL` (`5.28 µM`)**; `Cmax,u = 5.3 nM` (HSA) / `73.9 nM` (AGP) |
| **Metabolism / Excretion** | **Human: ND** (acidic NH likely pKa ~5–6) | CYP2C9/3A + inducer (50–65% ↓ss); biliary, `<3%` urine | ~50% CYP3A, ~50% UGTs; `86%` fecal, `<4%` renal | CYP3A4 (minor 2C8/9/19); `50%` urine (0% parent), `24%` fecal | CYP3A/2C19 + UGT1A9/2B7/1A3; non-renal | CYP3A (minor 2C8/2D6/UGT1A9); `85%` fecal, `<5%` urine |
| **BBB / CNS Penetration** | **Low predicted** (`TPSA 134 Å²`, anion at pH 7.4, `RTB 9`) | Minimal intact BBB; TBI-only efficacy (`PMID:32561219`) | Low | Low | Low | Low/peripheral cGVHD |

*`ND` = Not disclosed in public registries/literature. Note ChEMBL flags `oral: false` only due to uncurated clinical metadata; nebentan is demonstrably **orally active in rats** (`PMID:14555186`, `PMID:15363992`) with high pH 7.4 solubility owing to sulfonamide ionization (monopotassium salt).*

### 2.2 Explicit Free-Concentration (`Cmax,u` vs. `Ki` / `IC50`) Feasibility Math
Because human `Cmax` and `fu` for YM598 are unpublished, we calculate the **required total human plasma `Cmax`** across clinically realistic ERA plasma protein binding (`fu = 0.005–0.02`, MW `491.53 Da`) to achieve `Cmax,u = Ki` or `IC50`:

| Target Potency Scenario | `fu = 0.02` (`98%` bound) | `fu = 0.01` (`99%` bound) | `fu = 0.005` (`99.5%` bound) | Implied `ET_A` Occupancy (`Ki = 0.772 nM`) |
| :--- | :---: | :---: | :---: | :---: |
| **`ET_A` primary (`0.772 nM`)** | `38.6 nM` (`19 ng/mL`) | `77.2 nM` (`38 ng/mL`) | `154 nM` (`76 ng/mL`) | `50%` (at `Cmax,u = Ki`) |
| **ROCK2 `10 nM`** *(optimistic)* | `500 nM` (`246 ng/mL`) | `1,000 nM` (`492 ng/mL`) | `2,000 nM` (`983 ng/mL`) | **`92.8%`** |
| **ROCK2 `50 nM`** *(~docking naive `Kd`)* | `2.50 µM` (`1,229 ng/mL`) | `5.00 µM` (`2,458 ng/mL`) | `10.0 µM` (`4,915 ng/mL`) | **`98.5%`** |
| **ROCK2 `100 nM`** *(belumosudil eq.)* | `5.00 µM` (`2,458 ng/mL`) | `10.0 µM` (`4,915 ng/mL`) | `20.0 µM` (`9,831 ng/mL`) | **`99.2%`** |
| **ROCK2 `1,000 nM`** *(plausible unvalidated hit)* | `50.0 µM` (`24.6 µg/mL`) | `100 µM` (`49.2 µg/mL`) | `200 µM` (`98.3 µg/mL`) | **`99.9%`** |

**Critical Takeaway:** Even compared with FDA-approved **belumosudil** (`Cmax,ss = 5.28 µM`, `Cmax,u = 5.3–73.9 nM`), any plasma concentration capable of engaging a hypothetical `50–1,000 nM` ROCK2 off-target imposes **`98.5–99.9%` `ET_A` blockade** — causing severe class-mediated vasodilation, fluid retention, anemia, and hepatic transporter overload before meaningful direct ROCK2 engagement could occur.

### 2.3 Delivery Assessment
- Oral dissolution is **not** a bottleneck (`891.3 µM` at pH 7.4; monopotassium salt `YM598` already achieved `DR2 0.77 mg/kg p.o.` in rats). Liposomal/phytosomal/sublingual reformulation does **not** fix the fundamental liability (systemic `ET_A` over-blockade, class toxicity, and uncharacterized styrylsulfonamide reactivity). First-pass gut/liver metabolism (UGT/CYP) remains unmeasured in humans, and CNS/BBB delivery would be poor (`TPSA 134 Å²`, anionic state).

---

## 3. Clinical Development, Safety & Liability Assessment

| Safety / Regulatory Domain | **Nebentan / YM598** Evidence | Class Benchmark (FDA Labels / ChEMBL / PubMed) | Risk Level |
| :--- | :--- | :--- | :---: |
| **Clinical Status** | `NCT00050297` (rising PSA, `2004-02`) & `NCT00048659` (mCRPC pain, `2004-06`): **both Phase 2 TERMINATED** (`whyStopped: null`, `hasResults: false`, Astellas). | ERA oncology programs failed to show substantiated clinical benefit (`PMID:38785410`). | **HIGH** |
| **Embryo-Fetal Toxicity / Teratogenicity** | Unpublished in nebentan; ChEMBL `black_box_warning = 0` reflects unapproved status. | **FDA BOXED WARNING + Pregnancy Contraindication on 4/4 approved ERAs** (`TRACLEER`, `LETAIRIS`, `OPSUMIT`, `VANRAFIA`). | **CRITICAL** |
| **Hepatotoxicity / DILI / BSEP** | **No human LFT or BSEP `IC50` published.** | **Bosentan (`50.7%` sim.):** FDA Boxed Warning + REMS; ALT/AST `>3×ULN` in **`11%`** (vs `2%` pbo), `>8×ULN` in `2%` (`125 mg BID`)–`7%` (`250 mg BID`), bilirubin `≥3×ULN` `0.3%`; BSEP **`IC50 22–38 µM`** (`AC50 18 µM`, `CHEMBL6020`), `78%` BSEP drop (`PMID:11309550`, `PMID:20628435`). **Sitaxsentan:** **withdrawn 2010** for fatal idiosyncratic acute liver failure (`PMID:22079088`, `PMID:22332138`). | **HIGH–CRITICAL** |
| **Structural Alert (Styrylsulfonamide)** | Unique **`(E)-2-phenylethenesulfonamide`** (`α,β`-unsaturated sulfonyl motif, `PMID:35955599`); **untested** for GSH trapping/covalent adducts. | *Nuance:* deprotonation of acidic NH at pH 7.4 (sulfonamidate anion) likely attenuates β-carbon electrophilicity vs neutral vinyl sulfones/amides, but reactive metabolite risk remains unretired. No approved drug carries this motif. | **MODERATE–HIGH** |
| **Male Reproductive Toxicity** | Unpublished in nebentan. | **Decreased sperm counts / testicular tubular atrophy warning on 4/4 FDA ERA labels** (macitentan: rat atrophy at `4×` human AUC). | **HIGH** |
| **Cardiovascular / Fluid / Heme** | Rat BP additive with nifedipine (`PMID:15135329`); no human edema/Hb data. | **Fluid retention / peripheral edema, PVOD pulmonary edema, anemia (Hb/Hct drop)** on all 4 approved ERA labels. | **HIGH** |
| **hERG / QT / Cytotoxicity** | **Not measured / not published.** | Bosentan `hERG AC50 > 30 µM` (`CHEMBL957`). No cytotoxicity flagged in mouse gastric metastasis model (`0.5–10 mg/kg`, `PMID:17577623`). | **UNKNOWN** |
| **CYP / Transporter DDI** | **Not measured in humans.** | Bosentan: CYP2C9/3A inducer & auto-inducer; **contraindicated w/ cyclosporine A & glyburide**. Atrasentan: `4.3×` `Cmax` w/ cyclosporine (OATP1B1/1B3). | **HIGH (class)** |
| **Carcinogenicity / Mutagenicity** | Not published for nebentan. | Bosentan: male mouse liver tumors (`8×` MRHD), rat brain astrocytomas (`16×` MRHD), genotox negative. Macitentan & atrasentan: non-genotoxic; atrasentan benign uterine polyps (`24×` AUC). | **MODERATE** |

---

## 4. Access, Vendors & Strategic Recommendation
- **Identifiers & Market Status:** Free acid/base **CAS `403604-85-3`** (`CID 9957262`, UNII `IJ670B0H4A`); potassium salt **CAS `342005-82-7`** (`CID 12093171`, UNII `OK6K3MDZ98`). **NOT FDA/EMA approved, NOT a cheap generic, NOT OTC.** Available exclusively as **specialty research-grade chemical** (PubChem catalog synonyms: MedChemExpress `HY-106994` / `HY-106994A`, ChemScene `CS-0027078` / `CS-0027080`, TargetMol `T36007` / `T36008`).
- **Actionable Recommendation:** **Reject NEBENTAN (`CHEMBL2107760`) for aging/geroprotection repurposing (`REJECTED_CLINICAL_SAFETY`).** Do **not** advance to costly Tier 2 MD simulations or translational preclinical work unless strictly framed as a low-cost academic curiosity assay (biochemical ROCK2 `IC50` screen `10 nM–10 µM` ± GSH trapping/BSEP assay). For genuine **ROCK2-targeted aging research**, prioritize validated, `ET_A`-sparing clinical scaffolds (**belumosudil** `CHEMBL2005186`, **fasudil** `CHEMBL38380`, **ripasudil** `CHEMBL3426621`, or **Y-27632** `CHEMBL559147`).

---

## Key Verified References
- `PMID:11383615`, `PMID:11597477`, `PMID:11767080` (Harada et al. 2001 — ethenesulfonamide / YM598 discovery & SAR)
- `PMID:14555186`, `PMID:15363992`, `PMID:15838329` (Yuyama/Sudoh 2003–2004 — YM598 `ET_A`/`ET_B` `Ki` & rat oral PD)
- `PMID:15288584`, `PMID:15838319`, `PMID:15838346`, `PMID:12206857`, `PMID:15135329`, `PMID:17577623`, `PMID:18078923` (YM598 preclinical models)
- `PMID:27321813` (`CHEMBL4425117`), `PMID:22862294` (`CHEMBL2163289`) (Bosentan/macitentan analog SAR)
- `PMID:11309550` (Fattinger 2001 — bosentan BSEP inhibition), `PMID:20628435` (2010 — ERA hepatobiliary transporters), `PMID:22079088`, `PMID:22332138` (sitaxsentan liver injury/withdrawal)
- `PMID:28249901` (`ET_A`/Rho/YAP crosstalk), `PMID:38785410` (ERA oncology failure review), `PMID:35135839` (belumosudil FDA approval), `PMID:38416402` (SAFE-ROCK oral fasudil), `PMID:32561219` (bosentan/ambrisentan BBB), `PMID:35955599` (α,β-unsaturated sulfonyl motifs), `PMID:27965576` (`nebentan` mention)
- ClinicalTrials.gov: `NCT00048659`, `NCT00050297`; ChEMBL: `CHEMBL2107760`, `CHEMBL2973`, `CHEMBL252`, `CHEMBL1785`, `CHEMBL957`, `CHEMBL6020`, `CHEMBL3301361`, `CHEMBL2005186`; UniProt: `O75116`; OpenFDA labels: `TRACLEER`, `LETAIRIS`, `OPSUMIT`, `VANRAFIA`, `REZUROCK`.