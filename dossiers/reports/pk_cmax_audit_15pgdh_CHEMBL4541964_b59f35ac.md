<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4541964 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical Pharmacokinetics & Target-Engagement Audit: Zatolmilast (`CHEMBL4541964`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict: `PK_LOW_EXPOSURE`** *(with severe on-target PDE4D pharmacological confounding and an emesis ceiling that precludes dose escalation to reach typical 100 nM–10 µM target potencies)*

---

## 1. Executive Summary & Chemical Identity

**Zatolmilast** (**BPN14770**, compound **28** in Gurney et al. 2019; `CHEMBL4541964`; CAS `1606974-33-7`) is an investigational, first-in-class, orally bioavailable, primate-selective negative allosteric modulator (NAM) of phosphodiesterase-4D (**PDE4D**, `CHEMBL288`), developed by Tetra Therapeutics / Shionogi. It is **not FDA- or EMA-approved** (no prescribing label or DailyMed monograph exists); it holds EU Orphan Medicinal Product designation `EU/3/24/2906` (21 Mar 2024, Shionogi B.V., Fragile X syndrome [FXS]) plus FDA Fast Track, Rare Pediatric Disease, and Orphan Drug designations. In May 2026, Shionogi reported that both pivotal Phase 3/2b FXS trials (**EXPERIENCE-301**, `NCT05358886`; **EXPERIENCE-204**, `NCT05163808`) missed their primary endpoint (NIH-TCB CCC at Week 13), though the drug was generally well tolerated and the adult study showed a caregiver-reported NRS secondary signal; the 4-year open-label extension (**EXPERIENCE-302**, `NCT05367960`) continues.

Although computational docking/MD scored zatolmilast favorably inside the human **15-hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH / HPGD; UniProt `P15428`)** substrate pocket (`consensus = −10.36 kcal/mol`, `STABLE_BINDER`, mean RMSD `1.787 Å`, interaction energy `−31.91 kcal/mol`, QED `0.5974`, max Tanimoto `0.2027`), **zero experimental 15-PGDH bioactivity data exist** in ChEMBL or EuropePMC (`0` hits). Critically, zatolmilast is an intensely albumin-bound phenylacetic acid (`aLogP = 5.64`, **human PPB `99.5%–99.8%`**, `fu = 0.002–0.005`). At clinically tolerated oral doses (**25 mg BID**), unbound peak plasma exposure is only **`4.46 nM`** (single dose) to **`~8.48 nM`** (estimated steady state) at `fu = 0.005`—or `1.78–3.39 nM` at `fu = 0.002`—leaving an **11.8× to 2,242× shortfall** relative to hypothetical 15-PGDH `IC50` values of `100 nM–10 µM`. Meanwhile, those exact single-digit nanomolar free concentrations already engage **PDE4D7** (`IC50 = 7.8 nM`, `~1.09×` at steady state) and **PDE4D3** (`IC50 = 7.4 nM`), creating an inescapable pharmacological confound and dose-limiting emesis ceiling (`Cmax,total ≈ 1,500 ng/mL`).

| Identifier / Property | Verified Value | Source |
| :--- | :--- | :--- |
| **INN / Codes** | Zatolmilast / BPN14770 / BPN-14770 / Cpd **28** | `CHEMBL4541964`; `PMID:31013090` |
| **CAS / InChIKey** | `1606974-33-7` / `LTSUMTMGJHPGFX-UHFFFAOYSA-N` | ChEMBL / public registry |
| **IUPAC Name** | 2-[4-[[2-(3-chlorophenyl)-6-(trifluoromethyl)pyridin-4-yl]methyl]phenyl]acetic acid | Verified SMILES / ChEMBL |
| **Formula / MW** | `C21H15ClF3NO2` / **`405.80 Da`** | `CHEMBL4541964` |
| **SMILES** | `O=C(O)Cc1ccc(Cc2cc(-c3cccc(Cl)c3)nc(C(F)(F)F)c2)cc1` | Task / ChEMBL |
| **Physicochem** | `aLogP = 5.64`, `TPSA = 50.19 Å²`, `HBA = 2`, `HBD = 1`, `RTB = 5` | `CHEMBL4541964` |
| **Aqueous Solubility** | `95,000 nM` (`95 µM`, kinetic, pH 7.4 PBS, 1 h) | `CHEMBL4397248` |
| **Regulatory Status** | Phase 3 (not approved); EU Orphan `EU/3/24/2906` | Shionogi / EMA / CT.gov |
| **PDE4D Complex PDB** | `6NJJ` (humanized/catalytic-UCR2 complex) | `PMID:31013090` (`PMC7444661`) |

