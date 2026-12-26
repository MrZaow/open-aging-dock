# Primary Scientific Audit — Lufenuron (`BROAD_02581`) × NLRP3 (`CHEMBL1741208`)

## Executive Summary & Verdict

| Field | Verified Value |
| :--- | :--- |
| **Verdict** | **`REJECTED_CLINICAL_SAFETY`** |
| **Regimen Classification** | **`REJECTED_CLINICAL_SAFETY`** *(neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY`)* |
| **Compound / Aliases** | Lufenuron (`BROAD_02581`, `CHEMBL1364906`, PubChem CID `71777`, DrugBank `DB11424`, UNII `1R754M4918`) |
| **CAS / InChIKey** | **`103055-07-8`** / `PWPJGUXAGUPAHP-UHFFFAOYSA-N` |
| **Regulatory Status** | **Veterinary parasiticide & agricultural insecticide only** — **NOT approved for human use** (0 openFDA human labels; 0 ClinicalTrials.gov studies; EU pesticide approval expired per `PMID:32831948`) |
| **Target** | NLRP3 (`CHEMBL1741208`, `Homo sapiens`, UniProt `Q96P20`) |
| **Docking Score (Task)** | Consensus `-9.572 kcal/mol` (`conf1: -9.993`, `conf2: -9.151`); `max_tanimoto = 0.2254`; MD: `null` |
| **Bottom Line** | Lipophilic veterinary benzoylurea (`ALogP 6.11`, 10 halogens, 0 NLRP3 evidence) exhibiting chronic adipose bioaccumulation (`t1/2` up to 37 d), CNS seizures, hepatotoxicity, low-dose rat teratogenicity/genotoxicity (`0.4 mg/kg/d` PO), potent OATP1B1/1B3 inhibition (`97–103%` at `10 µM`), and a >110–1,100-fold predicted `Cmax,u/Kd` shortfall. |

**Critical Database Correction:** BroadHub lists lufenuron as `"Launched"`, but this reflects **FDA CVM veterinary approval** (*Program*® flea control, *Sentinel*® milbemycin oxime combination) and global agrochemical registration—**not** human therapeutic launch. ChEMBL records `max_phase: 2.0` with `first_approval: null`, `oral: false`, `parenteral: false`, and `topical: false`.

---

## 1. Chemical Identity, Physicochemical Profile & Structural/SAR Audit

- **Docked SMILES:** `O=C(NC(=O)c1c(F)cccc1F)Nc1cc(Cl)c(OC(F)(F)[C@@H](F)C(F)(F)F)cc1Cl` *(single enantiomer input; commercial veterinary/agrochemical lufenuron is racemic, ChEMBL `chirality: 0`)*
- **Formula / Class:** `C17H8Cl2F8N2O3` — **benzoylphenylurea (BPU) chitin synthesis inhibitor**, bearing **8 F + 2 Cl (10 halogens)**, including a polyfluorinated `-OCF2-CHF-CF3` ether substituent (meets broad `-CF3`/`-CF2-` fluorinated persistence definitions, though distinct from legacy PFOS/PFOA carboxylates/sulfonates).
- **ChEMBL `CHEMBL1364906` Properties:** MW `511.15 g/mol` · ALogP **`6.11`** · TPSA `67.43 Å²` · HBD `2` · HBA `3` · RotB `5` · Heavy atoms `32` · Aromatic rings `2` · QED `0.48` (task `0.477`) · Ro5 violations **`2`** (MW > 500, ALogP > 5) · Ro3: `N` · NP-likeness `-1.63`.

### Docking Thermodynamics & Ligand Efficiency vs MCC950 Benchmark

| Metric | Value | Assessment |
| :--- | :--- | :--- |
| Consensus `ΔG` (`conf1` / `conf2`) | `-9.572` (`-9.993` / `-9.151`) kcal/mol | Appears potent superficially |
| Implied `Kd` at 298.15 K (`consensus` / `conf1` / `conf2`) | `96.3` / `47.3` / `196.0 nM` (`pKd = 7.02`) | Unvalidated static docking |
| Implied `Kd` at 310.15 K (`consensus` / `conf1` / `conf2`) | `179.9` / `90.9` / `356.3 nM` (`pKd = 6.74`) | Physiological temperature |
| Ligand Efficiency (`LE = -ΔG / 32 HA`) | `0.299 kcal/mol/HA` | Borderline (target ≥ 0.30) |
| **Lipophilic Ligand Efficiency (`LLE = pKd − ALogP`)** | **`0.91` (298 K) / `0.63` (310 K)** | **Severely deficient (target ≥ 5.0)** |
| **`LELP = ALogP / LE`** | **`20.43`** | **Extreme lipophilic inflation (target < 10)** |

**Structural & SAR Critique:** Docked residues (`ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLU629_A, ILE411_A, LEU413_A, LEU628_A, MET661_A, PHE575_A`) map to the canonical inactive NLRP3 NACHT pocket resolved in `PDB: 7ALV` (`2.835 Å`) and `PDB: 7PZC` (`3.9 Å`, CRID3/MCC950-bound decamer; active disk `PDB: 8EJ4`, `3.4 Å`). However, canonical potent NLRP3 inhibitors such as sulfonylurea CRID3/MCC950 and clinical-era analogs in ChEMBL (e.g., `NT-0796`, `CHEMBL5409389`, `IC50 = 0.32 nM`, `pChEMBL = 9.49`, human PBMC IL-1β, `CHEMBL5370650`; `CHEMBL5419955`, `IC50 = 0.07 nM`, `pChEMBL = 10.15`, THP-1 IL-1β, `CHEMBL5390258`) rely on an **acidic sulfonylurea / polar warhead anchor** engaging `ARG578` and the Walker A backbone (`ALA227/ALA228`). Lufenuron is a **neutral diaryl benzoylurea** lacking that acidic anchor (`max_tanimoto = 0.2254`). Its `-9.572 kcal/mol` score is a classic artifact of hydrophobic/halogen packing (`ALogP 6.11`, `LLE 0.63`) inside the cleft, with **no MD validation** (`md_verdict: null`).

---

## 2. Literature Novelty & Full ChEMBL Pharmacology

- **Direct NLRP3 Novelty (PubMed / EuropePMC / ChEMBL):** **Zero validated NLRP3 pharmacology.** PubMed search for `lufenuron AND (NLRP3 OR inflammasome OR IL-1beta OR caspase-1 OR pyroptosis)` returned 1 spurious wastewater LC-MS/MS hit (`PMID:24993054`); broadened search returned **0**. Benzoylurea analog sweep (`diflubenzuron`, `flufenoxuron`, `teflubenzuron`, `novaluron`, `hexaflumuron`, `triflumuron`, `chlorfluazuron`) vs NLRP3/inflammasome returned **0 PubMed hits** and **0 ChEMBL `CHEMBL1741208` records**.
- **Directional Risk (Pro-Inflammatory Stress, Not Inhibition):** No direct experimental NLRP3 `IC50`/`Ki` exists for lufenuron. Crucially, the close benzoylurea analog **hexaflumuron** (`PMID:34993831`, rats, 28 d, 1/10 LD50) drove **hepatic/renal ROS, NF-κB, TNF-α, JNK, HO-1, and caspase-3 activation**, causing severe hepatorenal injury. Similarly, toxicological reviews frame benzoylurea tissue injury via **oxidative-stress-driven inflammatory cascades** (upstream TLR4/NF-κB/NLRP3 markers), arguing *against* inflammasome antagonism.
- **ChEMBL `CHEMBL1364906` Off-Target & Bioassay Profile (213 total activities; 164/213 are *Anastrepha* fly assays in `CHEMBL3045535`; 0 drug warnings; 0 curated human mechanisms):**

| Target (`ChEMBL ID`) | Organism | Endpoint / Value | Doc / Note |
| :--- | :--- | :--- | :--- |
| **NLRP3 (`CHEMBL1741208`)** | Human | **Not tested (0 assays)** | Complete experimental absence |
| **OATP1B1 (`CHEMBL1697668`)** | Human | **`102.79%` inhibition @ `10 µM`** | `CHEMBL3039007` — **Major DDI / cholestatic risk** |
| **OATP1B3 (`CHEMBL1743121`)** | Human | **`97.09%` inhibition @ `10 µM`** | `CHEMBL3039007` — **Major DDI / bilirubin uptake block** |
| TDP1 (`CHEMBL1075138`) | Human | `9.2 nM` (+CPT) / `2,909.3 nM` (−CPT) | `CHEMBL2354254` / `CHEMBL2354221` (cell qHTS; unconfirmed, possible cytotoxicity/potentiation) |
| Tau fibril (`CHEMBL1293224`) | Human | `1,258.9 nM` (FP) / `22,387.2 nM` (ThT) | `CHEMBL1201862` (18× divergence → interference flag) |
| USP1/UAF1 (`CHEMBL1795087`), USP2a (`CHEMBL1293227`) | Human | `11.2 µM` / `12.6 µM` | `CHEMBL1201862` (weak qHTS hits) |
| ROR-γ (`CHEMBL1293231`) | Mouse | `12.6 µM` vs VP16 `17.8 µM` | `CHEMBL1201862` (1.4× window → nonspecific) |
| ALOX15 (`CHEMBL2903`), Menin/MLL (`CHEMBL2093861`) | Human | `15.8 µM` / `17.8 µM` | `CHEMBL1201862` (promiscuous µM range) |
| **Nrf2/ARE (`CHEMBL1075094`)** | Human | `19.3 µM` agonist | `CHEMBL1201862` (oxidative/stress response proxy) |
| S16 Schwann viability (`CHEMBL612545`) | Rat | `28.7 µM` (CellTiter-Glo) | `CHEMBL1201862` (cytotoxicity ceiling) |
| PXR (`CHEMBL612546`), APE1 (`CHEMBL5619`) | Human | `39.8 µM` / `50.1 µM` | `CHEMBL1201862` |
| HDAC6 (`CHEMBL1865`), SARS-CoV-2 (`CHEMBL4303835`) | Human/Viral | HDAC6 inactive; Vero `0%`, Caco-2 `36.2%` @ `10 µM` | `CHEMBL4808148`, `CHEMBL4495565`, `CHEMBL4303101` |
| RBC hemolysis (`CHEMBL612558`) | Mammalian | `HC50 > 1,000 µg/mL` | `CHEMBL2069221` (`PMID:22850211`) |
| *Sporothrix brasiliensis* | Fungal | `MIC > 64 µg/mL` (>125 µM) | `PMID:38050607` (solubility limit; no solo efficacy) |
| **hERG / Human CYP450** | Human | **Not tested in ChEMBL** | **Critical safety pharmacology gap** |

---

## 3. Pharmacokinetics, Bioavailability & Free-Concentration Math

- **Human Oral PK:** **None exists.** No Phase 1 dosing, `%F`, `Cmax`, `AUC`, `fu`, UGT/SULT/CYP clearance, or CSF/BBB measurements are published in humans. Internet off-label use for *Candida* is unapproved self-experimentation (`PMID:16355684` showed no activity vs *Aspergillus/Fusarium* up to `700 µg/mL`).
- **Preclinical / Regulatory Mammalian PK (JMPR/FAO/EMA/FDA CVM summaries + PubMed):**
  - **Oral Absorption (`%F`):** Dose-dependent in mammals — **`~70%`** at low oral doses (`0.1–0.5 mg/kg bw`), falling to **`~20%`** at high doses (`100 mg/kg bw`). In dogs, oral bioavailability (~70%) requires **co-administration with a fat-containing meal**; simulated human GI digestion shows poor aqueous dialyzation (lower than pyriproxyfen `2.04%` and fenoxycarb `3.27%`, `PMID:23941774`).
  - **Distribution & Bioaccumulation:** Extreme lipophilicity drives massive partitioning into **adipose tissue** (plateaus over 2–3 weeks of repeated dosing; subcutaneous depot verified in beagle skin at day 21, `PMID:10804842`). **Upon fat saturation, secondary redistribution elevates brain concentrations.** In silico ADME models also flag mammalian BBB & human placental permeability (`PMID:41590591`, `PMID:42450187`). Human breastmilk transfer confirmed after accidental maternal ingestion (`0.032 mg/kg/d` estimated infant exposure, no AE over 7 mo, `PMID:11153158`).
  - **Metabolism & Elimination:** Minimal systemic Phase I/II metabolism (persists mainly as parent); **excreted predominantly unchanged in feces** (`<1%` urinary). **Adipose `t1/2` = `5–13 days` (`0.5 mg/kg`) to `10–37 days` (`100 mg/kg`)**; rodent plasma `t1/2 ≈ 84–119 h` (`Tmax 8–12 h`).
  - **Empirical Blood `Cmax` (Horses, `PMID:16355684`):** After PO dosing up to **`60 mg/kg` q24h**, peak blood concentration was only **`83.5 ± 58.7 µg/L` = `163.4 ± 114.8 nM` total** (MW `511.15`).
- **Delivery Formulations:** Although lipid/SEDDS/phytosome encapsulation could address poor aqueous solubility, **enhancing systemic exposure is strictly contraindicated** given depot neurotoxicity, hepatotoxicity, and teratogenicity.

### Free-Concentration Exposure Margin (`Cmax,u` vs Predicted NLRP3 `Kd = 179.9 nM` @ 310 K)

Because **human `fu` is unmeasured**, sensitivity is evaluated at the verified **equine total `Cmax = 163.4 nM`** (from a massive `60 mg/kg` PO dose — ~3,000× the JMPR human ADI of `0.02 mg/kg/d`!):

| Assumed `fu` (Human/Mammal) | Estimated `Cmax,u` (nM) | `Cmax,u / Kd(310 K)` | Fold Below `Kd(310 K)` | Fractional Occupancy (%) |
| :--- | :--- | :--- | :--- | :--- |
| `0.05` (optimistic) | `8.17 nM` | `0.0454` | `22.0×` | `4.34%` |
| **`0.01` (realistic for `ALogP 6.11`)** | **`1.63 nM`** | **`0.0091`** | **`110.1×`** | **`0.90%`** |
| `0.005` | `0.82 nM` | `0.0045` | `220.3×` | `0.45%` |
| **`0.001` (ultra-bound lipophile)** | **`0.16 nM`** | **`0.0009`** | **`1,101.3×`** | **`0.09%`** |

*Even at a `60 mg/kg` equine dose and optimistic `fu = 0.01`, free exposure is >110-fold below the unvalidated docking `Kd` (`179.9 nM`); at regulatory ADI-compatible human doses (`1.05–1.40 mg/d` per 70 kg adult), exposure would be orders of magnitude lower.*

---

## 4. Clinical Safety, Toxicology & Pharmacovigilance Table

| Domain | Verified Evidence / Quantitative Threshold | Risk Level |
| :--- | :--- | :--- |
| **Regulatory ADIs & Chronic NOAELs** | **JMPR/WHO:** Rat 2-yr NOAEL **`1.93 mg/kg/d`** (HED `21.9 mg/70 kg/d`); ADI **`0–0.02 mg/kg/d`** (`1.40 mg/d`). **EMA/EFSA:** Dog 1-yr NOAEL **`1.5 mg/kg/d`** (HED `56.8 mg/70 kg/d`); ADI **`0–0.015 mg/kg/d`** (`1.05 mg/d`). Greenhouse AOEL `10 µg/kg/d` (`PMID:33837378`, 13% dermal absorption). | **HIGH** |
| **CNS Neurotoxicity** | **Tonic-clonic seizures/convulsions** above rat chronic NOAEL (JMPR); brain accumulation upon adipose saturation. *(Vet flea label doses: `10 mg/kg` dog, `30 mg/kg` cat monthly; HED `378–1,078 mg/70 kg`.)* | **CRITICAL** |
| **Hepatotoxicity / DILI & Transporters** | Target organ in 1-yr dog & 2-yr rat chronic studies (EMA/JMPR); elevated ALT/AST/ALP, renal urea/creatinine, cardiac CK/cholesterol in chickens (`4–16 mg/kg`, `PMID:40138283`) and quails (`15–20 mg/kg`, `PMID:39988040`); liver most vulnerable in Nile tilapia (`5–12.5 mg/kg/d`, residues to d 35, `PMID:41569473`). **Potent OATP1B1 (`102.8%`) & OATP1B3 (`97.1%`) inhibition @ `10 µM`** (`CHEMBL3039007`). | **CRITICAL** |
| **Reproductive / Teratogenicity** | Pregnant rats dosed **`0.4` & `0.8 mg/kg/d` PO** (HED **`4.5–9.0 mg/70 kg/d`**, *below* JMPR NOAEL!): uterine resorptions, intensive bleeding, fetal growth retardation, skeletal malformations, maternal/fetal liver & kidney damage (`PMID:33177580`). Male rats **`1.6 mg/kg/d` PO** (HED `18.2 mg/70 kg/d`): reduced sperm count/motility/hormones, testicular degeneration, infertility (`PMID:36068645`). | **CRITICAL** |
| **Genotoxicity / Carcinogenicity** | **Divergence:** Regulatory GLP assays (JMPR/EFSA) negative for mutagenicity & rodent carcinogenicity. **Independent in vivo studies show DNA damage:** Comet fragmentation + cell-cycle arrest in rats (`PMID:33177580`, `PMID:36068645`), Comet + erythrocyte micronuclei in quails (`PMID:39988040`) & fish (`PMID:41569473`), chromosomal aberrations/sub-G1 apoptosis in *A. cepa* (`PMID:41706340`). | **HIGH** |
| **hERG / QT / CYP / DDI** | No regulatory human hERG/QT or CYP inhibition panel; weak human `PXR` activation (`39.8 µM`); **severe OATP1B1/1B3 inhibition** (`97–103%` @ `10 µM`) predicts major statin/bile-acid DDIs. | **HIGH / DATA GAP** |
| **openFDA Vet AEs** | **`39,985`** total lufenuron reports — **85.9% (`34,336`) confounded by milbemycin oxime** (*Sentinel*®, driving most of `844` seizure reports). In non-milbemycin/non-praziquantel subset (**`2,348` reports**, primarily *Program*® monotherapy): Vomiting (`525`), Depression (`402`), Anorexia (`318`), Diarrhoea (`236`), Pruritus (`222`), Fever (`120`), **Death outcome (`160`; term `118`)**, **Liver/hepatopathy/jaundice (`18`)**, **Seizure (`7`)**. | **MODERATE–HIGH** |
| **Human Poisoning Data** | Fatal CNS oedema case (`PMID:43118317`, 2026) involved `150 mL` **chlorfenapyr–lufenuron mixture** — mortality/herniation **confounded by chlorfenapyr (tralopyril)** and not attributable to lufenuron alone. | **CONFOUNDED** |

---

## 5. Regimen Fit, Commercial Access & Recommendation

- **Regimen Classification: `REJECTED_CLINICAL_SAFETY`.** Even **intermittent pulse dosing** is **NOT** viable: because adipose `t1/2` spans **5–37 days**, sporadic doses collapse into chronic tissue accumulation with saturation-driven CNS/hepatic toxicity, unresolvable low-dose teratogenic/male reproductive toxicity (`0.4–1.6 mg/kg/d` in rats), oxidative DNA damage, and potent OATP1B1/1B3 inhibition.
- **CAS & Access:** **CAS `103055-07-8`** (UNII `1R754M4918`, PubChem CID `71777`, DrugBank `DB11424`). Commercially available **only** as veterinary ectoparasiticide products (*Program*®, *Sentinel*® combos), agrochemical technical/EC pesticide standards (e.g., Match®; EU approval expired), and laboratory reagent standards (Sigma/TCI). **Zero OTC or prescription human pharmaceutical availability.**
- **Audit Recommendation:** **Immediately deprioritize / reject `BROAD_02581` (lufenuron)** from the OpenAgingLab NLRP3 pipeline. Do **not** advance to MD, SPR, THP-1, or formulation work. Prioritize structurally anchored, low-lipophilicity (`ALogP < 4`, `LLE ≥ 5`) human-grade NLRP3 inhibitors carrying validated sulfonylurea/polar `ARG578` interactions.