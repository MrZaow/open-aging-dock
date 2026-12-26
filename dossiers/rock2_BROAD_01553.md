# Tier 1 Primary Audit — E7449 (`rock2_BROAD_01553`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Verdict & Regimen Classification

- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for both chronic daily geroprotection and intermittent pulse dosing)
- **Target / Candidate:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`) vs. **E7449** (INN: **stenoparib**, **2X-121**, `MGI25036`, `CHEMBL3644587`, PubChem CID `135565981`, CAS `1140964-99-3`).

**Core Rationale:** E7449 is an unapproved, investigational Phase 2 oncology **dual PARP1/2 and tankyrase-1/2 (TNKS1/2) inhibitor** that traps PARP1 on damaged DNA (`PARP1/2` IC50 = `1–2 nM`; `TNKS1/2` IC50 = `50–120 nM`). No experimental binding, inhibition, or pathway evidence connects E7449 to `ROCK2`, and the docked pose lacks canonical kinase hinge interactions (`GLU170/TYR171/MET172`). Even if nanomolar `ROCK2` binding existed, human clinical exposure at **every** tested oral dose (`50–800 mg` QD) saturates systemic `PARP1/2` and engages `TNKS1/2`, imposing unacceptable genotoxic, myelosuppressive, MDS/AML, embryo-fetal, anaphylactic, and Wnt/endothelial toxicities.

---

## 2. Compound Identity, Physicochemistry & Commercial/OTC Access

| Parameter | Verified Value | Source |
| :--- | :--- | :--- |
| Preferred Name / Synonyms | E7449, Stenoparib, 2X-121, MGI25036, NSC783107 | PubChem / ChEMBL / CT.gov |
| CAS / UNII | `1140964-99-3` / `9X5A2QIA7C` | PubChem CID `135565981` |
| InChIKey | `JLFSBHQQXIAQEC-UHFFFAOYSA-N` | PubChem / ChEMBL |
| Formula / MW | `C18H15N5O` / `317.35 g/mol` (PubChem `317.3`) | ChEMBL `CHEMBL3644587` |
| Lipophilicity (XLogP / ALogP) | `1.1` (PubChem) / `2.39` (ChEMBL) | PubChem / ChEMBL |
| TPSA / HBD / HBA / RotB | `69.1–73.38 Å²` / `2` / `3` (PubChem)–`5` (ChEMBL) / `2` | PubChem / ChEMBL |
| QED / Ro5 Violations / Tanimoto | `0.7582` (`0.76` ChEMBL) / `0` / `max_tanimoto = 0.1935` | Task / ChEMBL |
| Regulatory / Approval Status | **Investigational Phase 2** (not FDA/EMA approved; openFDA 404) | ChEMBL / openFDA |
| Key Patent | `US-8894989-B2` (`CHEMBL3638595`, 2014; 357 PubChem patent xrefs) | ChEMBL / PubChem |
| Commercial / Lab Access | Research tool only (PubChem xrefs/synonyms: MedChemExpress `HY-12418`, ChemScene `CS-3479`, AbMole, BLD Pharm, BioChemPartner, Chemical Probes Portal) | PubChem |
| OTC / Cheap Generic Status | **NO** — not OTC, not generic, not approved for non-oncology use | openFDA / CT.gov |

*Note on structural representation:* Task SMILES (`O=C1NNc2nc(CN3Cc4ccccc4C3)nc3cccc1c23`), PubChem CID `135565981`, and ChEMBL `CHEMBL3644587` (`O=c1[nH]nc2c3c(cccc13)N=C(CN1Cc3ccccc3C1)N2`) share identical molecular formula (`C18H15N5O`) and represent standard pyridazinoquinazolinone tautomeric/Kekulé forms of 8-(isoindolin-2-ylmethyl)-1,2-dihydro-3H-pyridazino[3,4,5-de]quinazolin-3-one.

---

## 3. Literature Novelty & Verified Pharmacology (`ChEMBL3644587`)

- **PubMed / EuropePMC Novelty vs. ROCK2:** Broad search returned `162` total EuropePMC hits for E7449/stenoparib/2X-121 (`54` co-mentioning aging/fibrosis/senescence/longevity). Querying `(E7449 OR stenoparib OR 2X-121) AND (ROCK2 OR ROCK1 OR Rho-associated OR Rho kinase)` yielded `13` broad co-mentions (`PMID:42907832`, `PMID:37741944`, `PMID:33234169`, `PMID:37190019`, `PMID:40271075`, `PMID:40399946`, `PMID:41480156`, `PMID:33126517`, `PMID:40145557`, `PMID:33291655`, `PMID:36199815`, `PMID:31684152`, `PMID:29247129`), all review or signature papers. **Zero experimental publications establish E7449 as a ROCK2 inhibitor**, and ChEMBL lists `41` activity rows for `CHEMBL3644587` with **zero kinase assays** (let alone `ROCK2`).
- **Preclinical Selectivity Panel (`PMID:26513298` / `PMC4747407`):** McGonigle et al. (2015) profiled E7449 across full-length recombinant human PARP enzymes (`32P-NAD+` auto-PARylation), confirming potent `PARP1/2` inhibition and `TNKS1/2` activity, with no significant activity against `PARP3` or `PARP6–16`. **No broad kinome selectivity screen is reported** in that publication.

| Target / Assay | ChEMBL ID / Doc | Potency / Readout | pChEMBL | Context |
| :--- | :--- | :--- | :--- | :--- |
| **ROCK2** (*H. sapiens*) | `CHEMBL2973` | **Not measured** | — | Predicted only (`ΔG = -9.982 kcal/mol`) |
| **PARP1** (*H. sapiens*, `P09874`) | `CHEMBL3105` / `CHEMBL4270509`, `CHEMBL5136991`, `CHEMBL5252527` | **IC50 = 1.0–2.0 nM** (`12.0 nM` in patent `CHEMBL3638595`) | `7.92–9.00` | Primary enzymatic target + DNA-trapping |
| **PARP2** (*H. sapiens* / *M. musculus*) | `CHEMBL5366` / `CHEMBL2794` | **IC50 = 1.0–2.0 nM** (mouse `1.0–1.2 nM`) | `8.70–9.00` | Primary enzymatic target |
| **Tankyrase-1 (TNKS1)** (`O95271`) | `CHEMBL6164` / `CHEMBL4270509`, `CHEMBL5120795` | **IC50 = 50.0 nM** (`115 nM` Trevigen, `PMC4747407`) | `7.30` | Wnt/β-catenin inhibition |
| **Tankyrase-2 (TNKS2)** | `CHEMBL6154` / `CHEMBL4270509`, `CHEMBL5120795` | **IC50 = 50.0–120.0 nM** | `6.92–7.30` | Wnt/β-catenin inhibition |
| **HDAC6** (*H. sapiens*) | `CHEMBL1865` / `CHEMBL4808148` | `-8.46%` to `-2.74%` inhib. | — | Inactive |
| **AML12** (mouse hepatocyte line) | `CHEMBL5058625` / `CHEMBL5120857` | **CC50 = 1,390 nM (1.39 µM)** | — | Mammalian cytotoxicity (`PMID:35504210`) |
| **MDA-MB-231 / MDA-MB-468 / HCT-116** | `CHEMBL400` / `CHEMBL614335` / `CHEMBL394` | IC50 = **2.89 / 4.17 / 6.71 µM** | `5.17–5.54` | Antiproliferative; apoptosis & G0/G1 arrest at `5 µM` |
| **SARS-CoV-2** (variants, Vero/Calu-3) | `PMID:36103462`, `PMID:33468703` | EC50 = **4.1–25.5 µM** | — | Host-pathway antiviral (*in vitro*) |

*Known ROCK2 benchmark inhibitors (ChEMBL `CHEMBL2973`):* **netarsudil** (`CHEMBL4594250`, Phase 4, IC50 `11.2 nM`, Ki `1.0–4.2 nM`), **belumosudil** (`CHEMBL2005186`, Phase 4, IC50 `60–105 nM`, Ki `100–105 nM`), and **fasudil** (`CHEMBL38380`, Phase 3 in ChEMBL, IC50 `400–1,900 nM`). E7449 shares low 2D scaffold similarity (`max_tanimoto = 0.1935`) with known ROCK2 ligands.

---

## 4. Docking & MD Pose Critique (`O75116`)

Reported docking gave consensus `ΔG = -9.982 kcal/mol` (`conf1 = -10.023`, `conf2 = -9.94`), `14` contacts, **`1` polar contact**, and MD `STABLE_BINDER` (`RMSD = 1.098 Å`, interaction energy `-28.66 kcal/mol`). Mapping the reported contact residues onto human **ROCK2** (`UniProt O75116`, `1,388 aa`):

- **P-loop (Gly-rich loop, `98–105`):** `ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `GLY104_A`, `GLU105_A` (sequence: `IGRGAFGE`).
- **β3-strand / hydrophobic roof:** `ALA119_A`, `LEU122_A` (flanking catalytic `LYS121`).
- **DFG motif:** `ASP232_A` (`DFG` = `232–234`).
- **Missing canonical ATP-kinase hinge (`170–172`):** `GLU170`, `TYR171`, `MET172` (`EYM`) are **completely absent** from the contact list.

