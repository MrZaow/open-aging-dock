# OpenAgingLab Tier 1 Primary Audit: Masitinib (BROAD_02660) vs. NLRP3

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging-target repurposing)*  
**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (NLRP3) — `CHEMBL1741208` | UniProt `Q96P20`  
**Candidate:** Masitinib (AB1010) — `CHEMBL1908391` | DrugBank `DB11526` | Freebase CAS `790299-79-5` | Mesylate CAS `1048007-93-7`  
**SMILES:** `Cc1ccc(NC(=O)c2ccc(CN3CCN(C)CC3)cc2)cc1Nc1nc(-c2cccnc2)cs1`  
**Formula / MW:** `C28H30N6OS` / `498.66 Da` (freebase) | `ALogP = 5.26` | `TPSA = 73.39 Å²` | `HBA = 7` | `HBD = 2` | `Ro5 violations = 1` | `QED = 0.3623`

---

## 1. Executive Summary

Masitinib (`BROAD_02660`) is **disqualified on both mechanistic/target-validation and clinical-safety grounds** as a repurposed NLRP3 inhibitor for aging indications:

1. **Paradoxical, Opposite-Direction NLRP3 Pharmacology:** Masitinib **directly activates** (not inhibits) the NLRP3 inflammasome in primary human PBMCs and mouse bone marrow-derived dendritic cells via kinase-independent lysosomal damage, cathepsin-mediated membrane destabilization, lytic cell death, and K⁺ efflux (`PMID:36649377`).
2. **Not Novel as a Pathway Modulator & Zero Direct NLRP3 Bioactivity:** Oral masitinib (60 mg/kg/day) has already been reported to attenuate NF-κB/NLRP3/caspase-1 signaling indirectly in an acrolein-induced sAD mouse model (`PMID:40505885`). No biochemical NLRP3 binding/inhibition record exists in ChEMBL (`0` of `792` masitinib bioactivities; `0` of `1,069` `CHEMBL1741208` records).
3. **Unfavorable Free-Concentration Polypharmacology:** At 400 mg repeat human dosing, `Cmax,u` is `~107 nM` (200 mg: `~37 nM`) — roughly `1.0×` the docking-implied theoretical `Kd` (`107.8 nM`) while already saturating (`92–98%` occupancy) `ABL1` (`2.1 nM`), `KIT` (`8.1 nM`), `CSF1R` (`7.6 nM`), `PDGFRB` (`8.4 nM`), `DDR1` (`8.7 nM`), and mitochondrial **ADP/ATP translocase 3 / ANT3 (`SLC25A6`, `6.0 nM`)**.
4. **No Human Approval & Severe Clinical/Regulatory Safety Flags:** Despite ChEMBL showing `max_phase = 4.0` for "Neoplasms" (reflecting **veterinary-only** approval: EMA *Masivet*; expired FDA conditional *Kinavet-CA1* for canine mast cell tumors), masitinib has **repeated EMA refusals in humans** (*Masipro* 2017 mastocytosis; *Alsitek* 2018 and *Masitinib AB Science* confirmed Oct 17, 2024 ALS), reactive CYP2C8/CYP3A4 iminium-ion metabolites linked to DILI/autoimmune-like hepatitis (`PMID:36048877`, `PMID:26420975`), severe neutropenia/rash/diarrhea, SJS/DRESS concerns, and significantly elevated SAEs and discontinuations across neurodegenerative RCTs (`PMID:38627298`).

---

## 2. Docking Pose Assessment & NLRP3 Novelty Audit

