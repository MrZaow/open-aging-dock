# Tier 1 Primary Audit — Ursolic Acid (`BROAD_04571`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen & Safety Fit:** `INTERMITTENT_PULSE_ONLY` *(applies to IV/bioenhanced regimens reaching µM exposure, due to hepatic DLT & DDI risk; unformulated oral OTC 300–450 mg/d is well tolerated over 2–12 w but profoundly sub-therapeutic systemically, precluding `CHRONIC_DAILY_CANDIDATE` status for direct NLRP3 inhibition).*

## 1. Identity & Physicochemistry
| Parameter | Value | Source |
| :--- | :--- | :--- |
| Name / IDs | (+)-Ursolic acid (`BROAD_04571`, `CHEMBL169`, CID `64945`, CAS `77-52-1`) | Task JSON; PubChem; ChEMBL |
| Regulatory / Phase | Max Phase 2 (`CHEMBL169`); not FDA-approved (Drugs@FDA 404); OTC dietary supplement | ChEMBL; openFDA |
| Formula / MW / InChIKey | `C30H48O3` / `456.71 g/mol` / `WCGUUGGRBIKTOS-GPOJBZKASA-N` (input SMILES matches CID `64945`) | PubChem; ChEMBL |
| Physchem / Druglikeness | `XLogP=7.3` (`ALogP=7.09`), `TPSA=57.5 Å²`, `HBD=2`, `HBA=3`, `RB=1`, `QED=0.4141`, Ro5=1 | PubChem; ChEMBL |
| Solubility / BCS | `<5.64 µg/mL` (`<12.3 µM`); **BCS Class IV** (low solubility & permeability) | `PMID:41706170`; `PMID:32926628` |

## 2. Docking Pose, Novelty & Analog SAR vs. NLRP3 (`UniProt: Q96P20`)
- **Pose & Pocket Mapping:** Consensus `-9.587 kcal/mol` (`conf1: -9.667`, `conf2: -9.508`), `max_tanimoto=0.1217`, `7` contacts (`2` polar), MD `STABLE_BINDER` (`RMSD=2.834 Å`, `E_int=-35.68 kcal/mol`). Residues (`ALA227_A, ALA228_A, ARG351_A, ARG578_A, GLN624_A, GLU629_A, LEU628_A, PHE575_A, PRO352_A, SER626_A`) map to the canonical **CRID3/MCC950 allosteric cleft** bridging NACHT subdomains and transition LRR (`PDB:7PZC`, 3.9 Å, CRID3/`8GI`, `PMID:35114687`; `PDB:7ALV`, 2.835 Å, `RM5`; mechanism `PMID:31086327`).
- **Scoring Caveat:** Empirical docking rewards rigid hydrophobic polycycles (`RB=1`, `XLogP=7.3`). Nominal Van 't Hoff conversion (`298.15 K`, `RT=0.5925 kcal/mol`) gives **`Kd,app=93.9 nM`** (`82.0–107.3 nM`), strictly a theoretical ceiling, not an experimental `Kd`.
- **Pathway Novelty (LOW — Extensively Published):** EuropePMC finds **29** title/abstract hits for UA+NLRP3 (19 UA-titled), all acting **indirectly** via upstream axes: **NOX4/ROS/NLRP3** (`PMID:34530693`, `PMID:42834206`), **NOX2/NLRP3** (`PMID:36252479`, `PMID:39500482`), **NF-κB/NLRP3/GSDMD** (`PMID:32745911` [`5 µM`], `PMID:32982435`, `PMID:37834220`, `PMID:37807970`, `PMID:40717974`, `PMID:41637437`), **SUMO1 stabilization** (`PMID:38810552`), **DECR1 degradation** (`PMID:42034130`), and **RIPK3** (`PMID:39729923`).
- **Direct Binding Gap & Paradox:** `CHEMBL169` has **0** NLRP3 bioactivities (vs. `1,069` pChEMBL rows on `CHEMBL1741208`; top refs `CHEMBL5419955` `IC50=0.07 nM`, `NT-0796`/`CHEMBL5409389` `IC50=0.32 nM`). No SPR, ITC, MST, CETSA, DARTS, or ATPase `IC50`/`Ki` proves direct NACHT engagement; notably, chemoproteomic probe `AM-UA` pulled down **`CASP3`**, not NLRP3 (`PMID:33028983`). Paradoxically, UA *activated* NLRP3/IL-1β in A498 cells (MCC950-reversible, `PMID:32934737`), and aggregated UA induced IL-1β via CD36/ROS/caspase-1 in resting macrophages (`PMID:17404266`).
- **Analog SAR:** Close triterpenes also act upstream rather than via proven NACHT binding: betulinic acid→`hnRNPA2B1` (`PMID:39887250`), celastrol→`Hsp90–NLRP3` (`PMID:38874810`), `3β,23-dihydroxy-12-ene-28-ursolic acid`→PI3K-AKT-mTOR/ROS (`PMID:35047046`), asiatic acid→PPARγ (`PMID:29156799`).