---

## 2. Human & Preclinical Pharmacokinetic Parameter Table

*Data transparency note: Because zatolmilast is unapproved and Phase 1 trials (`NCT02648672`, `NCT02840279`) have not posted numerical PK tables on ClinicalTrials.gov (`hasResults = false`), human parameters synthesize peer-reviewed trial disclosures (`PMID:33927413`, `PMID:39488698`), a Child Neurology Society meeting abstract for adolescent single-dose 25 mg PK, and preclinical ADME from Gurney et al. 2019 (`PMID:31013090`), Zhang et al. 2018 (`PMID:30131563`), and Kang et al. 2023 (`PMID:37525115`).*

| PK Parameter | Value (Human / Preclinical) | Data Tier & Primary Source |
| :--- | :--- | :--- |
| **Standard Oral Dose** | Adults: **25 mg PO BID** (10 mg BID also tested in AD); Adolescents `<43 kg`: **15 mg PO BID** | Phase 2/3 protocols: `NCT03569631`, `NCT03817684`, `NCT05358886`, `NCT05163808` |
| **Phase 1 Dose Range** | SAD up to **100 mg** (single); MAD **10, 20, 40 mg BID × 7 d** (elderly); PET blocking **50 mg** | `NCT02648672`, `NCT02840279`, `NCT03030105`, `NCT03861000` |
| **Oral Bioavailability (`%F`)** | **Human: ND** (no IV study disclosed). **Preclinical:** Mouse **70–82%**, Rat **80–100%**, Dog **80–100%**.* | `PMID:31013090` (`CHEMBL4397251/8/9`); `PMID:30131563` |
| **Food Effect** | High-fat meal delays `Tmax` and lowers `Cmax` by ~**40%**; total `AUC` largely unchanged | Secondary Phase 1 summary (not yet in FDA label) |
| **`Tmax` (oral, fasted)** | **2.1 h** (adolescent FXS, 25 mg SD); **2.0 ± 1.7 h** (mouse, 10 mg/kg PO) | CNS meeting abstract; `PMID:37525115` Table 3 |
| **Dose Proportionality** | Linear / near dose-proportional across **5–100 mg** SD (slight supra-proportionality at 100 mg) | Clinical Phase 1 disclosures |
| **Peak Plasma `Cmax,total`** | **362 ng/mL (`892 nM`)** mean at 25 mg SD (up to **377 ng/mL / `929 nM`**); target `Cmin` ~**100 ng/mL (`246 nM`)**; **~1,500 ng/mL (`3,696 nM`)** emesis/nausea threshold | CNS abstract; `PMID:33927413` rationale |
| **Est. Steady-State `Cmax,ss`** | **~688 ng/mL (`1,695 nM`)** at 25 mg BID (derived: `Rac ≈ 1.9×` for `t1/2 = 11–13 h`, `τ = 12 h`) | Derived estimate (1st-order superposition) |
| **Exposure (`AUC0-tlast`)** | **2,101 ng·h/mL** (25 mg SD, adolescent FXS) → implied `Cavg,12h ≈ 175 ng/mL` (`431 nM`) | CNS meeting abstract |
| **Half-life (`t1/2`)** | Human: **11–13 h** (8–10 h cited from mouse in `PMID:39488698`); Mouse: **6.35 h IV / 10–20.4 h PO** | Phase 1 disclosures; `CHEMBL4397252`; `PMID:37525115` |
| **Plasma Protein Binding (`PPB`)** | **99.5%–99.8%** across human, dog, rat, mouse (`fu = 0.005–0.002`; mouse direct `fu = 0.0026`) | `PMID:31013090` (`CHEMBL4397216–4397219`); `PMID:37525115` Table 4 |
| **Microsomal Stability** | **88.0%** remaining at 30 min (1 µM; human, dog, mouse, rat liver microsomes) | `CHEMBL4397206–4397209` (`PMID:31013090`) |
| **CYP Inhibition (`IC50`)** | CYP3A4: **15 µM**; CYP2C19: **43 µM**; CYP2C9: **>51 µM**; CYP2D6: **>100 µM** | `CHEMBL4397221–4397224` (`PMID:31013090`) |
| **Phase II / Transporters** | Unchanged renal excretion minimal; carboxylic acid poses **UGT acyl-glucuronide** liability; **OATP1B1 / BCRP** DDI evaluated vs rosuvastatin (`NCT07011992`, completed Jul 2025) | Structural alert; `NCT07011992`; renal/hepatic `NCT07012005`, `NCT07018492` |
| **Permeability / P-gp Efflux** | MDCK-MDR1: `Papp,A→B = 53 × 10⁻⁶ cm/s`, `ER = 1.3` (Gurney); `3.72 × 10⁻⁶ cm/s`, `ER = 1.92` at 3 µM (Kang). **Not a P-gp substrate** (`ER < 2.0`). | `CHEMBL4397211–4397213`; `PMID:37525115` Table 1 |
| **BBB / Brain Distribution** | Total `Kp,brain` = **0.33–0.45**; `fu,brain` = **0.14%** (`0.0014`); **`Kp,uu,brain = 0.18`** | `CHEMBL4397253`; `PMID:30131563`; `PMID:37525115` Table 4 |