**Medicinal-chemistry critique:** True ATP-competitive ROCK2 inhibitors form directional bidentate or monodentate H-bonds with the hinge (`MET172` amide NH/carbonyl). Resting predominantly against the flexible P-loop/DFG edge with only `1` polar contact is a classic **hydrophobic/planar polycyclic false-positive risk**, exacerbated by docking score conversion (`ΔG = -9.982 kcal/mol` corresponds to a *nominal, uncalibrated* `Kd` of `48.2 nM` at `298.15 K` or `92.5 nM` at `310.15 K` — **not** an experimentally measured `Kd`).

---

## 5. Human Oral PK, Delivery & Free-Concentration Math

Verified human oral PK data come directly from the first-in-human Phase 1/2 trial **`NCT01618136`** (**Plummer et al., 2020**, *Br J Cancer* 123(4):525–533, `PMID:32523090`, `PMCID:PMC7434893`, Table 4; oral capsules QD in 28-day cycles; `MW = 317.35 g/mol`).

| Regimen (Plummer 2020) | `Cmax` total (ng/mL / µM) | `Cav,ss` total (ng/mL / µM) | `AUC(0–24)` (ng·h/mL / µM·h) | `tmax` (h) | `t1/2` (h) | `CL/F` (L/h) | `fe` urine (%) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **50 mg QD** C1D15 SS (`n=3`) | `264 ± 227` / **`0.83 µM`** | `29.7 ± 8.0` / **`0.094 µM`** | `714 ± 193` / `2.25` | `1.00` | `9.04` (`n=1`) | `73.1` | `0.39%` |
| **100 mg QD** C1D15 SS (`n=3`) | `404 ± 175` / `1.27 µM` | `45.8 ± 10.2` / `0.144 µM` | `1,100 ± 244` / `3.47` | `3.00` | `8.92` | `94.2` | `0.70%` |
| **200 mg QD** C1D15 SS (`n=3`) | `1,430 ± 1,080` / `4.51 µM` | `154 ± 93` / `0.485 µM` | `3,690 ± 2,230` / `11.63` | `1.00` | `9.19` (`n=2`) | `73.3` | `0.55%` |
| **400 mg QD** C1D15 SS (`n=3`) | `1,130 ± 1,030` / `3.56 µM` | `197 ± 114` / `0.621 µM` | `4,730 ± 2,730` / `14.90` | `4.00` | `4.16` (`n=2`) | `103` | `0.51%` |
| **600 mg SD** Day -2 (`n=8`) | `2,250 ± 1,330` / `7.09 µM` | — | `7,930 ± 4,990` / `24.99` | `2.12` | `7.17` (`n=4`) | `64.1` | `0.48%` |
| **600 mg QD** C1D15 SS **MTD** (`n=6`) | `2,230 ± 1,570` / **`7.03 µM`** | `329 ± 198` / **`1.04 µM`** | `7,900 ± 4,730` / `24.89` | `1.14` | `5.05` (`n=4`) | `133 ± 139` | `0.38%` |
| **800 mg QD** C1D15 SS **>MTD** (`n=5`) | `4,120 ± 2,160` / `12.98 µM` | `516 ± 218` / `1.63 µM` | `12,400 ± 5,230` / `39.07` | `0.50` | `6.44` (`n=4`) | `67.1` | `0.68%` |

