# Tier 1 Primary Scientific Audit: Aficamten (`CHEMBL4847050`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY`)  
**Audit Date:** 2026-12-26 | **Task:** `primary_audit:15pgdh_CHEMBL4847050` | **Regulatory Snapshot:** Approved Prescription NME (`NDA 219083`, **MYQORZO**, US FDA Dec 19, 2025; China NMPA Dec 2025; EU Feb 2026 — superseding the older ChEMBL37 `Phase 3` label).

---

## 1. Executive Summary

Aficamten (CK-3773274 / CK-274; CAS `2364554-48-1`) is a potent, selective, allosteric cardiac myosin ATPase inhibitor approved exclusively under a **mandatory FDA REMS program (`MYQORZO REMS Program`)** with a **Boxed Warning for heart failure due to systolic dysfunction** (`NDA 219083`, effective label `20261117`). Although literature screening confirms **high repurposing novelty** (`0` EuropePMC hits linking aficamten to 15-PGDH/HPGD) and docking places it in the substrate-adjacent hydrophobic cleft of 15-PGDH (`consensus_kcal = -9.968 kcal/mol`), it **fails decisively as a gerotherapeutic repurposing candidate** for three converging reasons:

1. **Unacceptable on-target cardiovascular toxicity:** At therapeutic human exposure (`Cmax,u ≈ 38.8–364.6 nM` at 20 mg QD), aficamten reduces left ventricular ejection fraction (LVEF) by **~2% per 100 ng/mL (`~29.6 nM` unbound)** (`PMID:42101453`). In hypercontractile obstructive HCM (oHCM; baseline LVEF ~75%), 4% of patients still fell to LVEF <50% (lowest **34%**; `NDA 219083` §6.1). In non-HCM older adults (baseline LVEF 55–65%), systemic exposure poses a severe heart-failure risk.
2. **No therapeutic window & long washout:** Even if the naive docking energy translated to a true `Kd ≈ 49–95 nM`, `Cmax,u` directly overlaps the negative-inotropy range. A terminal `t1/2 ≈ 80 h` (~16.7 days to 5× `t1/2` washout) also rules out safe intermittent pulsing.
3. **Suboptimal catalytic anchoring & restricted access:** Reported docking shows only `2` polar contacts with no engagement of catalytic `Ser138` or `Tyr151` (`UniProt P15428`), and the drug is patent-protected, prescription-only, and REMS-restricted (not OTC/generic).

---

## 2. Compound Identity, Regulatory Status & Commercial Access

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| **Name / Codes** | Aficamten / CK-3773274 / CK-274 / **MYQORZO** | `NDA 219083`; `PMID:34606259` |
| **ChEMBL / PubChem / UNII** | `CHEMBL4847050` / CID `139331495` / UNII `B1I77MH6K1` | Task JSON; Wikidata `Q106438207`; OpenFDA |
| **CAS / InChIKey** | `2364554-48-1` / `IOVAZWDIRCRMTM-OAHLLOKOSA-N` | Wikidata `Q106438207` (`P231`, `P235`) |
| **Formula / MW** | `C18H19N5O2` / `337.38 g/mol` (exact mass `337.1539 Da`) | `NDA 219083` §11; Wikidata |
| **IUPAC Name** | `(R)-N-(5-(5-ethyl-1,2,4-oxadiazol-3-yl)-2,3-dihydro-1H-inden-1-yl)-1-methyl-1H-pyrazole-4-carboxamide` | `NDA 219083` §11 |
| **SMILES (verified)** | `CCc1nc(-c2ccc3c(c2)CC[C@H]3NC(=O)c2cnn(C)c2)no1` | Task JSON; matches formula, MW, `(R)` stereocenter |
| **Physicochem (calc./task)** | QED `0.7902`; HBD `1`; Lipinski N+O `7` (`HBA = 5–6`); RotB `4`; Ertl TPSA ≈ `85.8 Å²` | Task JSON; structure calc. |
| **Aqueous Solubility** | Practically insoluble in water & pH 2–9 buffers; sparingly soluble in EtOH/acetone; soluble in NMP | `NDA 219083` §11 |
| **Global Approvals** | **US FDA** (`NDA 219083`, Orphan, NME, Dec 19, 2025; `SUPPL-1` REMS Feb 5, 2026; `SUPPL-2` Nov 13, 2026); **China NMPA** (Dec 22, 2025); **EU** (Feb 2026) | OpenFDA Drugs@FDA; `PMID:41941083`; `PMID:43189393` |
| **Clinical Trials (n=13)** | oHCM: `NCT05186818` (SEQUOIA-HCM, Ph3, n=282), `NCT05767346` (MAPLE-HCM, Ph3, n=175), `NCT04848506` (FOREST-HCM, n=900 cap), `NCT04219826` (REDWOOD-HCM, Ph2), `NCT06116968` (China Ph3), `NCT07023341` (Japan Ph3), `NCT06412666` (pediatric Ph2/3), `NCT07600177` (Ph4 switch); nHCM: `NCT06081894` (ACACIA-HCM, Ph3, n=548), `NCT07846176`; Ph1: `NCT03767855`, `NCT04783766`, `NCT05924815` | ClinicalTrials.gov v2 |
| **Access / OTC / Generic** | **Rx-only branded NME** (5, 10, 15, 20 mg tabs; NDC `82112-105/110/115/120-30`). **NOT OTC, NOT generic.** US dispensing restricted to certified **MYQORZO REMS** pharmacies. Research-grade chemical vendors not live-queried (no catalog/price fabricated). | `NDA 219083` §5.2, §16 |