| Metric | Value | Interpretation |
| :--- | :--- | :--- |
| Consensus / Conf1 / Conf2 score | `-9.505` / `-9.770` / `-9.239 kcal/mol` | Implies theoretical `Kd ≈ 107.8 nM` (`69.0–169.0 nM` at 298.15 K) |
| Contacts / Polar contacts | `12` total / `1` polar | Hydrophobic-dominated packing (`ALogP = 5.26`); high false-positive risk for an elongated phenylaminothiazole Type-II kinase scaffold |
| Contacted residues | `GLY226_A, ALA227_A, ALA228_A, ILE411_A, PHE575_A, ARG578_A, PHE579_A, LEU628_A, GLU629_A, ASP662_A` | Spans Walker A/P-loop (`GLY226–ALA228`) and NACHT-domain ATP/MCC950-adjacent cavity (`ARG578`, `PHE575/579`, `GLU629`) |
| `max_tanimoto` vs. known actives | `0.2347` | Chemically unrelated to canonical diarylsulfonylurea NLRP3 inhibitors (e.g., `MCC950` `CHEMBL3183703`, `IC50 = 5.0–8.1 nM`; `NT-0796` `CHEMBL5409389`, `IC50 = 0.32 nM`) |
| ChEMBL direct NLRP3 records | `0` assays (`CHEMBL1741208`) | Unvalidated *in silico* hit lacking orthogonal SPR, DSF, ATPase, or IL-1β/ASC-speck IC50 evidence |

**PubMed Novelty & Bidirectional NLRP3 Evidence:**
- **Prior pathway report (`PMID:40505885`, Jia et al., 2025, *Neurosci Lett*, DOI `10.1016/j.neulet.2025.138300`):** Chronic oral masitinib (`60 mg/kg/day`; ~`4.9 mg/kg` HED, comparable to human `4.5 mg/kg/day` AD/ALS trials) improved cognition, lowered p-Tau, raised PSD95, and suppressed microglial activation and NF-κB/NLRP3/caspase-1 markers in an acrolein-induced sAD mouse model. Because NF-κB priming and microglial activation lie downstream of CSF1R/KIT/Lyn/Fyn signaling, this reflects **indirect upstream modulation**, not direct NLRP3 binding.
- **Direct opposing toxicity (`PMID:36649377`, Neuwirt et al., 2023, *Sci Signal*, DOI `10.1126/scisignal.abh1083`):** Small-molecule screening identified masitinib (alongside imatinib/crizotinib) as an **NLRP3 inflammasome activator** in primary human PBMCs and mouse bone marrow-derived dendritic cells. Independently of kinase targets, masitinib induced lysosomal swelling/damage → cathepsin-mediated plasma membrane destabilization → lytic cell death → K⁺ efflux → NLRP3 activation. Membrane stabilization blocked lysis/NLRP3 activation without preventing lysosomal damage. Although acute cell-based lysis typically requires tens of micromolar bulk exposure (above human `Cmax,u`), the lipophilic *N*-methylpiperazine weak base drives **lysosomotropic accumulation in acidic myeloid organelles**, creating an inherent pro-inflammatory risk during chronic exposure.
- **Review context (`PMID:42796561`, Sharma & An, 2026, *Molecules*, DOI `10.3390/molecules31183274`):** Categorizes masitinib strictly as a kinase inhibitor targeting the brain-immune axis, distinct from direct NLRP3 inhibitors (MCC950, selnoflast, dapansutrile).

---

## 3. ChEMBL Pharmacology & Off-Target Occupancy Math

Selected experimental potencies for `CHEMBL1908391` versus human repeat-dose unbound exposure (`200 mg`: `Cmax,u = 37.1 nM`; `400 mg`: `Cmax,u = 107.3 nM`, assuming `fu = 0.07`):