- **Oral Absorption, Food Effect & Clearance:** Rapidly absorbed (`tmax 0.5–4 h`), roughly dose-proportional `50–800 mg`, minimal accumulation (`Rac < 1.2`), large apparent volume (`Vz/F 321–1,320 L` single dose), and `<1.5%` excreted unchanged in urine (`CLR 0.2–0.6 L/h` in most cohorts), confirming predominantly **non-renal/metabolic or biliary elimination**. High-fat meal (`600 mg`) delayed `tmax` by `+2 h`, reduced `Cmax` by **`60%`** (approx. `~900 ng/mL = 2.84 µM` total from SD baseline), and slightly increased `AUC` (`~10%`).
- **Missing ADME Disclosures:** Absolute oral bioavailability (`%F`), human plasma protein binding (`fu`), specific CYP/UGT/SULT metabolic pathways, and mass-balance metabolite identity are **not publicly disclosed** in Plummer et al. (2020) or open databases. Thus, no phytosome/liposomal delivery fix is warranted (oral absorption already achieves micromolar plasma levels; toxicity — not absorption — kills repurposing).
- **BBB / P-gp:** McGonigle et al. (`PMID:26513298`) qualitatively describe E7449 as orally bioavailable, **brain-penetrable**, and **not a P-gp substrate** (note: `NCT03562832` also states activity in P-gp-expressing cells). That *heightens* CNS off-target exposure risk (consistent with fatigue, dizziness, and depression AEs).