*API transparency note:* ChEMBL REST endpoints timed out during both pre-fetch and direct audit, and PubChem REST returned HTTP 429; authoritative regulatory, PK, structural, and literature data were retrieved directly from OpenFDA (`NDA 219083`), ClinicalTrials.gov v2, EuropePMC/NCBI PMC full texts, UniProt, RCSB PDB, and Wikidata.

---

## 3. Target Novelty, Structural Assessment & Known Pharmacology

### 3.1 Literature Novelty vs. 15-PGDH (`HPGD`, `UniProt P15428`)
- **Direct 15-PGDH/HPGD query** (`(aficamten OR "CK-3773274" OR "CK-274" OR myqorzo) AND ("15-PGDH" OR "15-hydroxyprostaglandin" OR HPGD)`): **`0` hits** in EuropePMC.
- **Broad aging/PGE2/sarcopenia query**: `39` hits, **`0` direct mentions** of 15-PGDH/PGE2 in title/abstract (narrow PGE2 query returned 1 unrelated TAVR osteosarcopenia review, `PMID:40496387`).
- **Tanimoto novelty**: `max_tanimoto = 0.2262` versus known 15-PGDH inhibitors — chemically novel relative to canonical thienopyridine/quinoxaline chemotypes (`SW033291`, `SW209415`, `SW222746`, `MF-300`).
- **Target biology & class safety caveat**: 15-PGDH ("gerozyme") degrades PGE2 and increases in aged muscle and cartilage; inhibition restores PGE2 and regenerates aged murine muscle (`PMID:33303683`, `PMID:43017731`) and cartilage (`PMID:41308124`, `PMID:43176735`). However, genetic loss/systemic inhibition increases intestinal/colorectal tumorigenesis susceptibility in mouse models via elevated mucosal PGE2, and human HPGD deficiency causes bone/joint/skin anomalies (`PMID:43176735`) — an important on-target liability for chronic gerotherapeutic use.

### 3.2 Docking Pose vs. Crystallographic 15-PGDH Active Site (`PDB: 2GDZ, 8CVN, 8CWL, 8FD8, 9PFL, 9PFM, 12YV`)
- `UniProt P15428` (266 aa) defines the catalytic active site at **`Tyr151`** (proton acceptor), substrate-binding residues **`Ser138`** and **`Gln148`**, and NAD(+) binding motifs (`12–20, 36–37, 63–65, 91, 151–155, 186–188`).
- Aficamten's docking pose (`consensus = -9.968 kcal/mol`; `conf1 = -10.159`, `conf2 = -9.776`; `16` contacts, `2` polar) touches: `LEU139_A, ALA140_A, GLN148_A, GLY184_A, PHE185_A, ILE190_A, LEU191_A, ILE194_A, MET213_A, NAD302_A`.
- **Structural critique**: These residues genuinely line the canonical PGE2/SW033291 pocket — `Ala140`/`Phe185`/`Leu191` form the aromatic/hydrophobic clamp stacking SW033291's thiopyridyl ring, `Leu139`/`Met213` line the C2–C7 groove, and `Gln148` orients substrate/inhibitor (`PMID:34641449`). However, **`Ser138` and `Tyr151` are absent from the reported contacts**, whereas tight-binding reference inhibitors engage `Ser138`/`Tyr151`/`Gln148`: **`(R)-SW033291`** (`Ki,app ≈ 0.1 nM`; `PMID:26068857`, `PMID:43176735`), **`SW222746`** (`IC50 = 3 nM`; PDB `8CWL`), and **`MF-300`** (`IC50 = 1.6 nM`; `PMID:43176735`). Thus, aficamten's score likely reflects **hydrophobic cavity packing** adjacent to NAD(+) rather than true catalytic inhibition.