| Target (`ChEMBL ID`) | Potency | Primary Source | `Cmax,u / Kd` (400 mg) | Est. Fractional Occ. (200 / 400 mg) | Translational Implication |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `ABL1` non-phos (`CHEMBL1862`) | `Kd = 2.1 nM` | `CHEMBL1908390` (`PMID:22037378`) | `51.1×` | `94.6%` / `98.1%` | Potent on/off-target tyrosine kinase saturation |
| `KIT` V559D (`CHEMBL1936`) | `Kd = 5.8 nM` | `CHEMBL1908390` (`PMID:22037378`) | `18.5×` | `86.5%` / `94.9%` | Activating juxtamembrane mutant |
| **`SLC25A6` / ANT3 (`CHEMBL4105854`)** | **`Kd = 6.0 nM`** | `CHEMBL3991601` (`PMID:29191878`) | **`17.9×`** | **`86.1%` / `94.7%`** | **Severe mitochondrial ATP/ADP translocator off-target** |
| `CSF1R` (`CHEMBL1844`) | `Kd = 7.6 nM` | `CHEMBL1908390` (`PMID:22037378`) | `14.1×` | `83.0%` / `93.4%` | Microglial/macrophage depletion & immunosuppression |
| `KIT` WT (`CHEMBL1936`) | `Kd = 8.1 nM` (`IC50 = 200 nM`) | `CHEMBL1908390`; `PMID:19789626` | `13.3×` | `82.1%` / `93.0%` | Myelosuppression / neutropenia / mast cell blockade |
| `PDGFRB` (`CHEMBL1913`) | `Kd = 8.4 nM` (`4,743 nM`*) | `CHEMBL1908390`; `CHEMBL3991601`* | `12.8×` | `81.6%` / `92.7%` | Vascular/edema/pericyte liability |
| `DDR1` (`CHEMBL5319`) | `Kd = 8.7 nM` (`1,119 nM`*) | `CHEMBL1908390`; `CHEMBL3991601`* | `12.3×` | `81.0%` / `92.5%` | Broad kinase promiscuity |
| `ACOX1` (`CHEMBL4105748`) | `Kd = 14.0 nM` | `CHEMBL3991601` (`PMID:29191878`) | `7.7×` | `72.6%` / `88.5%` | Peroxisomal β-oxidation off-target |
| `PDGFRA` (`CHEMBL2007`) | `Kd = 25.0 nM` | `CHEMBL1908390` (`PMID:22037378`) | `4.3×` | `59.8%` / `81.1%` | Primary kinase target |
| `LCK` (`CHEMBL258`) | `Kd = 31.0 nM` | `CHEMBL1908390` (`PMID:22037378`) | `3.5×` | `54.5%` / `77.6%` | T-cell receptor signaling inhibition |
| `LYN` (`CHEMBL3905`) | `Kd = 61.0 nM` | `CHEMBL1908390` (`PMID:22037378`) | `1.8×` | `37.8%` / `63.8%` | Myeloid/B-cell kinase |
| `FYN` (`CHEMBL1841`) | `Kd = 140 nM` | `CHEMBL1908390` (`PMID:22037378`) | `0.77×` | `21.0%` / `43.4%` | Tau/synaptic signaling |
| `KIT` D816V (`CHEMBL1936`) | `Kd = 1,300 nM` | `CHEMBL1908390` (`PMID:22037378`) | `0.08×` | `2.8%` / `7.6%` | Inactive clinically against D816V SM |
| `FGFR3` (`CHEMBL2742`) | `Kd > 10,000 nM` | `CHEMBL1908390` (`PMID:22037378`) | `<0.01×` | `<1%` | Listed mechanism (`PMID:19789626`), weak in KinomeScan |
| SARS-CoV-2 `3CLpro` (`CHEMBL4523582`) | `IC50 = 2,500 nM` | `PMID:34285133` | `0.04×` | `1.5%` / `4.1%` | Non-kinase promiscuity benchmark |
| **Predicted NLRP3 (`CHEMBL1741208`)** | **Est. `Kd ≈ 107.8 nM`** *(unvalidated)* | Docking (`-9.505 kcal/mol`) | **`1.00×`** | **`25.6%` / `49.9%`** | **Zero selectivity window over KIT/ABL1/CSF1R/ANT3** |

*Kinobeads competition assay (`CHEMBL3991601`) gave weaker native-lysate Kds (`PDGFRB`, `DDR1`, `LYN/FYN/LCK >30 µM`) than recombinant KinomeScan (`CHEMBL1908390`). Regardless, `SLC25A6`/ANT3 (`Kd = 6.0 nM`) and `ACOX1` (`14 nM`) were captured directly in native human cell lysates via Kinobeads (`PMID:29191878`).*

**Free-Concentration Math (MW = 498.66 Da, PPB ≈ 93%–93.9%, `fu = 0.061–0.070`):**
- `200 mg` repeat oral dose (EMA EPAR): `Cmax,tot = 264.5 ng/mL` = `530.4 nM` (`0.530 µM`) → `Cmax,u = 37.1 nM` (`32.4 nM` at `fu = 0.061`).
- `400 mg` repeat oral dose (EMA EPAR): `Cmax,tot = 764.3 ng/mL` = `1,532.7 nM` (`1.533 µM`) → `Cmax,u = 107.3 nM` (`93.5 nM` at `fu = 0.061`).
- **Selectivity deficit:** Even accepting the unvalidated docking `Kd` of `107.8 nM`, masitinib offers **≤1× free-drug coverage at 400 mg/day** and **`~13–51×` greater affinity for `ABL1`, `KIT`, `CSF1R`, `PDGFRB`, and mitochondrial `ANT3`**. Dose escalation to hit higher NLRP3 occupancy is precluded by dose-limiting toxicity.