## 3. ChEMBL Polypharmacology (`CHEMBL169`, `301` pChEMBL Rows)
| Target (`ID`) | Potency | Citation | Note |
| :--- | :--- | :--- | :--- |
| NLRP3 (`CHEMBL1741208`) | **0 records** | ChEMBL | Unproven directly |
| RORγt (`CHEMBL1741186`) | `IC50=0.75 nM`* / `130–1,060 nM` | `CHEMBL5338779`*; `PMID:24704616` | Th17 confounder |
| PLA2 group II (`CHEMBL612545`) | `IC50=2.5 nM` | `CHEMBL1146794` | Anti-inflammatory confounder |
| SENP1 (`CHEMBL1909484`) | `IC50=6.4 nM` | `PMID:35247754` | SUMO link (`PMID:38810552`) |
| NF-κB p65 (`CHEMBL5533`) | `IC50=31 nM` | `PMID:30057155` | Priming-pathway confounder |
| CES1A1 (`CHEMBL2265`) | `IC50=100 nM` | `PMID:32951423` | Ester-prodrug DDI |
| RECQ1 (`CHEMBL1293236`) | `158.5 nM` | `CHEMBL1201862` | qHTS off-target |
| TGR5 (`CHEMBL5409`) | `EC50=1.1–1.43 µM` | `PMID:38691888`; `PMID:19911773` | Bile-acid signaling |
| WI-38 cytotoxicity (`CHEMBL612558`) | `IC50=1.8 µM` (48 h) | `PMID:15730243` | Normal human fibroblast tox |
| 11β-HSD1 / AKR1B10 | `IC50=1.9 µM` / `Ki=2.0 µM` | `CHEMBL1156911` / `CHEMBL2163317` | Endocrine/metabolic |
| OATP1B1 / OATP1B3 | `IC50=6.07–6.25` / `11.5 µM` | `PMID:24736980`; `PMID:23571415` | Hepatic uptake DDI |
| HepG2 cytotoxicity (`CHEMBL395`) | `IC50=15.0–68.8 µM` | `CHEMBL2146453`–`1795221` | `2.0×` vs. IV MTD `Cmax` |
| Aromatase (`CHEMBL1978`) | `IC50=32 µM` | `CHEMBL1156709` | Weak endocrine |

*\*Verify control mapping in `CHEMBL5338779` (`PMID:37172324` abstract omits UA).*

