# OpenAgingLab Tier 1 Primary Audit — Toltrazuril (`BROAD_04422`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (neither chronic daily nor intermittent pulse human use is defensible)  
**Target:** Human NLRP3 (`CHEMBL1741208`; `UniProt:Q96P20`, 1,036 aa)  
**Candidate:** Toltrazuril (`CHEMBL2104931`; `CAS:69004-03-1`; `FDA UNII:QVZ3IAR3JS`; `PubChem:68591`; `CHEBI:93130`; `EPA CompTox:DTXSID90219063`; `BAY VI 9142`; `NSC:759176`)  
**Major Active Metabolite:** Ponazuril / toltrazuril sulfone (`CHEMBL2104856`; `CHEBI:751087`)  
**SMILES (verified):** `Cc1cc(-n2c(=O)[nH]c(=O)n(C)c2=O)ccc1Oc1ccc(SC(F)(F)F)cc1`  

> **Executive Summary:** Although toltrazuril docks plausibly into the canonical CRID3/MCC950 NACHT pocket of NLRP3 (`-9.482 kcal/mol`; implied `Kd` 112 nM at 298 K / 208 nM at 310 K) with low global similarity (`max_tanimoto = 0.1398`), it is **strictly a veterinary anticoccidial** (`ATCvet:QP51AJ01`, `QP52AX60`), **never approved for human use**, with **zero human interventional clinical trials** and **no human PK/QT/DILI package**. Regulatory EMA/CVMP toxicology establishes a non-genotoxic **rat endometrial adenocarcinoma** signal (23/50 at 10 mg/kg/day; pre-neoplastic promotion threshold 1 mg/kg/day), corroborated by **mare uterine edema** for ponazuril (3/4 at 30 mg/kg/day), **embryotoxicity/teratogenicity and stillbirths** down to LOEL `0.3–1.0 mg/kg/day`, **dog testicular/prostatic atrophy and cardiac hypertrophy**, **mammalian mitochondrial respiratory-chain inhibition**, and extreme tissue persistence (sulfone `t1/2 = 16.9 days` in piglets). Reaching docking-implied free concentrations requires **~630×–2,350× above the EMA ADI (120 µg/person/day)**—squarely inside the carcinogenic/teratogenic HED band.

---

## 1. Identity, Physicochemistry & Regulatory Misannotation

BroadHub labels toltrazuril `phase: "Launched"`, reflecting **veterinary commercialization** (`Baycox`, `Procox`, `Forceris` in EU/CA/AU/NZ), **not** human approval (ChEMBL records `max_phase: 2.0`). In the United States, there is **no FDA human approval** and **no openFDA human drug label** (HTTP 404).

| Property | Toltrazuril (`CHEMBL2104931`) | Ponazuril / Sulfone (`CHEMBL2104856`) |
| :--- | :--- | :--- |
| Formula / MW | `C18H14F3N3O4S` / `425.39 Da` (`425.3834` UNII) | `C18H14F3N3O6S` / `457.39 Da` |
| ALogP / TPSA | `2.94` / `86.09 Å²` | `1.62` / `120.23 Å²` |
| HBD / HBA / RotB | `1` / `7` / `4` | `1` / `8` / `4` |
| Aromatic Rings / QED / Ro5 | `3` / `0.65` / `0 violations` | `3` / `0.64` / `0 violations` |
| Regulatory Status | Vet Rx only (EU/CA/AU); **NOT** FDA human-approved | Vet Rx (US equine *Marquis* for EPM); **NOT** human-approved |

**ClinicalTrials.gov Forensic Check:** Querying `toltrazuril` returns 1 false-positive hit: `NCT03383523` is a Phase 1 **emodepside** (`BAY 44-4400`) relative bioavailability trial sponsored by Drugs for Neglected Diseases (linked indirectly via the veterinary combo *Procox*). Querying `ponazuril` returns 5 hits (`NCT00170313`, `NCT00157846`, `NCT00157820`, `NCT00147277`, `NCT00589303`)—**all Medtronic *InSync III Marquis* cardiac device / AF trials** triggered by synonym matching to the equine brand name *Marquis*. Thus, **0 human trials** exist for toltrazuril or ponazuril. By contrast, close analog **diclazuril** (`R64,433`) underwent 2 historical AIDS cryptosporidiosis trials (`NCT00002027`, `NCT00002278`), yet remains unapproved for humans.