*\*Discrepancy note on mouse `%F`: Kang et al. 2023 (`PMID:37525115`, Table 3) reported `F = 3.7%` in C57BL/6J mice at 10 mg/kg PO (`AUClast = 30.29 µg·h/mL` vs IV `81.88 µg·h/mL` at 1 mg/kg; using `AUCinf`, `62.05 / 869.4 = 7.1%`), likely due to vehicle/dissolution-limited absorption at high gavage dose and truncated 24 h sampling (`t1/2,PO = 20.4 h`). That diverges sharply from Gurney (`82%` mouse, `80–100%` rat/dog) and Zhang (`70–80%`). Human exposure of `~362 ng/mL` (`AUC 2,101 ng·h/mL`) after only `25 mg` PO (`~0.35–0.5 mg/kg`) confirms substantial human oral absorption.*

---

## 3. Free-Concentration Arithmetic & Target-Engagement Ratios

Using `MW = 405.80 Da`, unit conversion is `C_total (nM) = C_total (ng/mL) × 1,000 / 405.80`. Free plasma concentration is **`C_u = C_total × f_u`**, evaluated at both the **primary ChEMBL bound (`f_u = 0.005`, PPB 99.5%)** and the **stringent bound (`f_u = 0.002`, PPB 99.8%)**. Unbound brain exposure applies `K_p,uu,brain = 0.18` (`C_u,brain = C_u,plasma × 0.18`; `PMID:37525115`). Steady-state accumulation for `q12h` dosing with `t1/2 = 11–13 h` is `R_ac = 1 / (1 − e^(−ln2/t1/2 × 12))` = **1.88×–2.12×** (modeled at `1.9×`).