---

## 4. Human PK, Delivery & Clinical Safety Summary Table

| Parameter | Quantitative Value / Finding | Source / Reference |
| :--- | :--- | :--- |
| **Clinical dose regimen** | `3.0–6.0 mg/kg/day` PO (non-oncology; ~200–400 mg/day in 70 kg adult, typically BID); up to `12 mg/kg/day` chronic MTD in oncology Ph1 | `PMID:19541476` (Soria 2009); `PMID:36849969`; `PMID:28069279` |
| **Oral bioavailability (`%F`)** | **Human absolute `%F`: not established / undisclosed.** Veterinary: **~81–85% dogs** (EMA CVMP *Masivet*), **~60% cats**. High-fat food effect: `+19–23%` `Cmax`/AUC (non-significant). | EMA EPAR (human & CVMP) |
| **Mass balance & excretion** | Single-dose `¹⁴C-AB1010` (`NCT05200169`, completed Sep 2017): ~69% recovery (55–83% over 168 h); **fecal ~59%** (unabsorbed + biliary), **urinary ~10%**. | `NCT05200169`; EMA EPAR |
| **First-pass / CYP metabolism** | Extensive hepatic clearance (`CL/F ≈ 42–84 L/h`) via **CYP3A4/5 & CYP2C8** (minor CYP2D6) → active *N*-desmethyl metabolite **AB3280** (`M485`) + **4 reactive iminium-ion adducts** (`MCN510/524/526/538`). High DDI risk with CYP3A4/2C8 modulators. | `PMID:36048877` (Latham 2022) |
| **Plasma protein binding / `Vd`** | **~93% (up to 93.9%; `fu = 0.061–0.070`)**, albumin + α₁-acid glycoprotein; blood:plasma ≈ `1.0`. Apparent `Vd/F` = `0.55–3.9 L/kg`. | EMA EPAR |
| **Half-life & steady state** | Parent `t1/2` = **13–24 h** (some PK summaries 18–36 h); `AB3280` `t1/2` = **15–38 h**. Steady state ≤ Day 5 (`~1.5×` accumulation). | EMA EPAR |
| **CNS / BBB penetration** | Rat 30 mg/kg PO: total brain `Cmax = 223.5 ng/mL` (`448.2 nM`; assuming `fu ≈ 0.07`, `~31 nM` free, likely lower given lipophilic-base brain binding). **Human `Kp,uu` unestablished.** | Preclinical PK (bioRxiv) |
| **hERG / QT / Cardiotoxicity** | `hERG IC50 = 8.3 ± 1.1 µM` (`8,300 nM`). Free margin: **`77.4×` (400 mg)**, **`223.5×` (200 mg)**; total `Cmax` margin at 400 mg = **`5.4×`**. Dog telemetry/ECG negative for QT prolongation; **myocardial infarction** flagged by EMA as potential risk (sample-size limited). | EMA EPAR |
| **DILI / Hepatotoxicity** | Severe acute **autoimmune-like hepatitis** in ALS patient (resolved only after stop + prednisone/azathioprine); CYP2C8/3A reactive iminium ions provide mechanistic basis. Elevated AST/ALT common. | `PMID:26420975`; `PMID:36048877`; EMA EPAR |
| **Hematologic & Cutaneous Tox** | Ph3 SM (`6 mg/kg/d`): Grade ≥3 **diarrhea `11% vs 2%`**, **rash `6% vs 0%`**, **asthenia `6% vs 2%`**, **neutropenia `4% vs 1%`**. EMA AB06006 SAEs: **`28.6% vs 19.0%` placebo**. **SJS / DRESS** flagged as severe cutaneous risks. | `PMID:28069279`; EMA EPAR |
| **Neurodegenerative RCT Meta-analysis** | 5 RCTs (MS, AD, ALS): **any-grade AE RR = `1.12` (95% CI `1.07–1.17`, `P < 0.01`)**; significantly increased severe AEs, non-fatal SAEs, dose reductions, and permanent discontinuations (`P ≤ 0.01`). RA Ph2: `37%` withdrew before Wk 12. | `PMID:38627298`; `PMID:19664170` |
| **Genotox / Carcinogen / Repro** | **Non-genotoxic** (Ames, human lymphocytes, mouse lymphoma, micronucleus, Comet negative). **Ovarian toxicity** (hematocysts/corpus luteum cysts in female rats); **inadequate embryofetal/teratogenicity data** noted by EMA. Long-term carcinogenicity flagged in RMP. | EMA EPAR |
| **Regulatory & Trial Status** | **38 ClinicalTrials.gov studies** (19 Ph3, 4 Ph2/3; `NCT05441488` suspended, `NCT03127267` recruiting ALS, `NCT05564169` AD). **No human approval**; EMA refusals: *Masipro* (2017), *Alsitek* (2018), *Masitinib AB Science* ALS (**confirmed Oct 17, 2024**; critical/major GCP inspection findings + quality/efficacy issues). | ClinicalTrials.gov; EMA |