### 3.3 Known On-Target Pharmacology (Cardiac Myosin)
Aficamten was optimized from an indoline hit via an indane scaffold (`PMID:34606259`) as an allosteric, reversible cardiac myosin ATPase inhibitor that slows nucleotide turnover without sequestering myosin heads along the thick filament (`PMID:41421020`, `PMID:42474263`). Because ChEMBL timed out and `PMID:34606259` is paywalled, no unverified cell-free myosin `IC50` number is asserted here. Directly verified *ex vivo* potency shows **0.1–1 µM** aficamten suppresses contraction amplitude and `Fmax` in intact canine and permeabilized rat/canine LV cardiomyocytes, attenuating length-dependent Ca²⁺ sensitization at **0.1–0.2 µM** (`PMID:42362932`). Critically, human PK/PD modeling (`PMID:42101453`) shows **`~2%` LVEF reduction per `100 ng/mL` (`~29.6 nM` unbound)** of `Cavg,24` (halving Valsalva LVOT-G at `164 ng/mL` and LVEF at `2,219 ng/mL`).

---

## 4. Quantitative Human Oral PK, Metabolism & Free-Concentration Math

**Oral Delivery Assessment:** Human absolute oral bioavailability (`%F`) is **unknown** (`NDA 219083` §12.3); preclinical `%F` spans **41% (monkey) to 98% (mouse)** with high Caco-2 permeability (`PMID:39102472`). Despite practical water insolubility, tablet formulation with sodium lauryl sulfate achieves rapid (`Tmax = 1.5–2.0 h`), dose-proportional (1–75 mg SD; 5–20 mg QD), food-independent systemic exposure with low interindividual variability (`CL/F` CV `28.7%`; `PMID:40820573`). **No phytosome, liposomal, or sublingual rescue formulation is required.**

**Metabolism & First-Pass:** Hepatic oxidative clearance dominates via redundant CYPs (`PMID:41784061`): **`CYP2C9` (`fm = 54%`)**, **`CYP2D6` (`fm = 21%`)**, **`CYP3A` (`fm = 21%`)**, and **`CYP2C19` (`fm = 3%`)**. Major circulating inactive metabolites are monohydroxylated **M1a (`CK-3834282`, ~56% of parent; 10.5% radioactivity AUC)**, **M1b (`CK-3834283`, ~103% of parent; 36.4% AUC)**, and **M5** (O-glucuronide of M1a, 10.3% plasma AUC; 8.02% dose in urine — secondary Phase II UGT conjugation, no major direct parent glucuronidation/sulfation; `PMID:39257068`). Total `[14C]` recovery is **89.7%** (57.7% feces, major reductive oxadiazole ring-cleaved imidamide **M18 = 44.1%**, unchanged ~5.1% per FDA label; 32.0% urine, unchanged 0.06%–0.554%).