| Exposure Scenario | `C_total` (ng/mL) | `C_total` (nM) | `C_u` (nM) (`fu=0.005`) | `C_u` (nM) (`fu=0.002`) | `C_u,brain` (nM) (`fu=0.005`) | Ratio `C_u / 100 nM` (`fu=0.005`) | Ratio `C_u / 1 µM` (`fu=0.005`) | Ratio `C_u / 10 µM` (`fu=0.005`) | Ratio `C_u / PDE4D7 7.8 nM` (`fu=0.005`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **25 mg SD mean (FXS)** | 362.0 | 892.1 | **4.46** | 1.78 | 0.80 | **0.0446×** | **0.00446×** | **0.000446×** | 0.57× |
| **25 mg SD/subset upper** | 377.0 | 929.0 | **4.65** | 1.86 | 0.84 | **0.0465×** | **0.00465×** | **0.000465×** | 0.60× |
| **25 mg BID `Cmin` target** | 100.0 | 246.4 | **1.23** | 0.49 | 0.22 | **0.0123×** | **0.00123×** | **0.000123×** | 0.16× |
| **25 mg BID `Cmax,ss` (est.)** | 687.8 | 1,694.9 | **8.48** | 3.39 | 1.53 | **0.0848×** | **0.00848×** | **0.000848×** | **1.09×** |
| **Emesis threshold (Ph 1)** | 1,500.0 | 3,696.4 | **18.48** | 7.39 | 3.33 | **0.1848×** | **0.01848×** | **0.001848×** | **2.37×** |
| *Mouse 0.3 mg/kg PO (`CHEMBL4397254`)* | *153.0* | *377.0* | *1.89* | *0.75* | *0.34* | *0.0189×* | *0.00189×* | *0.000189×* | *0.24×* |
| *Mouse 3–10 mg/kg PO (`CHEMBL4397255`)* | *11,470.0* | *28,265.2* | *141.33* | *56.53* | *25.44* | *1.41×* | *0.141×* | *0.0141×* | *18.1×* |

*Sensitivity check at `fu = 0.002` (PPB 99.8%):* Single-dose 25 mg `Cmax,u / IC50` drops to **0.0178×** (`100 nM`), **0.00178×** (`1 µM`), and **0.000178×** (`10 µM`). Even at the `1,500 ng/mL` emesis ceiling, `Cmax,u / IC50` is only **0.0739×** (`100 nM`), **0.00739×** (`1 µM`), and **0.000739×** (`10 µM`).

**Required total plasma `Cmax` to achieve `Cmax,u = 1× IC50` (at `fu = 0.005`):**
- **`IC50 = 10 nM`**: requires `2,000 nM` (`812 ng/mL`) — `0.54×` emesis threshold *(achievable only for low-single-digit nM inhibitors!)*
- **`IC50 = 100 nM`**: requires `20,000 nM` (`8,116 ng/mL`) — **`5.41×` above emesis threshold**
- **`IC50 = 1 µM`**: requires `200,000 nM` (`81,160 ng/mL`) — **`54.1×` above emesis threshold**
- **`IC50 = 10 µM`**: requires `2,000,000 nM` (`811,600 ng/mL`) — **`541×` above emesis threshold**

**Internal pharmacological validation:** At estimated steady-state `25 mg BID` (`Cmax,ss,u ≈ 8.48 nM`, `Cmax,u,brain ≈ 1.53 nM`), zatolmilast sits directly on its native activated **PDE4D7** `IC50` (`7.8 nM`, `1.09×` plasma / `~0.20×` brain), explaining both robust EEG target engagement (auditory N1 ERP correlation `rho = 0.608`, `p = 0.036`; `PMID:39488698`) and the sharp onset of nausea/emesis when total `Cmax` exceeds `~1,500 ng/mL` (`2.37×` PDE4D7 `IC50`). Note also the **preclinical PK trap**: ChEMBL mouse `Cmax = 28,265 nM` (`CHEMBL4397255`, 3–10 mg/kg PO) is **~17–32× above** human clinical `Cmax` and is intolerable in humans.

---

## 4. Target-Biology Confound: 15-PGDH vs. PDE4D & Pathway Crosstalk

1. **Unverified 15-PGDH Potency vs. Tight-Binding Benchmark:** The computational docking residues (`ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A`) legitimately span the **15-PGDH** (`P15428`) substrate cleft near the catalytic triad (`Ser138/Tyr151/Lys155`), and the carboxylate moiety can mimic the `PGE2` C1 acid. However, the benchmark tool inhibitor **SW033291** exhibits **`Ki = 0.1 nM`** (`IC50 ~1.5 nM`; `PMID:26068857`, `PMID:33303683`) to robustly elevate aged muscle `PGE2` and reverse sarcopenia. Without biochemical proof of `IC50 ≤ 5–10 nM`, zatolmilast cannot compete with its own sub-10 nM PDE4D potency.
2. **Off-Target Selectivity & PDE4D–PGE2–cAMP Convergence:**
   - Human **PDE4D7 (S129D)**: `IC50 = 7.8 nM`, `Imax = 90.2%` (`CHEMBL4397198` / `CHEMBL5227536`).
   - Human **PDE4D3 (S54D)**: `IC50 = 7.4 nM`, `Imax = 89.0%` (`CHEMBL4397243` / `CHEMBL5227537`).
   - Human **PDE4D2** (monomeric): `IC50 = 127 nM` (`CHEMBL4397245`); WT unphosphorylated PDE4D7: `IC50 = 1,018 nM` (`CHEMBL4397195`).
   - Human **PDE4B1 (S133D)**: `IC50 = 2,013 nM` (`CHEMBL4397197`, >225-fold selective for PDE4D7). Consequently, zatolmilast showed **no anti-neuroinflammatory activity** in BV-2 microglia or LPS-treated mice, unlike roflumilast (`PMID:37525115`).
   - **Mechanistic overlap:** 15-PGDH inhibition elevates `PGE2 → EP2/EP4 → Gs → cAMP`, whereas PDE4D inhibition blocks `cAMP` hydrolysis. Any downstream `pCREB`/regenerative readout after zatolmilast dosing **must** be deconvoluted via `15-keto-PGE2 / PGE2` LC-MS/MS and PDE4D-null/knockdown controls.

---

## 5. ClinicalTrials.gov Portfolio (Aging, Neurodegeneration & Pharmacology)

All **14** ClinicalTrials.gov records for BPN14770 / zatolmilast cover **neurodevelopmental, Alzheimer's, PET, or regulatory PK** indications—**zero trials** target sarcopenia, frailty, aging longevity, or systemic inflammation.

| NCT ID | Phase | Status | N | Indication / Regimen | Key Findings / Relevance |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **`NCT03817684`** | Ph 2 | Completed | 255 | Early **Alzheimer's** (55–85 yr); **10 or 25 mg BID** × 13 wk (PICASSO) | **Missed primary RBANS-DMI**; trend on CDR-SB at 25 mg BID. Nausea **5.0%/5.9% vs 0%** pbo; diarrhea **6.3%/7.1% vs 3.5%**. |
| **`NCT02840279`** | Ph 1 | Completed | 77 | **Healthy young & elderly (25–90 yr)**; MAD (10/20/40 mg BID) | Cognitive signal at 10–20 mg BID; **40 mg BID lost benefit & rose AEs**. No posted PK table. |
| **`NCT02648672`** | Ph 1 | Completed | 32 | Healthy adults (18–55 yr); SAD up to 100 mg | Established linear PK, `t1/2 ~11–13 h`, ~1,500 ng/mL emesis ceiling. |
| **`NCT03030105`** | Ph 1 | Completed | 38 | Scopolamine cognitive challenge (10 & 50 mg SD ± donepezil) | AD translational proof-of-biology. |
| **`NCT03569631`** | Ph 2 | Completed | 30 | Adult FXS (18–45 yr); 25 mg BID crossover × 12 wk | Met safety & secondary cognition/function (`PMID:33927413`); vomiting 3/30 vs 2/30 pbo; 1 SAE (infective bursitis). |
| **`NCT05358886`** | Ph 3 | Completed | 171 | Adult FXS; **25 mg BID** (EXPERIENCE-301) | May 2026: missed primary NIH-TCB CCC; positive secondary NRS signal; well tolerated. |
| **`NCT05163808`** | Ph 2/3 | Completed | 163 | Adolescent FXS (9–17 yr); 15/25 mg BID (EXPERIENCE-204) | Part 1 PK (25/50 mg SD); May 2026: missed primary & secondary endpoints. |
| **`NCT05367960`** | Ph 3 | Active (not rec.) | 314 | FXS 4-yr OLE (15/25 mg BID; EXPERIENCE-302) | Ongoing long-term chronic safety cohort (through 2027). |
| **`NCT06717438`** | Ph 2 | Active (not rec.) | 30 | Jordan's syndrome (`PPP2R5D`), weight-adjusted BID | Ongoing neurodevelopmental expansion. |
| **`NCT03861000`** | Ph 1/2 | Completed | 3 | Depression PET (`[11C]T-1650` + 50 mg BPN14770) | Brain target-occupancy imaging (`NCT04044781` withdrawn, N=0). |
| **`NCT07011992`** | Ph 1 | Completed | 12 | Healthy adults — **Rosuvastatin DDI** (Jul 2025) | Probes **BCRP / OATP1B1** inhibition (with coproporphyrin I); results pending. |
| **`NCT07012005`** | Ph 1 | Completed | 14 | **Severe renal impairment** PK (Dec 2025) | Regulatory organ-impairment PK; results pending. |
| **`NCT07018492`** | Ph 1 | Completed | 32 | **Hepatic impairment** PK (Child-Pugh A/B/C, Nov 2025) | Regulatory organ-impairment PK; results pending. |

---

## 6. Safety, DDI & Preclinical Toxicology Assessment

- **GI / PDE4D Class Tolerability:** At 25 mg BID, chronic dosing is generally well tolerated (0 deaths in `NCT03569631` and `NCT03817684`). However, elderly AD patients (`NCT03817684`, ages 55–85) showed a clear dose-related GI signal: **nausea** `4/80` (5.0%) at 10 mg BID and `5/85` (5.9%) at 25 mg BID vs `0/86` (0%) on placebo; **diarrhea** `5/80` (6.3%) and `6/85` (7.1%) vs `3/86` (3.5%). SAEs were balanced across arms (`2/80`, `2/85`, `2/86`).
- **Cardiac / Genetic / Vascular Safety:** **hERG (`KCNH2`, `CHEMBL240`) `IC50 > 10,000 nM`** (`CHEMBL4397249`; `>540×` margin over `Cmax,u` at 1,500 ng/mL). Negative bacterial mutagenicity (`CHEMBL4397250`). Reduced mesenteric/vascular toxicity vs pan-PDE4 inhibitors in 28-day rat and 90-day dog GLP toxicology (`PMID:31013090`).
- **Metabolic & Transporter DDI Risks:** Direct CYP inhibition is negligible (`Cmax,u / CYP3A4 IC50 < 0.0006` at clinical exposure). Primary DDI watchpoint is **OATP1B1/BCRP** inhibition (reflected in `NCT07011992` with rosuvastatin) and **acyl glucuronide** formation from the phenylacetic acid group in hepatic/renal impairment (`NCT07018492`, `NCT07012005`).

---

## 7. Final PK Verdict & Translational Recommendation

**Verdict: `PK_LOW_EXPOSURE`**

1. **Why not `PK_REACHABLE_CHRONIC` or `PK_PULSE_ONLY`?** Extreme human plasma protein binding (**99.5%–99.8%**, `fu = 0.005–0.002`) collapses total clinical exposure (`362 ng/mL` SD / est. `688 ng/mL` SS) down to **`4.46–8.48 nM` unbound** (`1.78–3.39 nM` at `fu = 0.002`), and brain unbound exposure to **`0.80–1.53 nM`** (`Kp,uu,brain = 0.18`). Neither steady-state trough (`1.23 nM`) nor peak—nor even the `1,500 ng/mL` emesis ceiling (`18.48 nM`)—reaches **100 nM**, **1 µM**, or **10 µM**.
2. **Why not `PK_SAFETY_BLOCK`?** At its clinical dose (25 mg BID), zatolmilast has a benign chronic safety profile (no hERG/DILI/black-box block, active 4-yr OLE). The blocker is **insufficient free exposure** compounded by a PDE4D-driven emesis ceiling if pushed `>5×` higher.
3. **Go / No-Go Gate:** **Do NOT advance zatolmilast into 15-PGDH aging/sarcopenia in vivo studies** unless a cell-free human recombinant 15-PGDH enzyme assay (`P15428`) first demonstrates **`IC50 ≤ 5–10 nM`** (matching or approaching SW033291, `Ki = 0.1 nM`) **and** proves separation from its `7.8 nM` PDE4D7 NAM activity—otherwise, any repurposed scaffold requires medicinal-chemistry optimization to lower `aLogP` (raising `fu`), abolish PDE4D UCR2 binding, and retain 15-PGDH potency.

---

## Key Verified References
- Gurney ME et al. *J Med Chem* 2019; 62:4884 (`PMID:31013090`, `PMC7444661`, `CHEMBL4396869`, `PDB:6NJJ`).
- Zhang C et al. *Neuropsychopharmacology* 2018 (`PMID:30131563`, `PMC6135860`).
- Berry-Kravis EM et al. *Nat Med* 2021 (`PMID:33927413`, `NCT03569631`).
- Kang DH et al. *BMC Neurosci* 2023 (`PMID:37525115`, `PMC10391911`).
- Norris JE et al. *Mol Autism* 2024 (`PMID:39488698`, `PMC11531107`).
- Cui SY et al. *J Pharmacol Exp Ther* 2019 (`PMID:31488603`); Wang Y et al. *Front Cell Dev Biol* 2020 (`PMID:33363155`).
- 15-PGDH benchmarks: Zhang Y et al. *Science* 2015 (`PMID:26068857`); Palla AR et al. *Science* 2021 (`PMID:33303683`).
- Patent record: `US-11401286-B2` (`CHEMBL5729229`). EMA Orphan Designation: `EU/3/24/2906`.