*Delivery assessment:* Formulation fixes (phytosome/liposomal/sublingual) are irrelevant — masitinib already achieves systemic oral exposure (`~530–1,533 nM` total), and its failure stems from **systemic toxicity, reactive CYP bioactivation, kinase/ANT3 polypharmacology, and paradoxical lysosomal NLRP3 activation**, not poor gut absorption.

---

## 5. Lab, Generic & OTC Access

- **CAS Numbers:** `790299-79-5` (freebase); `1048007-93-7` (mesylate salt).
- **Commercial Research Vendors:** Widely stocked for *in vitro*/*in vivo* research (Selleckchem, MedChemExpress, Sigma-Aldrich, Cayman Chemical).
- **Human Clinical / OTC / Generic Availability:** **Not available OTC; no approved human product; no human generic.** Approved solely in veterinary medicine (*Masivet*, EMA, canine mast cell tumors; FDA conditional *Kinavet-CA1* expired late 2015).

---

## 6. Final Audit Rationale & References

- **Regimen fit:** **`REJECTED_CLINICAL_SAFETY`** — Unacceptable risk-benefit for healthy aging or preventive chronic/intermittent NLRP3 modulation due to reactive-metabolite DILI/autoimmune hepatitis, severe neutropenia, SJS/DRESS, myocardial-risk signal, mitochondrial ANT3 (`6.0 nM`) and multi-kinase saturation, incomplete teratogenicity data, repeated EMA human refusals, and **direct kinase-independent NLRP3 activation** in primary human myeloid cells.
- **Key Verified Citations:** `PMID:36649377` (Neuwirt 2023, *Sci Signal*); `PMID:40505885` (Jia 2025, *Neurosci Lett*); `PMID:42796561` (Sharma & An 2026, *Molecules*); `PMID:36048877` (Latham 2022, *Chem Res Toxicol*); `PMID:26420975` (Salvado 2015, *World J Gastroenterol*); `PMID:28069279` (Lortholary 2017, *Lancet*); `PMID:38627298` (Hamad & Amer 2024, *Neurol Sci*); `PMID:36849969` (Dubois 2023, *Alzheimers Res Ther*); `PMID:19789626` (Dubreuil 2009, *PLoS One*); `PMID:19541476` (Soria 2009, *Eur J Cancer*); `PMID:22037378` (Davis 2011, *Nat Biotechnol*, `CHEMBL1908390`); `PMID:29191878` (Klaeger 2017, *Science*, `CHEMBL3991601`); `PMID:33481605` (*J Med Chem* 2021, `CHEMBL5149965`); `PMID:34285133` (*Science* 2021); `PMID:19664170` (*Arthritis Res Ther* 2009); `PMID:34457038` (Mora 2021, *Ther Adv Neurol Disord*); `NCT05200169`, `NCT00814073`, `NCT01872598`, `NCT02588677`, `NCT03127267`, `NCT05441488`, `NCT05564169`.