---

## 2. Target Novelty, Structural Pose & Off-Target Pharmacology

### PubMed / EuropePMC Novelty Verification
- **Direct NLRP3 activity:** **None published.** Targeted EuropePMC `TITLE_ABS` search for `toltrazuril AND (NLRP3 OR inflammasome OR pyroptosis OR IL-1beta OR caspase-1)` returned only `PMID:39637465` (`DOI:10.1016/j.vetpar.2024.110362`, *Vet Parasitol* 2025)—the pre-fetched *Neospora caninum* paper where **niclosamide** (an NLRP3 *inducer*) is evaluated and toltrazuril serves solely as an antiparasitic benchmark. No published `IC50`/`Ki`/`Kd` exists for toltrazuril or ponazuril against human NLRP3.
- **Innate-immune context:** In human BeWo trophoblast cells and third-trimester villous explants infected with *Toxoplasma gondii*, toltrazuril reduced parasite growth and *elevated* IL-6 and MIF (`PMID:28798905`, `DOI:10.3389/fcimb.2017.00340`)—an immunostimulatory shift inconsistent with broad inflammasome suppression.
- **Important medicinal chemistry precedent (triazinone class):** Although toltrazuril itself is unpublished on NLRP3, **novel synthetic triazinone derivatives** were recently reported as direct, specific NLRP3 NACHT-domain inhibitors (`PMID:37756547`, *J. Med. Chem.* 2023, 66:13428–13451, `DOI:10.1021/acs.jmedchem.3c00696`): lead **L38** blocked GSDMD cleavage, ASC oligomerization, and DSS-colitis without altering mtROS, lysosomal damage, or K⁺/Cl⁻ efflux. (ChEMBL activity API timed out during audit; quantitative L38 `IC50` values could not be retrieved programmatically and are not estimated here.)
- **Docking Pose Fidelity:** Toltrazuril contacts **10 canonical NACHT/CRID3 pocket residues** (`ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, MET408_A, MET661_A, PHE575_A, TYR632_A, VAL414_A`; 3 polar contacts), directly matching the Walker A/CRID3 binding cleft resolved in `PDB:7PZC` (cryo-EM NLRP3 decamer + CRID3/MCC950, 3.9 Å, `PMID:35114687`) and `PDB:7ALV` (X-ray NACHT + inhibitor, 2.84 Å, `PMID:34687713`; MCC950 reference: `PMID:25686105`). Predicted `ΔG = -9.482 kcal/mol` (`conf1 = -8.908`, `conf2 = -10.055`) converts via `Kd = exp(ΔG/RT)` to **`112 nM` (298 K) / `208 nM` (310 K)** (range `43–529 nM`).
- **Known Off-Target / Primary MOA Liabilities:** Toltrazuril inhibits **mammalian (mouse liver) mitochondrial respiratory-chain enzymes** (succinate-cytochrome c reductase, NADH oxidase, succinate oxidase) and **dihydroorotate-cytochrome c reductase**, plus vertebrate DHFR (500× weaker than pyrimethamine; `PMID:2560189`, *Parasitol Res* 1989). In *T. gondii* / *E. tenella*, it perturbs pyrimidine metabolism (dUTPase, TMK, dTMP/dUMP) and triggers oxidative stress/autophagy (`PMID:40744572`, `PMID:37176073`). ChEMBL `/activity.json` timed out during lookup, so no verified mammalian off-target `Ki`/`IC50` matrix is asserted beyond `PMID:2560189`.

---

## 3. Quantitative Pharmacokinetics & Free-Concentration Analysis

**Human oral PK (`%F`, `Cmax`, `fu`, `t1/2`, UGT/SULT/CYP):** **Does not exist.** All parameters below are verified mammalian preclinical/veterinary data from EMA CVMP reports and peer-reviewed studies.