## 4. ADME, Oral Bioavailability & Free-Concentration Math
- **Oral `%F` & Efflux:** Rat `%F < 0.01%` (`CHEMBL3864152`/`PMID:27769622`: IV `0.5 mg/kg` `Cmax=827.7 nM` vs. PO `25 mg/kg` `4.16 nM`; ratio `0.010%`); reviews cite `<3%` (`PMID:41706170`). Caco-2 `Papp=2.7×10⁻⁶ cm/s` (`PMID:21798330`); **P-gp** substrate (`PMID:24072817`) and **BCRP** inhibitor (`PMID:26960302`). At `300 mg` PO in `250 mL`, theoretical gut conc is `2,627 µM` (solubility-capped `~12.3 µM`).
- **First-Pass Metabolism:** Major **UGT1A3** (`Km=2.58 µM`, `Vmax=0.72 nmol/min/mg`) & **UGT1A4** (`Km=4.66 µM`, `Vmax=1.00`) O-glucuronidation in HLMs (`Km=3.29 µM`) & HIMs (`Km=3.74 µM`, `PMID:27474355`; note negligible conjugation in Caco-2 `PMID:21798330`). Minor **CYP3A4** (`Km=179 µM`) / **CYP2C9** (`Km=136 µM`, `PMID:32628284`). In vivo **epoxidation** yields electrophilic epoxy-UA (`PMID:33028983`).
- **Protein Binding (`fu`) — DATA GAP:** No human equilibrium-dialysis `fu` found. BSA fluorescence quenching gave single-site `Ka=8.4×10³ M⁻¹` at 310 K (`PMID:24548018`; `fu≈0.17` floor at `600 µM` HSA — unreliable underestimate for `XLogP=7.3` acid). Sensitivity analysis spans `fu=0.05`, **`0.01` (`99%` bound, primary)**, and `0.001`.
- **BBB & Delivery:** No human CSF/`Kpuu,brain` data; ionized C-28 acid + P-gp efflux predict negligible oral CNS exposure (preclinical brain targeting uses intranasal vesicles `PMID:30119233` or NPs `PMID:37100267`). Bioenhancement: phospholipid complexes raise rat `AUC` `4.1–8.5×` (`PMID:31544585`, `PMID:30767678`), UA+piperine `5.8×` (`PMID:32926628`), prodrug `NX-201` `~200×` (`PMID:27769622`), and curcumin co-dosing boosted human serum UA `16×` (`PMID:39262660`).