### Free-Concentration (`Cmax,u` / `Cav,ss,u`) Sensitivity Analysis vs. Primary Targets

Because human `fu` is undisclosed, sensitivity across `fu = 0.05–1.00` is shown at the **600 mg QD MTD** (`Cmax,tot = 7,027 nM`; `Cav,ss,tot = 1,037 nM`):

| Assumed `fu` | `Cmax,u` (nM) | `Cmax,u` / `PARP1` (`1–2 nM`) | `Cmax,u` / `TNKS1` (`50 nM`) | `Cav,ss,u` (nM) | `Cav,ss,u` / `PARP1` (`2 nM`) | `Cav,ss,u` / `TNKS1` (`50 nM`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `0.05` (95% bound) | `351 nM` | **176–351×** | **7.0×** | `52 nM` | **26×** | **1.0×** |
| `0.10` (90% bound) | `703 nM` | **351–703×** | **14.1×** | `104 nM` | **52×** | **2.1×** |
| `0.20` (80% bound) | `1,405 nM` | **703–1,405×** | **28.1×** | `207 nM` | **104×** | **4.1×** |
| `0.30` (70% bound) | `2,108 nM` | **1,054–2,108×** | **42.2×** | `311 nM` | **156×** | **6.2×** |
| `0.50` (50% bound) | `3,513 nM` | **1,757–3,513×** | **70.3×** | `518 nM` | **259×** | **10.4×** |

Even at the **lowest tested human dose (`50 mg QD SS`)** and pessimistic `fu = 0.05`, `Cmax,u = 41.6 nM` (**21–42×** `PARP1/2` IC50) while `Cav,ss,u = 4.7 nM` (below the nominal `48–93 nM` docking `Kd`, yet still `2–5×` `PARP1/2` IC50). **Selectivity inversion is absolute:** achieving putative ROCK2 engagement (`50–100 nM` unbound) guarantees severe systemic PARP1/2 blockade and active tankyrase inhibition.

---

## 6. Clinical Trials, Safety & Class-Level Toxicology

**Clinical Trial Landscape (ClinicalTrials.gov, 7 studies):**
- `NCT01618136` (Phase 1/2, COMPLETED, `n=41`, Eisai): solid tumors/B-cell malignancies; MTD `600 mg QD`.
- `NCT03562832` (Phase 2, COMPLETED, `n=20`, Allarity): mBC (`600 mg QD`); no posted results.
- `NCT03878849` (Phase 2, RECRUITING, est. `n=40`, Allarity): ovarian cancer (`600` vs `800 mg` split BID).
- `NCT06681220` (Phase 1/2, RECRUITING, est. `n=166`, VA ORD): relapsed SCLC + temozolomide.
- `NCT07954843` (Phase 2, NOT_YET_RECRUITING, est. `n=20`, Johns Hopkins): oligometastatic CRC liver mets.
- `NCT05571969` (Phase 1b, **TERMINATED** — sponsor decision, `n=14`, Allarity); `NCT02396433` (Phase 1/2, **WITHDRAWN** — lack of funding).

**Observed Human Toxicity (`NCT01618136`, `N=41`, `PMID:32523090`, Tables 2 & 3):**
- **DLTs:** `600 mg` = `1/6` (**Grade 3 anaphylactic reaction**); `800 mg` = `4/6` (fatigue: `n=1` Grade 3, `n=3` Grade 2).
- **Discontinuations:** `7/41` (**17.1%**) due to AEs (fatigue most common, `n=3`). *Reporting note:* abstract states grade ≥3 treatment-related fatigue in `n=7` (`17.1%`), whereas Results text snippet cites treatment-related grade 3 fatigue in `n=4` (`600 mg n=2; 800 mg n=2`).
- **Any-Grade Treatment-Related AEs (`>5%` overall):** **Fatigue `63.4%`**, **chromaturia `48.8%`** (66.7% at 600–800 mg; etiology not detailed in Table 3), **nausea `34.1%`**, **diarrhoea `29.3%`**, **maculopapular rash `26.8%`**, **decreased appetite `24.4%`**, **photosensitivity `24.4%`**, **vomiting `17.1%`**, **depression `14.6%`**, **periorbital oedema `12.2%`**, **pruritus `12.2%`**, **skin hyperpigmentation `12.2%`**, **increased alkaline phosphatase `9.8%`**, **constipation `9.8%`**, **dry skin `9.8%`**, **abdominal pain `7.3%`**, **anaemia `7.3%`**, **dizziness `7.3%`**, **dysgeusia `7.3%`**, **onycholysis `7.3%`**, **erythematous rash `7.3%`**.

**Class-Level Disqualifying Risks:**
- **PARP1/2 Inhibitor Class (openFDA labels — olaparib, niraparib/AKEEGA, talazoparib, rucaparib):** **MDS/AML** (frequently fatal; `~1.2%` olaparib label; real-world matched ovarian cancer cohort `PMID:40794554`, `n=1,346`/arm: `1.9%` vs `0.1%`, **HR = `2.46`**, 95% CI `1.27–4.75`, `P=0.006`, no significant difference across PARPi), **myelosuppression** (anemia, neutropenia, thrombocytopenia), **embryo-fetal toxicity**, **pneumonitis** (`1.0%` olaparib), **VTE/PE** (`8%` mCRPC olaparib), and **hepatotoxicity/DILI** (olaparib). Across `67` RCTs (`n=23,285`, `PMID:42432595`), all 6 evaluated PARPi increased serious AEs and AE-related discontinuations vs. placebo.
- **Tankyrase-1/2 (Wnt/β-catenin) On-Target Liabilities:** Although McGonigle et al. (`PMID:26513298`) reported no overt GI toxicity in mouse xenografts or Phase 1 (unlike G007-LK), E7449 delayed Wnt-driven **hair regrowth** in mice (`30–300 mg/kg` QD), and tankyrase blockade impairs endothelial junction remodeling, induces **vascular leakiness**, and disturbs YAP1/TAZ signaling (`PMID:37741944`).

---

## 7. Data Gaps & Verified References

**Undisclosed / Missing Data:** Human `%F`, human `fu`, CYP/UGT/SULT phenotyping, DDI risk, hERG/QTc safety data, Phase 2 AE tables (`NCT03562832`/`NCT03878849`), and any experimental `ROCK2` assay or kinome panel. None could rescue the unacceptable oncology-class hazard of potent `PARP1/2` DNA-trapping + `TNKS1/2` inhibition.

**Key Verified Citations:** `PMID:32523090` (`PMC7434893`, `DOI:10.1038/s41416-020-0916-5`); `PMID:26513298` (`PMC4747407`, `DOI:10.18632/oncotarget.5846`); `PMID:35504210` (`DOI:10.1016/j.ejmech.2022.114417`); `PMID:37741944` (`PMC10858845`, `DOI:10.1007/s00210-023-02720-1`); `PMID:40794554` (`DOI:10.1093/oncolo/oyaf243`); `PMID:42432595` (`DOI:10.1186/s12885-026-16520-2`); `PMID:36103462` (`PMC9473406`); `PMID:33468703` (`PMC7845641`); `PMID:29107427`; `PMID:35306814`; `CHEMBL3644587`; `CHEMBL2973`; `UniProt:O75116`; `US-8894989-B2`.