| Species / Study | Route & Dose | Analyte | `%F` | `Cmax` (Total) | `Tmax` | `t1/2` | Elimination / Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Rat (`EMEA/MRL/314/97`) | PO 20 mg/kg (`¹⁴C`) | Total eq. | NR | `25–36 µg-eq/mL` | 8 h (M) / 24 h (F) | **23 h (M) / 75 h (F)** | 84–96% fecal (64–93% parent), 2–6% urine; **accumulates in females** |
| Piglet (`EMEA/MRL/620/99`) | PO 20 mg/kg vs IV | Toltrazuril | **69%** | `7.54 µg/mL` (**17.7 µM**) | 48 h | **3.0 d (72 h)** | Total `¹⁴C` `t1/2 = 148.2 h`; 73% fecal, 24% urine (21 d) |
| Piglet (`EMEA/MRL/620/99`) | PO 20 mg/kg (metab.) | Sulfoxide / Sulfone | **66.4% / 62.5%** | `3.21` / `6.96 µg/mL` (**15.2 µM**) | 48 h / 7–14 d | **2.8 d / 16.9 d (406 h)** | Sulfone = 100% of plasma `¹⁴C` at day 49; tissue residues ≥70 d |
| Piglet (`PMID:36570513`) | PO/IV 20 mg/kg | Ponazuril | **81%** | Nonlinear (MM) | — | Persistent | `Km = 10.8 µg/mL`, `Vm = 0.083 mg/kg/h`, `Vd = 735 mL/kg`; 86.4% fecal, 0.31% urine |
| Piglet (`PMID:24731142`) | PO 5 mg/kg | Ponazuril | NR | `5.83 µg/mL` (12.7 µM) | 42 h | **135.3 h (5.6 d)** | `AUC = 1,383 µg·h/mL`; detectable 33 d |
| Piglet (`PMID:37593974`, `38898550`) | PO 50 mg/piglet (or 20 mg/kg) | TZR / TZR-SO₂ | IM AUC +40% | `14.0` / `14.12 µg/mL` (**32.9 / 30.9 µM**) | 34 h / 246 h | Tissue ≥36 d | Accumulates in jejunum; IM sulfone `Cmax` +39% vs PO |
| Rabbit (`PMID:29593381`) | PO 10 mg/kg raw vs HP-β-CD | Toltrazuril | ~2.3× rel. | `8.02` (**18.9 µM**) vs `19.92 µg/mL` (**46.8 µM**) | 24 h vs 12 h | Long | Low aqueous solubility limits raw dissolution (`AUC` 514 → 1,177 mg·h/L) |
| Horse (`PMID:19746666`, `32301131`) | PO 5 mg/kg/d × 21–28 d | Ponazuril (± corn oil) | Lipid-boosted | Serum `4.5` → `6.2 mg/L` (**9.8 → 13.6 µM**); CSF `0.162` → `0.213 mg/L` (**354 → 466 nM**) | SS ~7 d | **4.3 ± 0.6 d** | **CSF/serum ratio = 3.4%–3.6%** (consistent with high PPB and/or low free BBB flux) |

**Metabolism & Delivery Optimization:** Biotransformation proceeds via **stepwise sulfoxidation** (toltrazuril → sulfoxide → persistent sulfone/ponazuril) and minor aromatic-methyl hydroxylation (`EMEA/MRL/314/97`, `620/99`). No UGT/SULT glucuronidation/sulfation or human CYP3A4/2D6/2C9 isoform data are publicly established. Although piglet suspension `%F` reaches **69%** (ponazuril **81%**), raw crystalline toltrazuril is poorly water-soluble and dissolution-limited: HP-β-cyclodextrin (`PMID:29593381`), alkalizer solid dispersions (`Ca(OH)₂`–PEG6000/PVPk30; `PMID:36528088`, `37863442`), or lipid co-dosing (`PMID:32301131`) boost exposure 1.4×–2.5×—irrelevant clinically because toxicity, *not* poor absorption, kills this candidate.