| Human Regimen (Source) | Total `ng/mL` | Total `nM` | `Cmax,u` (`fu=0.05 / 0.01 / 0.001`, nM) | `Cmax,u / Kd_nom` (`93.9 nM`, `fu=0.01`) | `Cmax,u / 5 µM` cell (`fu=0.01`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Oral lipid UA `300 mg/d` alone, 14 d (`PMID:39262660`) | `2.7` | `5.91` | `0.30 / 0.059 / 0.006` | **`0.0006×`** | **`0.00001×`** |
| Oral lipid UA `300 mg/d` + curcumin `1.2 g/d` (`PMID:39262660`) | `43.8` | `95.9` | `4.80 / 0.96 / 0.096` | **`0.010×`** | **`0.00019×`** |
| IV nanoliposome `37 mg/m²` SD (`PMID:23319864`) | `1,835` | `4,018` | `201 / 40.2 / 4.02` | `0.43×` | `0.008×` |
| IV nanoliposome `74 mg/m²` SD (`PMID:23319864`) | `2,865` | `6,273` | `314 / 62.7 / 6.27` | `0.67×` | `0.013×` |
| IV nanoliposome `98 mg/m²` **MTD** (`PMID:23319864`) | `3,457` | `7,569` | `378 / 75.7 / 7.57` | **`0.81×`** | **`0.015×`** |
| IV liposome `74 mg/m²` D1 / D14 (`PMID:25866811`) | `1,589 / 1,211` | `3,479 / 2,652` | `174/133` ; `34.8/26.5` ; `3.5/2.7` | `0.37× / 0.28×` | `0.007× / 0.005×` |
| IV liposome `74 mg/m²` D14 `Cav / trough` (`PMID:23319864`) | `196 / 7.31` | `429 / 16.0` | `21.5/0.80` ; `4.29/0.16` ; `0.43/0.016` | `0.046× / 0.002×` | `0.0009× / 0.00003×` |

IV MTD PK (`98 mg/m²`, `4-h` infusion, `PMC3540956`): `t1/2=3.90±2.08 h`, `CL=9.94 L/h/m²`, `Vd=55.4 L/m²`, `AUC0–∞=9,971 ng·h/mL`, linear (`r=0.999`), no accumulation D1→D14. Oral UA sits `~100–1,600×` (`fu=0.01` vs. `Kd,nom`) and `~85,000×` (vs. `5 µM` cell assays) below target coverage.

## 5. Clinical Trials, Safety & DDI Matrix
**Trials:** `NCT04421716` (Early Ph1, N=18, `PMID:39262660`, no G3–4 AEs); `NCT02401113` (Ph2/3, N=54, loquat `50.9 mg` UA/d ×12 w, `PMID:27999607`, female grip `P=0.047`); `NCT07562698` (N=105, apple phospholipid UA `200/400 mg/d`, completed Aug 2026, no results); `NCT02702947` (Ph4 BPH, *Prunus domestica*); `NCT03216876` (PSC, withdrawn feasibility); `NCT04403568` (prostate, withdrawn N=0). Oral RCTs at `400 mg/d ×8 w` showed no TNF-α/IL-6/IL-10 shift (`PMID:34799219`) or strength gain (`PMID:32593524`); `450 mg/d ×8 w` (`PMID:34330458`); `3 g` single dose (`PMID:27331824`).

| Domain | Finding / Quantitative Data | Risk | Source |
| :--- | :--- | :---: | :--- |
| IV Liposome DLTs | **MTD=`98 mg/m²`**; DLTs at `74–130 mg/m²`: **hepatotoxicity (G3 AST/ALT, G2 GGT 14%) & G3 diarrhea** (`Cmax`/AUC-correlated); G1–2 nausea, distention, rash | **HIGH (IV)** | `PMID:23134084`; `PMID:23319864`; `PMID:25866811` |
| Oral Safety | No G3–4 AEs at `300–450 mg/d` ×2–12 w (low systemic exposure) | LOW (oral) | `PMID:39262660`; `PMID:27999607` |
| Reactive Metabolite | Epoxy-UA irreversibly alkylates CASP3 Cys163 (despite oral hepatoprotection via NRF2/BSEP, `PMID:37812240`) | MODERATE | `PMID:33028983` |
| hERG / QT | **0** ChEMBL `CHEMBL240` records; **0** patch-clamp studies (preclinical cardioprotection `PMID:41412262`) | **DATA GAP** | ChEMBL; EuropePMC |
| Genotox / Dev Tox | Non-genotoxic (V79/lymphocytes; V79 `IC50=224.9 µM`); **rat NOAEL `>1,000 mg/kg/d`** | LOW | `PMID:27461151`; `PMID:32649969` |
| Cytotoxicity | WI-38 `IC50=1.8 µM` (`0.24×` IV MTD `Cmax`); HepG2 `15.0–68.8 µM` (`2.0×` margin) | **MOD–HIGH** | `PMID:15730243`; ChEMBL |
| UGT DDI | Competitive **UGT1A3** (`IC50=0.391 µM`, `Ki=0.185 µM`; **`Cmax,tot/Ki=40.9×`**) & **UGT1A4** (`IC50=2.65 µM`, `Ki=1.33 µM`) | **HIGH** | `PMID:27600106` |
| CYP / PXR DDI | Weak direct CYP (`CYP2C19 IC50/Ki=119.7/80.3 µM`, `PMID:15043991`; `CYP3A4/2D6 >212 µg/mL`, `PMID:26657265`); conflicting **hPXR** agonist (`EC50=10.77 µM`, `PMID:28288941`) vs. antagonist (`PMID:29157826`) | MODERATE | Cited PMIDs |
| Transporter DDI | **OATP1B1 `IC50=6.07–6.25 µM`** (`Cmax,tot/IC50=1.21×`), **OATP1B3 `11.5 µM`**, **BCRP** inhibition; rat rosuvastatin AUC `>2×` | **HIGH** | `PMID:24736980`; `PMID:21717139`; `PMID:26960302` |

## 6. Access & Decisive Next Steps
- **Access:** Abundant dietary triterpene (apple peel, loquat, rosemary; CAS `77-52-1`), widely sold **OTC** (`200–450 mg` supplements) and via PubChem CID `64945` vendors; **not** FDA/EMA-approved.
- **Go/No-Go Experiments:** (1) SPR/ITC/MST + purified NLRP3 ATPase `IC50`/`Ki` and CETSA vs. MCC950; (2) human equilibrium-dialysis `fu` and **hERG patch-clamp `IC50`**; (3) oral phytosome PK readout (`NCT07562698`). Oral benignity rules out `REJECTED_CLINICAL_SAFETY`, while unproven direct binding, massive oral `Cmax,u` deficit, and IV hepatotoxicity/DDI liabilities preclude `PROMISING_NOVEL`.