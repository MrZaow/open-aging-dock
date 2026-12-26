<!-- task_key=deep_red_team:ephx2_CHEMBL2107826:r3 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 6 Deep Red-Team Review: Vibegron (`CHEMBL2107826`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

**Verdict: `PATENT_BLOCK`** *(with secondary experimental novelty and $\beta_3$-AR selectivity caveats)*

---

## 1. Patent / Freedom-to-Operate (FTO) & Commercial Access
- **Active Patent Estate (BLOCKING):** Vibegron (MK-4618 / KRP-114V) is an actively patented, brand-only prescription drug marketed as **Gemtesa** (75 mg oral tablet, FDA NDA 213006; originated by Kyorin Pharmaceutical, licensed to Urovant Sciences / Sumitomo Pharma).
  - **Composition-of-matter patents (`US 8,247,415`, `US 8,653,260`)** protect the molecule itself until **April 2, 2029**.
  - **Orange Book method-of-use & formulation patents** extend protection through **December 2034**, **March 2040** (`US 12,102,638`), and **July 2042** (`US 12,357,636`).
- **Generic / OTC Availability:** **No FDA-approved ANDA generic** exists. Vibegron is **Rx-only** (not OTC, not a cheap generic), preventing low-cost clinical repurposing or commercial FTO without licensing or waiting past composition expiry in 2029.
- **Lab Research Access:** Available for preclinical biochemical/cellular validation under **CAS `1190389-15-1`** from **MedChemExpress** (`HY-19933`), **TargetMol**, and **Sigma-Aldrich** / Fisher Scientific partners.

---

## 2. PubMed Novelty & ChEMBL Close-Analog Selectivity ($\ge 0.70$ Tanimoto)
- **PubMed & Bioassay Novelty:** `pubmed_novelty` returned **0 hits**, and neither ChEMBL (`99` total activity records for `CHEMBL2107826`) nor PubChem (`98` bioassay rows for `CID 44472635`) contains any experimental data for `EPHX2` (`CHEMBL2409`). The `-11.621 kcal/mol` consensus docking / `STABLE_EXPLICIT` MD hit is **purely computational and unvalidated *in vitro***.
- **Close-Analog Selectivity ($\ge 70\%$ Tanimoto):** ChEMBL similarity search returned only **1** structural neighbor (`CHEMBL3763934`, 75% Tanimoto similarity, `27` total activities), which also lacks `EPHX2` testing and is an even more potent $\beta_3$-adrenergic receptor ($\beta_3$-AR) agonist (`CHEMBL246` `EC50 = 0.62 nM`, 94% max activation; `> 20,000 nM` vs. $\beta_1/\beta_2$-AR; `> 30,000 nM` vs. hERG/Cav1.2/Nav1.5; SERT `IC50 = 7,100 nM`; DAT `IC50 = 4,800 nM`; `HepG2 A50 = 33.0 uM`).
- **Primary-Target Selectivity Liability:** Vibegron potently activates human $\beta_3$-AR (`CHEMBL246` `EC50 = 1.1 nM` [84% max] and `1.6 nM`; `CHEMBL3124732` `EC50 = 0.57–7.1 nM`) with `> 18,000×` selectivity over $\beta_1$-AR (`CHEMBL213`, `IC50 > 20,000 nM`) and $\beta_2$-AR (`CHEMBL210`, `IC50 > 20,000 nM`). Any sEH repurposing faces unavoidable, nanomolar $\beta_3$-AR agonism at therapeutic doses.

---

## 3. Oral Bioavailability, Clinical PK & Dose Realism
- **Physicochemical & Preclinical PK:** `MW = 444.5 Da`, `XLogP = 1.8`, `LogD = 0.9`, `RotatableBondCount = 6`. ChEMBL preclinical oral `%F` is `20.0%` (rat), `23.0%` (rhesus monkey), and `44.0%` (dog), with low microsome clearance (`CL < 10–20 mL/min/kg`) and high plasma stability (`93–100%`).
- **Human Oral Absorption & Metabolism (FDA Label, 75 mg QD):**
  - Well-absorbed orally (`Tmax = 1–3 h`), with **no clinically significant food effect** (high-fat meal) or tablet-crushing loss; **no liposomal/phytosomal/sublingual reformulation needed**.
  - **Minimal first-pass / Phase I–II metabolism:** Metabolism is a minor elimination pathway (predominantly `CYP3A4` *in vitro*; negligible glucuronidation/sulfation liability). Excreted mostly unchanged in feces (`59%` total, `54%` unchanged) and urine (`20%` total, `19%` unchanged).
  - **Half-life & Accumulation:** Effective $t_{1/2} = 30.8\text{ h}$ (terminal multi-compartment $t_{1/2} \approx 84\text{ h}$), reaching steady state within 7 days ($R_{ac} = 1.7$).
- **Unbound Plasma $C_{max}$ vs. Affinity:** At steady-state `75 mg` once daily, mean total $C_{max} \approx 150\text{ ng/mL}$ ($\pm 103\text{ ng/mL}$), equal to **$\sim 337.5\text{ nM}$** (`MW = 444.5`). With ~50% human plasma protein binding ($f_u \approx 0.50$; FDA label `49.6–51.3%`, ChEMBL ADMET $f_u = 0.49$), **unbound steady-state $C_{max,u} \approx 169\text{ nM}$**. While `169 nM` could engage a true single-digit nanomolar binder, it exceeds $\beta_3$-AR `EC50` (`1.1 nM`) by >150-fold, leaving zero dose-escalation headroom without saturating bladder/adipose $\beta_3$-AR.

---

## 4. Safety, Toxicity & Regimen Classification
- **AMES / Genotoxicity:** **Clean** — negative in Ames bacterial reverse mutation, human peripheral blood lymphocyte chromosomal aberration, and *in vivo* rat bone marrow micronucleus assays.
- **hERG / Cardiac / QT:** **Clean** — ChEMBL `KCNH2` (hERG `CHEMBL240`), `Cav1.2` (`CHEMBL1940`), and `Nav1.5` (`CHEMBL1980`) all `IC50 > 30,000 nM`. Dedicated FDA Thorough QT study (up to `400 mg`) showed **no clinically meaningful QTc prolongation**.
- **DILI & CYP Liability:** **Low risk** — `HepG2 A50 > 70.0 uM`; `CYP2C9`, `CYP2D6`, and `CYP3A4` all `IC50 > 100,000 nM`; clinical ALT/AST elevations `< 1%` (placebo-comparable).
- **On-Target Clinical Precaution:** FDA Warning/Precaution for **urinary retention** (especially in males with BPH/bladder outlet obstruction or co-administered antimuscarinics), though generally well-tolerated even in adults $\ge 80$ years (`PMID:43208931`) and phase 4 real-world cohorts (`PMID:43107150`).
- **Regimen & Safety Classification:** **`CHRONIC_DAILY_CANDIDATE`** from a clinical safety/PK standpoint at `75 mg/day` (clean Ames/hERG/TQT/DILI, `30.8 h` effective $t_{1/2}$), **but commercially blocked by patents (`PATENT_BLOCK`) and pending experimental `EPHX2` validation**.

---

## 5. Required Verification Before Any Advancement
1. **Experimental `EPHX2` (`CHEMBL2409`) enzymatic assay** (fluorescent/LC-MS sEH hydrolase $IC_{50}$) using commercial research stock (`CAS 1190389-15-1`, MCE `HY-19933`) to verify whether sub-micromolar inhibition exists near $C_{max,u} \approx 169\text{ nM}$.
2. **$\beta_3$-AR (`CHEMBL246`) counter-screen & FTO strategy:** If active against sEH, scaffold optimization away from $\beta_3$-AR (`EC50 = 1.1 nM`) would also resolve the **April 2029** (`US 8,247,415` / `US 8,653,260`) composition-of-matter patent block.