**Free-Concentration (`Cmax,u`) vs. Predicted `Kd` Math:** Human `fu` is **unmeasured** in primary sources. Anchored to the measured equine ponazuril CSF/serum ratio (`3.4%–3.6%`, upper-bound proxy for unbound exposure absent active uptake) and the consensus docking `Kd` of **`112 nM` (298 K) / `208 nM` (310 K)**:
- **At the EMA Human ADI (`0.002 mg/kg/day = 0.12 mg/day`, 60 kg adult):** Linearly scaled total `Cmax` from piglet (`20 mg/kg → 17.7 µM`) is **`1.77 nM`** (from rabbit `10 mg/kg`: `3.77 nM`). At illustrative `fu = 0.05`, `Cmax,u ≈ 0.09 nM` — **~1,250× to ~2,300× below `Kd`** (and **30×–117× below** even on a *total* basis).
- **Sensitivity for reaching `Cmax,u = 112–208 nM` (piglet scaling, `886 nM/(mg/kg)` total):**
  - If `fu = 0.01`: requires `12.7–23.5 mg/kg` (**760–1,410 mg/day**, **6,330×–11,750× EMA ADI**)
  - If `fu = 0.05`: requires `2.5–4.7 mg/kg` (**152–282 mg/day**, **1,265×–2,350× EMA ADI**)
  - If `fu = 0.10`: requires `1.3–2.4 mg/kg` (**76–141 mg/day**, **632×–1,174× EMA ADI**)
- **Conclusion:** There is **zero therapeutic window** between `Cmax,u ≈ Kd` and severe mammalian toxicity (see Section 4). Note also that ponazuril tissue depletion in piglets requires **72–176 days** to hit EMA MRLs and **101–270 days** to hit LOD (`PMID:40441282`), predicting extreme human accumulation under daily dosing.

---

## 4. Safety, Toxicology & Allometric Margin Assessment

All core toxicology data derive from the primary EMA/CVMP evaluations (`EMEA/MRL/314/97-FINAL-corr`, updated Nov 2019 as `EMA/CVMP/583022/2019`, and `EMEA/MRL/620/99-FINAL`).

| Safety Endpoint | Findings (Primary Source) | NOEL / LOEL (mg/kg/d) | Human Equiv. Dose (HED, 60 kg)* | Margin vs. Target-Active Dose (`~152 mg/d` @ `fu=0.05`) |
| :--- | :--- | :--- | :--- | :--- |
| **Acute Oral Toxicity** | Rat `LD50 ≈ 2,000 mg/kg`; mouse `>5,000 mg/kg` | — | — | Low acute lethality |
| **Genotoxicity** | Neg. in 5 *in vitro* (Ames, CHO HGPRT, CHO CA, rat UDS) + 1 *in vivo* oral micronucleus; uterine DNA-adduct neg. (non-validated) | Negative | — | Non-genotoxic |
| **Rat 2-yr Carcinogenicity** | **Endometrial adenocarcinomas: 23/50 (46%) at 10 mg/kg** vs 6/50 ctrl; total uterine pre-neoplastic/neoplastic **37/50 (3 mg/kg) & 45/50 (10 mg/kg)** vs 13/50 ctrl (endocrine/hormonal mechanism) | **1.0** (pre-neoplastic threshold); **3.0** (neoplastic) | **9.73 mg/d** (pre-neopl.); **29.2 mg/d** (neopl.) | **0.06×–0.19× (EXCEEDED 5×–16×!)** |
| **Horse 56-d Safety (Ponazuril)** | **Uterine edema in 3/4 mares** at 30 mg/kg/d (`PMID:19746665`) | 10 (no edema reported) | — | Confirms cross-species uterine/endocrine signal |
| **Mouse Carcinogenicity** | Lymphomas M 18% vs 2% ctrl (hist. 0–33%); F 34% vs 22% (NS, hist. ≤33%); equivocal | 100 (equivocal) | — | Equivocal |
| **Rat 2-Gen Reproduction** | **Increased stillborn pups** in all groups (sig. at 5 mg/kg & F1 0.3 mg/kg) | **LOEL 0.3** (no NOEL) | **2.92 mg/d** | **0.02× (EXCEEDED 52×!)** |
| **Rat / Rabbit Teratogenicity** | Wistar rat: long-bone dysplasia, hydrops, cleft palate, microphthalmia (30 mg/kg), ↓ live fetuses (3, 10 mg/kg), resorptions (1 mg/kg); Rabbit: **abortions (3, 10 mg/kg), runts (1 mg/kg), fused sternebrae (2 mg/kg), ↑ placental wt (0.75–1 mg/kg)** | Wistar **LOEL 1.0**; Rabbit **NOEL 0.5** | **9.73 mg/d** | **0.06× (EXCEEDED 16×!)** |
| **Dog 3-mo Oral Toxicity** | **↑ Heart weight**, **↓ testes weight**, **↓ prostate weight** (13.5 mg/kg) | **NOEL 1.5** | **48.6 mg/d** | **0.32× (EXCEEDED 3.1×!)** |
| **Rat 3-mo Oral Toxicity** | ↓ BW/food intake, slight hematology shifts, **liver function disturbances** (16.6–17.4 mg/kg) | **NOEL 1.0** | **9.73 mg/d** | **0.06× (EXCEEDED 16×!)** |
| **Ponazuril Comparative Tox** | Higher NOELs: rat 3-mo `11.2`, dog 3-mo `8.3`, rat teratogenicity `30 mg/kg/d`; **no 2-gen repro or carc. studies performed** | — | — | Lower parent tox, **still unvalidated** |
| **EMA Human ADI** | `SF = 500` on rat pre-neoplastic threshold (`1 mg/kg/d`) | **0.002 mg/kg/d** | **0.12 mg/person/d** | **0.0008× (EXCEEDED ~1,265×!)** |
| **hERG / QT / Human DILI / CYP** | **Not characterized** (no human safety package or IND data) | Unknown | — | Critical data gap |