| PK / Exposure Parameter | Human Value (Verified) | Free Conc. Math (`MW = 337.38`, `fu = 0.10`*) | Source |
| :--- | :--- | :--- | :--- |
| **Therapeutic Dose** | 5–20 mg PO QD (echo-titrated; 46% on 20 mg at Wk 24) | — | `NDA 219083` §2.2, §14 |
| **Oral `%F` / Food Effect** | Human `%F`: unknown (animal 41–98%); food: no effect | — | `NDA 219083` §12.3; `PMID:39102472` |
| **PPB / `B:P` / `Vd`** | ~90% bound (`fu = 0.104` in vitro); `B:P = 0.94`; `Vd = 313 L` (`Vc/F=18.1`, `Vp/F=295 L`) | — | `NDA 219083` §12.3; `PMID:39102472`; `PMID:40820573` |
| **`Tmax` / `t1/2` / `CL/F`** | `1.5–2.0 h` / **`~80 h`** (99.6 h mass balance) / **`2.6 L/h`** (`RA = 4.6–4.8×`; SS ~17 d; peak:trough `1.2`) | 5× `t1/2` washout ≈ **16.7 days** | `NDA 219083` §12.3; `PMID:39257068` |
| **CNS / BBB Penetration** | Not disclosed (`Kp,uu` unknown); TPSA `85.8 Å²`, HBD `1`, non-sensitive transporter substrate | Unverified CNS exposure | `NDA 219083` §12.3 |
| **5 mg QD SS (Healthy MAD)** | GeoMean `Cmax,ss = 69.0 ng/mL`; `Cavg,ss = 55.0 ng/mL` (`AUCtau = 1,320 ng·h/mL`) | `Cmax,u = 20.5 nM`; `Cavg,u = 16.3 nM` | `PMID:36061336` |
| **10 mg QD SS (Healthy MAD)** | GeoMean `Cmax,ss = 141.2 ng/mL`; `Cavg,ss = 109.7 ng/mL` (`AUCtau = 2,632 ng·h/mL`) | `Cmax,u = 41.9 nM`; `Cavg,u = 32.5 nM` | `PMID:36061336` |
| **5 mg QD SS (Chinese MD)** | Mean `Cmax,ss = 121.9 ng/mL` | `Cmax,u = 36.1 nM` | `PMID:37680714` |
| **20 mg QD SS (oHCM SEQUOIA)** | Observed `Cmax` range: **`131–1,230 ng/mL`** | **`Cmax,u = 38.8–364.6 nM`** (`0.039–0.365 µM`) | `PMID:40200648` |
| **50 mg SD (TQT Supratherap.)** | Peak `298.3 ng/mL`; max **`1,660 ng/mL`** | Peak `88.4 nM`; max **`492.0 nM`** | `PMID:40200648` |
| **Naive Docking `Kd` (15-PGDH)** | `ΔG = -9.968 kcal/mol` (`conf1/2`: `-10.159/-9.776`) | **`49.4 nM`** (298 K; range `35.8–68.3 nM`) / **`94.7 nM`** (310 K) | Thermodynamic conversion (unvalidated; ±1.5–2.5 kcal/mol error) |
| **Free Ratio `Cmax,u / Kd_theory`** | 20 mg QD oHCM vs. predicted 15-PGDH `Kd` | **`0.79–7.38×`** (298 K) / **`0.41–3.85×`** (310 K) | Direct overlap with LVEF-lowering exposure |

*\*Using FDA label rounded `fu = 0.10`; exact in vitro `fu = 0.104` (`PMID:39102472`) increases free values by +4% (e.g., 20 mg QD `Cmax,u = 40.4–379.2 nM`).*

**Free-Concentration Verdict:** At doses that theoretically reach `0.4–7.4×` of the unvalidated docking `Kd` for 15-PGDH, aficamten **is already driving maximal dose-limiting cardiac myosin inhibition** (`~2%` LVEF drop per `29.6 nM` unbound `Cavg`). If true wet-lab 15-PGDH `IC50` is actually >1 µM (likely given absent `Ser138`/`Tyr151` polar anchors), achieving target engagement would require **lethal systolic depression**.

---

## 5. Comprehensive Clinical Safety & Toxicology Matrix

