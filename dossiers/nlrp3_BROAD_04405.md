# OpenAgingLab Tier 1 Primary Audit — Toceranib (`nlrp3_BROAD_04405`)

**Overall Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for chronic daily or intermittent pulse human geroprotective dosing)  
**Target:** Human NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`, 1,036 aa)  
**Candidate:** Toceranib (`SU11654`, `PHA-291639`, `CHEMBL13608`; marketed as phosphate salt **Palladia**, `CHEMBL2103833`)  
**Docking Summary:** Consensus `-9.274 kcal/mol` (`conf1`: `-9.651`, `conf2`: `-8.897`), `max_tanimoto = 0.1818`, `QED = 0.68`, `13` contacts / `3` polar, `md_verdict = null`

---

## 1. Executive Summary

Although docking predicts strong apparent binding of toceranib to the NLRP3 NACHT/WHD pocket (`-9.274 kcal/mol`; naive `Kd` = `159.3 nM` at 298.15 K / `291.8 nM` at 310.15 K) with low fingerprint similarity to known NLRP3 ligands (`max_tanimoto = 0.1818`), **toceranib is strictly rejected on clinical safety, regulatory status, selectivity, and free-exposure grounds**:

1. **Veterinary-only oncology drug misclassified as human-launched:** The BroadHub `"Launched"` annotation reflects veterinary approval (canine mast cell tumors, *Palladia*), **not** human FDA/EMA approval. In ChEMBL, `CHEMBL13608` carries `veterinary: 1`, `first_approval: null`, `max_phase: 2.0` (and phosphate salt `CHEMBL2103833`, `max_phase: -1.0`). The pre-fetched ClinicalTrials.gov hit **`NCT04995276`** (*"PostmenopausAL heaLth And DIseAse (PALLADIA) Study"*) is a **false-positive acronym match**—an observational menopause study with zero drug intervention. Zero human interventional trials of toceranib or `SU11654` exist on ClinicalTrials.gov.
2. **Severe RTK class toxicity (close structural analog of sunitinib):** Closing the `N,N`-diethylamino group of **sunitinib** (`CHEMBL535`, *Sutent*) into a pyrrolidine ring yields toceranib on an identical 5-fluoro-indolin-2-one / 2,4-dimethyl-1H-pyrrole scaffold. Sunitinib carries an **FDA Boxed Warning for severe/fatal hepatotoxicity**, hERG blockade (`IC50 = 251.2 nM` manual patch clamp), QT prolongation/Torsade de Pointes, heart failure, thrombotic microangiopathy, proteinuria, rodent carcinogenicity, and embryo-fetal teratogenicity. Toceranib independently shows dose-limiting GI, myelosuppressive, hepatic, renal, hypertensive, and myocardial strain toxicities in dogs and cats (`1,290` OpenFDA veterinary adverse-event reports).
3. **Unfavorable free-exposure & ~292× off-target selectivity inversion:** Toceranib exhibits potent human **PDGFRβ** (`IC50 = 1.0 nM`) and **VEGFR2** (`IC50 = 60.0 nM`) inhibition (`PMID:12646019`). At oncology-tolerated canine oral doses (`2.4–3.25 mg/kg`), unbound exposure is only **`Cmax,u = 12.5–27.8 nM`** (`Cmax,u / Kd_naive(310 K) = 0.043–0.095`), which already saturates PDGFRβ (`12.5–27.8× IC50`) while failing to engage the predicted NLRP3 affinity (`<10%` of naive `Kd`).
4. **Analog mechanistic contradiction:** No experimental toceranib–NLRP3 studies exist. Crucially, its close analog **sunitinib** *activates/upregulates* NLRP3 inflammasome signaling and pyroptosis in renal, cardiomyocyte, and leukemia toxicity models (`PMID:40059817`, `PMID:34178667`, `PMID:37846671`).

---

## 2. Chemical Identity & Physicochemical Profile

| Property | Toceranib (Freebase) | Toceranib Phosphate (Salt) | Sunitinib (Human Comparator) |
| :--- | :--- | :--- | :--- |
| ChEMBL ID | `CHEMBL13608` | `CHEMBL2103833` | `CHEMBL535` (malate: `CHEMBL1567`) |
| CAS Number | `356068-94-5` | `874819-74-6` | — *(not queried separately)* |
| PubChem CID *(via Wikidata)* | `5329106` (`Q76304061`) | `16034840` (`Q27253845`) | — |
| FDA UNII *(via Wikidata)* | `59L7Y0530C` | `24F9PF7J3R` | — |
| InChIKey | `SRSGVKWWVXWSJT-ATVHPVEESA-N` | `AOORBROPMMRREB-HBPAQXCTSA-N` | — |
| Formula / MW (g/mol) | `C22H25FN4O2` / `396.47` | `C22H28FN4O6P` / `494.46` | `C22H27FN4O2` / `398.48` |
| ALogP / PSA / QED *(ChEMBL)* | `3.09` / `77.23 Å²` / `0.68` | `3.09` / `77.23 Å²` / `0.68` | — |
| HBD / HBA / RotB / Ro5 | `3` / `3` / `5` / `0` violations | — | — |
| Aqueous Solubility (`CHEMBL1136732`) | `3,319 µg/mL` (pH 2); `9.0 µg/mL` (pH 6) | Salt improves gastric dissolution | — |
| Human Approval / Vet Status | Not human-approved; `veterinary = 1` | Approved veterinary (Palladia, 2009) | Human FDA approved (2006), **BBW = 1** |

*Structural relationship:* Both toceranib and sunitinib share the `(Z)-5-((5-fluoro-2-oxoindolin-3-ylidene)methyl)-2,4-dimethyl-1H-pyrrole-3-carboxamide` core (`PMID:12646019`); toceranib bears a `2-(pyrrolidin-1-yl)ethyl` amide while sunitinib bears a `2-(diethylamino)ethyl` amide. Reference NLRP3 inhibitor **MCC950 / CRID3** (`CHEMBL4288808`) is a structurally unrelated diarylsulfonylurea.

---

## 3. Target Novelty, Literature Audit & Structural Assessment

- **Direct Toceranib–NLRP3 Novelty:** Pre-fetched PubMed returned `0` hits. EuropePMC full-text/abstract queries for `("toceranib" OR "SU11654" OR "Palladia") AND ("NLRP3" OR "inflammasome" OR "pyroptosis")` returned `13` broad hits (`3` matching `toceranib AND NLRP3`), comprising two ACVIM Forum abstract compilations and a comparative oncology review on hypoxia/PGE2 in oral squamous cell carcinoma (`PMID:34094895`, DOI `10.3389/fonc.2021.539361`). **Zero experimental papers** demonstrate direct NLRP3 binding, ATPase inhibition, or inflammasome suppression by toceranib. ChEMBL lists `0` bioactivities against `CHEMBL1741208` for both `CHEMBL13608` and `CHEMBL2103833`.
- **Analog Sunitinib–NLRP3 Paradox:** Direct literature on sunitinib (`4` titled EuropePMC hits; `0` ChEMBL `CHEMBL1741208` records) reveals a **conflicting, largely pro-inflammasome toxicity signature**:
  - **Pro-NLRP3 / pyroptotic toxicity (`PMID:40059817`, 2025):** Oral sunitinib (`25 mg/kg` 3×/week, 4 wk) in rats induced nephrotoxicity with **increased** renal NLRP3, IL-1β, cleaved caspase-3, and fibrosis (reversed by secukinumab or dapagliflozin).
  - **Cardiomyocyte / RCC NLRP3 activation (`PMID:34178667`, 2021):** Plasma-relevant sunitinib triggered oxidative stress, IL-1β, and NLRP3–MyD88–NF-κB signaling in AC-16/H9C2 cardiomyocytes and RCC lines, mitigated by polydatin.
  - **Pyroptosis induction (`PMID:37846671`, 2023):** Sunitinib (`IC50 = 3.96 ± 0.14 µg/mL`, 48 h) upregulated `NLRP3`, `CASP1`, `GSDMD`, and `IL1B` in K562/ADR cells; only caspase-1 inhibitor VX-765 rescued viability.
  - **Context-dependent indirect suppression (`PMID:40728674`, 2025):** *Low-dose* oral sunitinib reduced cytokine levels, mortality, and NLRP3 pathway transcripts in a rat CLP sepsis model, whereas *high-dose* sunitinib lost this effect. No direct NLRP3 binding (`Kd`, `IC50`, SPR, CETSA) was demonstrated.
- **Docked Binding-Site Audit:** All 10 reported contact residues map accurately to human NLRP3 (`Q96P20`): `ALA227`, `ALA228`, `PRO352`, `MET408`, `PHE410`, and `ILE411` sit within the **NACHT domain (aa 220–536)**, and `PHE575`, `ARG578`, `GLU629`, `ASP662` sit in the adjacent C-terminal helical region forming the canonical **CRID3/MCC950 allosteric pocket** (cryo-EM PDB `7PZC`, 3.9 Å; `PMID:35254907`, `PMID:36669831`). While the docked pocket is biologically valid, an amphiphilic kinase-hinge indolinone lacking the acidic sulfonylurea pharmacophore of MCC950 requires MD and biophysical validation (currently `md_verdict = null`).

---

## 4. ChEMBL Pharmacology & Off-Target Potency Matrix

| Compound | Target (Organism) | ChEMBL Target | Assay / Metric | Potency | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Toceranib | **PDGFRβ** (*H. sapiens*) | `CHEMBL1913` | Biochemical `IC50` | **`1.0 nM`** (`pChEMBL 9.00`) | `CHEMBL1136732` (`PMID:12646019`) |
| Toceranib | VEGFR (3T3 cells) | `CHEMBL612545` | Cellular `IC50` | `50.0 nM` (`pChEMBL 7.30`) | `CHEMBL1136732` |
| Toceranib | **VEGFR2** (*H. sapiens*) | `CHEMBL279` | Biochemical `IC50` | **`60.0 nM`** (`pChEMBL 7.22`) | `CHEMBL1136732` |
| Toceranib | PDGFR (3T3 proliferation) | `CHEMBL2096980` | Cellular `IC50` / BrdU | `100 nM` / `<70 nM` | `CHEMBL1136732` |
| Toceranib | TLK2 (*H. sapiens*) | `CHEMBL5404` | Biochemical `IC50` | `2,500 nM` (`pChEMBL 5.60`) | `CHEMBL5500357` |
| Toceranib | FGFR1 (*H. sapiens*) | `CHEMBL3650` | Biochemical `IC50` | `3,900 nM` (`pChEMBL 5.41`) | `CHEMBL1136732` |
| Toceranib | EGFR (*H. sapiens*) | `CHEMBL203` | Biochemical `IC50` | `>20,000 nM` | `CHEMBL1136732` |
| Toceranib | FAP (*H. sapiens*) | `CHEMBL4683` | % inhib. at 2 µM | `<50%` | `CHEMBL6087393` |
| Toceranib | Cytotoxicity (ADMET) | `CHEMBL612558` | In vitro `LD50` | `49.0 µM` | `CHEMBL1136732` |
| Toceranib phos. | HDAC6 (*H. sapiens*) | `CHEMBL1865` | % inhibition | `-46.2%` to `3.0%` | `CHEMBL4808148` |
| Sunitinib *(comp.)* | PDGFRβ (*H. sapiens*) | `CHEMBL1913` | `IC50` / `Kd` | `2.0 nM` / `0.075–0.21 nM` | `CHEMBL1136732` / `CHEMBL1150977` |
| Sunitinib *(comp.)* | KIT (*H. sapiens*) | `CHEMBL1936` | `Kd` | `0.37–0.71 nM` | `CHEMBL1144455` / `CHEMBL1150977` |
| Sunitinib *(comp.)* | **hERG / KCNH2** (*H. sapiens*) | `CHEMBL240` | Patch-clamp `IC50` | **`251.2 nM`** *(range 251–10,000 nM)* | `CHEMBL3430320`, `CHEMBL3286339`, `CHEMBL4007390` |

*Additional veterinary mechanisms (`CHEMBL2103833`):* Direct inhibitor of canine RTK (`CHEMBL5303561`), PDGFRβ (`CHEMBL5303562`), and KIT (`CHEMBL5303563`); literature also reports FLT3 inhibition (`PMID:12855656`).

---

## 5. Pharmacokinetics, Metabolism & Free-Concentration Math

No human PK data exist for toceranib; quantitative canine PK (`PMID:20444041`, `PMID:20444040`, `PMID:24079884`) is tabulated alongside **human sunitinib** (OpenFDA *Sutent* label, §12.3) as a matched-scaffold translational anchor.

| PK / ADME Parameter | Toceranib — Canine (`Palladia`) | Sunitinib — Human (`Sutent`, comparator) |
| :--- | :--- | :--- |
| Regimen | `3.25 mg/kg` PO q48h (label); `2.4–2.9 mg/kg` EOD (`PMID:24079884`) | `50 mg` PO QD (4 wk on / 2 wk off, RCC/GIST) |
| Oral Bioavailability (`%F`) | **`76.9%`** (no fed/fasted difference; `PMID:20444041`) | Well absorbed orally; no clinically significant food effect |
| `Tmax` / Terminal `t1/2` | `5.3–9.3 h` / `31 h` PO (`17.7 h` IV) | `6–12 h` / `40–60 h` parent (`80–110 h` active metabolite) |
| Clearance / `Vd` | `CL = 1.45 L/kg/h`; `Vd = 29.7 L/kg` (IV 1 mg/kg) | `CL/F = 34–62 L/h`; `Vd/F = 2,230 L` |
| Plasma Protein Binding (`fu`) | **`90.8%–92.8%`** (`fu = 0.072–0.092`; `PMID:20444040`) | `95%` parent (`fu = 0.05`); `90%` metabolite (`fu = 0.10`) |
| Total `Cmax` / Steady-State | `68.6–112 ng/mL` (single 3.25 mg/kg); `100–120 ng/mL` (EOD `C6–8h`) | `63–101 ng/mL` Day 14 combined (parent + metabolite) |
| **Total Molar Conc.** | **`173.0–282.5 nM`** (single); **`252.2–302.7 nM`** (EOD) | **`158.1–253.5 nM`** (combined) |
| **Unbound `Cmax,u`** | **`12.5–26.0 nM`** (single); **`18.2–27.8 nM`** (EOD) | **`7.9–12.7 nM`** *(parent `fu = 0.05`)* |
| Primary Metabolism | Microsomes/hepatocytes: **single alicyclic *N*-oxide** (`PMID:20444040`); **no primary glucuronidation/sulfation** | **CYP3A4** → active *N*-desethyl metabolite (23–37% of AUC) |
| Excretion / Enterohepatic | **`92%` fecal, `7%` urinary**; enterohepatic recirculation suspected; highest Day-7 tissue levels in bile & liver | `61%` fecal, `16%` urinary |
| CYP DDI Risk | Not directly quantified in human microsomes (data gap) | Strong CYP3A4 inhibitor (ketoconazole): `+49% Cmax`, `+51% AUC`; rifampin: `-46% AUC`; does not inhibit CYP1A2/2D6/3A4 in vitro |
| CNS / BBB Penetration | Direct CSF/brain `Kp,uu` **not reported**; reversible paroxysmal motor/dystonic events reported (`PMID:43093972`) | Reversible posterior leukoencephalopathy syndrome (RPLS) labeled |

### Free-Concentration vs. Affinity Math (Exact Conversions)
Using `R = 0.0019872 kcal/(mol·K)` and `MW = 396.47 g/mol`:
- Naive docking `Kd` from `ΔG = -9.274 kcal/mol`: **`159.3 nM` (298.15 K)** / **`291.8 nM` (310.15 K)** (`conf1`: `158.3 nM`; `conf2`: `538.0 nM` at 310.15 K).
- Canine `Cmax,u / Kd_naive(310 K)`: **`12.5–26.0 / 291.8 = 0.043–0.089`** (single `3.25 mg/kg`) and **`18.2–27.8 / 291.8 = 0.062–0.095`** (EOD `2.4–2.9 mg/kg`).
- Human sunitinib comparator `Cmax,u / Kd_naive(310 K)`: **`7.9–12.7 / 291.8 = 0.027–0.044`**.
- **Off-target occupancy at same exposure:** Canine toceranib `Cmax,u` equals **`12.5–27.8×` PDGFRβ `IC50` (`1.0 nM`)** and **`0.21–0.46×` VEGFR2 `IC50` (`60 nM`)** (and exceeds the `40 ng/mL` = `100.9 nM` total / `7.3–9.3 nM` unbound RTK PD threshold in `PMID:24079884`).
- **Delivery note:** Oral `%F` is already high (`76.9%`), with interpatient variability of `29%` (`Cmax`) and `61%` (`Cmin`) (`PMID:40218418`). Lipid/phytosome/sublingual formulations **would not rescue** this candidate because failure stems from toxicity and ~292× PDGFRβ selectivity inversion, not absorption.

---

## 6. Clinical Safety & Toxicology Matrix

| Domain | Toceranib (Direct Veterinary Data) | Sunitinib (Human FDA Label — Class Risk) |
| :--- | :--- | :--- |
| **Hepatotoxicity / DILI** | OpenFDA Vet (`1,290` reports): **elevated SAP (`84`), elevated ALT (`76`)**; cat cohort: ALT↑ `7.2%` (`PMID:27041701`); highest 7-day tissue residue in bile & liver | **FDA BOXED WARNING**: severe/fatal hepatotoxicity; liver failure `<1%` in pooled trials |
| **hERG / QT / Cardiotoxicity** | No direct hERG assay found; prospective canine echo (`PMID:40375566`, `n=26`): **SBP↑ at 2 wk (`p=0.009`), prostacyclin↓, LV global longitudinal strain↓ at 5 mo (`p=0.048`)** | hERG **`IC50 = 251.2 nM`** (worst-case human margin **`19.8×` `Cmax,u`**; Redfern risk threshold `<30×`); **dose-dependent QT prolongation & Torsade de Pointes** (`<0.1%`); MI/heart failure/LVEF↓ |
| **Hematologic / GI** | Top OpenFDA Vet events: **diarrhea (`232`), vomiting (`215`), anorexia (`175`), anemia (`115`), neutropenia (`106`), leukopenia (`86`), thrombocytopenia (`46`)**; cats: thrombocytopenia `16.3%`, neutropenia `9.1%`, GI `21.8%` (`PMID:27041701`); dogs on chlorambucil combo: GI `39.5%` (`PMID:39682385`) | Myelosuppression, severe diarrhea, mucositis, GI perforation & fatal hemorrhage |
| **Renal / Vascular** | OpenFDA Vet: **BUN↑ (`48`)**; canine proteinuria in `12/49` (`24.5%`) non-proteinuric dogs (`PMID:29910474`); reversible **nephrotic syndrome** (`PMID:33827545`); feline azotemia `14.5%` (`PMID:27041701`, low incidence in `PMID:39287178`) | Hypertension, thrombotic microangiopathy (TMA), proteinuria/renal failure |
| **Carcinogenicity / Mutagenicity** | Not tested in human regulatory packages (data gap) | **Positive in 2 rodent species:** duodenal carcinoma at `1 mg/kg/day` (~`0.9×` human AUC) in 2-yr rats; gastroduodenal carcinoma/hemangiosarcoma in `rasH2` mice (`≥25 mg/kg/day`). Ames/lymphocyte assays negative |
| **Reproductive / Teratogenicity** | Veterinary cytotoxic handling precaution; no human pregnancy data | **Embryo-fetal toxicity**: teratogenic/embryolethal in rats (`5.5×` AUC) & rabbits (`0.3×` AUC) |
| **Other Serious Class Risks** | Death by euthanasia (`112`) / death (`68`) in oncology AE reports; reversible paroxysmal motor events (`PMID:43093972`) | Thyroid dysfunction, hypoglycemia (`2–10%`), SJS/TEN/necrotizing fasciitis, ONJ, impaired wound healing, RPLS |

---

## 7. Regimen Fit, Commercial Access & Data Gaps

- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`**. Neither chronic daily nor intermittent pulse dosing is acceptable for non-oncology/aging NLRP3 modulation: even EOD oncology regimens induce systemic anti-angiogenic, bone marrow, GI, renal, and cardiovascular liabilities while delivering `<10%` of predicted NLRP3 `Kd`.
- **Commercial / OTC / Lab Access:** Toceranib phosphate (**Palladia**, Zoetis; `CAS 874819-74-6`) is a **prescription-only veterinary oncology drug**—not OTC, not FDA/EMA-approved for humans, and not an inexpensive human generic. Freebase (`CAS 356068-94-5`, `CHEMBL13608`) and phosphate salt are available solely as controlled/research biochemical reagents for non-human lab work (note: PubChem PUG-REST returned HTTP `429` during lookup; CAS/CID/UNII cross-verified via Wikidata).
- **Key Remaining Data Gaps:** Direct human PK, direct toceranib hERG patch-clamp `IC50`, human CYP3A4/P-gp phenotyping, CNS/CSF `Kp,uu`, 2-year carcinogenicity, and experimental NLRP3 binding/MD (`md_verdict: null`) have not been published for toceranib itself. Given the devastating class safety profile shared with sunitinib and the 292-fold PDGFRβ selectivity gap, **no follow-up experimental validation or repurposing is recommended**.

*Primary Sources: ChEMBL (`CHEMBL13608`, `CHEMBL2103833`, `CHEMBL535`, `CHEMBL1741208`, `CHEMBL1136732`), Wikidata (`Q76304061`, `Q27253845`), UniProt (`Q96P20`), RCSB PDB (`7PZC`), OpenFDA human sunitinib label & veterinary adverse-event API (`1,290` reports, updated 2026-10-05), ClinicalTrials.gov (`NCT04995276`), EuropePMC (`PMID:12646019`, `12855656`, `19470739`, `20444040`, `20444041`, `24079884`, `25686105`, `27041701`, `29910474`, `33827545`, `34094895`, `34178667`, `35254907`, `36669831`, `37846671`, `39287178`, `39682385`, `40059817`, `40218418`, `40375566`, `40728674`, `43093972`). Note: PubChem REST returned HTTP 429 and the legacy EMA Palladia PDF URL returned a 1-page Veterinary Medicines portal redirect.*