*\*FDA 2005 allometric scaling (`Km`: rat 6, rabbit 12, dog 20, human 37). Spontaneous openFDA veterinary adverse events (n = 11 unvalidated reports: 4 horse, 4 dog, 2 cat, 1 chicken) include death (4), fever (3), ataxia (3), leukopenia NOS (2), agitation/aggression (2), and convulsions (2); causality is unproven and records may involve combo/unapproved use.*

**Regimen Fit Verdict:** **`REJECTED_CLINICAL_SAFETY`**. Even an **intermittent pulse** regimen fails due to (a) the **16.9-day sulfone half-life** turning weekly/monthly pulses into continuous systemic exposure, (b) cumulative uterine/endocrine tumor-promotion & teratogenic/reproductive hazards at HEDs far below predicted target-engaging doses, and (c) lack of any human IND/Phase 1 safety or QT/CYP/DILI foundation.

---

## 5. Commercial Access & Strategic Recommendation

- **CAS / Access:** **`69004-03-1`**; widely sold as an inexpensive **analytical/research chemical and veterinary bulk API** (*Baycox* 2.5%/5% EU/CA/AU Rx). **NOT available OTC for humans**, and FDA explicitly treats unapproved commercial toltrazuril powders/liquids marketed in the US as unapproved new animal drugs.
- **Pipeline Action:** **Do NOT advance toltrazuril or ponazuril** to cellular repurposing, animal longevity, or translational stages. Reserve the observation solely as **structural evidence that triazinones occupy the NLRP3 CRID3/NACHT pocket**, redirecting any medicinal chemistry interest to **already-optimized, NLRP3-selective triazinone scaffolds such as L38 (`PMID:37756547`)** devoid of the `Ar-SCF3` / `phenoxy-phenyl` persistence and endocrine-toxicity liabilities.

### Primary References Cited
- `EMEA/MRL/314/97-FINAL-corr` (`EMA/CVMP/583022/2019`, 1998/2019); `EMEA/MRL/620/99-FINAL` (1999)
- `PMID:37756547` (`DOI:10.1021/acs.jmedchem.3c00696`); `PMID:39637465` (`DOI:10.1016/j.vetpar.2024.110362`)
- `PMID:35114687` (`PDB:7PZC`); `PMID:34687713` (`PDB:7ALV`); `PMID:25686105` (`DOI:10.1038/nm.3806`)
- `PMID:2560189`; `PMID:40744572`; `PMID:37176073`; `PMID:28798905`
- `PMID:29593381`; `PMID:36528088`; `PMID:37863442`; `PMID:36570513`; `PMID:24731142`; `PMID:37593974`; `PMID:38898550`; `PMID:32301131`; `PMID:19746666`; `PMID:19746665`; `PMID:40441282`
- `NCT03383523` (emodepside, false-pos); `NCT00170313`/`NCT00157846`/`NCT00157820`/`NCT00147277`/`NCT00589303` (*Marquis* device, false-pos); `NCT00002027`/`NCT00002278` (diclazuril)