| Domain | Verified Evidence & Quantitative Finding | Risk Rating | Source |
| :--- | :--- | :--- | :--- |
| **Boxed Warning / REMS** | **WARNING: RISK OF HEART FAILURE** (systolic dysfunction); mandatory **MYQORZO REMS Program**, baseline & serial echos; avoid if LVEF <55%; hold if LVEF <40% | **CRITICAL (DISQUALIFYING)** | `NDA 219083` Boxed Warning, §5.1–5.2 |
| **Systolic Dysfunction (LVEF)** | SEQUOIA-HCM (24 wk): LVEF `-7%` vs `-2%` placebo; **`5/142 (4%)` LVEF <50% (range 34–49%)**. FOREST-HCM (352 PY): **`10/296 (3.4%)` LVEF <50%**, `7 (2.4%)` new AF. Healthy SAD halted at 75 mg (chest pain, ↓LVEF). | **CRITICAL** | `NDA 219083` §6.1; `PMID:41780565`; `PMID:36061336` |
| **Hypertension / Hemodynamics** | SEQUOIA-HCM: hypertension **`8%` vs `2%`** (SBP ≥160 mmHg: `16%` vs `8%`). MAPLE-HCM: **`15%` vs `3%`** (SBP ≥160: `27%` vs `14%`). | **MODERATE–HIGH** | `NDA 219083` §6.1 |
| **hERG / QTc Prolongation** | ICH E14 TQT (`n=34`, 50 mg SD; parent ≤1,660 ng/mL, M1a ≤213, M1b ≤343 ng/mL): **`ΔΔQTcF = -1.82 ms`** (90% CI `-3.43, -0.214`); upper 90% CI `<10 ms` throughout. | **LOW (CLEAN)** | `PMID:40200648`; `NDA 219083` §12.2 |
| **DILI / Hepatic / Renal** | No hepatotoxicity signal in Ph3 or Child-Pugh A/B PK study; eGFR ≥30 mL/min safe without adjustment (Child-Pugh C / eGFR <30 unknown). | **LOW** | `PMID:39907965`; `NDA 219083` §12.3 |
| **Carcinogenicity / Genotox** | Negative 26-wk rasH2 mouse (2 mg/kg/d) & 2-yr SD rat (3 mg/kg/d; **4× MRHD free AUC**). Negative Ames & in vivo rat micronucleus/comet. No fertility impairment. | **LOW** | `NDA 219083` §13.1 |
| **Teratogenicity / Repro** | Rat EFD/PPND: **kinked/bent tail malformations**, post-implantation loss & ↓offspring viability at **≥4–5× MRHD free AUC** (NOAEL 3× EFD / 1× PPND); detected in rat pup plasma. | **MODERATE–HIGH** | `NDA 219083` §8.1–8.2 |
| **Victim DDIs / Pharmacogen.** | **Contraindicated:** rifampin (`AUC ↓79%`). Severe ↑exposure (HF risk!): **fluconazole (`↑278%`)**, **fluvoxamine (`↑116%`)**, sulfaphenazole (`↑113%` PBPK), **voriconazole (`↑94%`)**, carbamazepine (`↓51%`, rebound risk on stop). Polymorphic `CYP2C9` (`fm=54%`). | **HIGH** | `NDA 219083` §4, §7.1, §12.3; `PMID:41784061`; `PMID:42928782` |
| **Perpetrator DDIs** | Weak P-gp inhibition (dabigatran `AUCinf ↑26%`). No clinically relevant inhibition/induction of CYP1A2/2B6/2C8/2C19/2D6/3A4 or BCRP/OCT/OAT/OATP/MATE. | **LOW** | `NDA 219083` §12.3; `PMID:41784061` |

---

## 6. Regimen Fit, Final Verdict & Medicinal Chemistry Follow-Up

- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`**
  - *Why not `CHRONIC_DAILY_CANDIDATE`?* FDA **Boxed Warning (heart failure)**, **mandatory REMS**, LVEF reduction even in hypercontractile oHCM (down to 34%), hypertension risk, severe multi-CYP DDI liability (e.g., fluconazole `↑278%`), and embryo-fetal malformations at 4–5× MRHD free AUC make aficamten fundamentally unsuitable for chronic daily geroprotection in normocontractile aging adults.
  - *Why not `INTERMITTENT_PULSE_ONLY`?* With **`t1/2 ≈ 80 h`**, a single dose requires **~16.7 days** for ~97% washout, preventing rapid reversal of systolic dysfunction during intercurrent infection or arrhythmia, while **zero selectivity window** exists between cardiac myosin inhibition and hypothetical 15-PGDH binding.
- **Potential Scaffold Caveat (Non-Repurposing Only):** Aficamten itself **must NOT be advanced** for 15-PGDH / sarcopenia / longevity repurposing. Only if an inexpensive cell-free human 15-PGDH (`P15428`) enzymatic assay (with NAD+/NADH titration & orthogonal SPR) unexpectedly confirmed sub-µM inhibition could medicinal chemists consider the `(R)-5-(5-ethyl-1,2,4-oxadiazol-3-yl)indane` core as a *starting point* strictly contingent on **completely eliminating cardiac myosin ATPase inhibition** (and introducing polar anchors to `Ser138`/`Tyr151`).
- **Key Unresolved Gaps:** (1) No experimental 15-PGDH `IC50`/`Ki` data; (2) exact cell-free cardiac myosin ATPase `IC50` unretrieved (ChEMBL timeout/paywall); (3) human absolute `%F` and CNS `Kp,uu` unknown; (4) long-term oncological risk of systemic 15-PGDH inhibition unresolved.