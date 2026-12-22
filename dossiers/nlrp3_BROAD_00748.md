## Executive Summary & Verdict
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/NLRP3 repurposing).
- **Candidate:** **BMS-754807** (`CHEMBL575448`, PubChem CID `24785538`, CAS `1001350-96-4`, MW `461.5`, XLogP `2.9`, QED `0.3758`, Clinical Max Phase `2`).
- **Target:** **NLRP3** (`CHEMBL1741208`, UniProt `Q96P20`).

Despite strong *in silico* docking (`-9.844 kcal/mol`) and MD stability (`STABLE_BINDER`, RMSD `1.399 Å`, `-38.54 kcal/mol`), BMS-754807 is a **terminated oncology dual IGF-1R/Insulin Receptor (IR) multi-kinase inhibitor** with sub-nanomolar to low-nanomolar off-target potencies (`0.96–32.7 nM` across IGF-1R, PLK4, FAK1, MET, IR, AKT1, and Aurora A) and severe human clinical metabolic/GI toxicity (>40–57% dysglycemia and >50% nausea at 100 mg/day in `NCT01225172`).

---

## 1. Structural & In Silico Binding Profile (NLRP3 / UniProt `Q96P20`)
- **Docking & Novelty:** Consensus score `-9.844 kcal/mol` (`conf1: -9.635 kcal/mol`, `conf2: -10.053 kcal/mol`), `max_tanimoto = 0.1731` against known NLRP3 ligands.
- **Pocket & MD Trajectory:** Forms `12` contacts (`3` polar) with `ALA227_A, ALA228_A, ARG351_A, ARG578_A, ASP662_A, ILE411_A, ILE574_A, LEU628_A, PHE575_A, PRO352_A`; MD simulation classifies it as `STABLE_BINDER` with mean RMSD `1.399 Å` and interaction energy `-38.54 kcal/mol`.

---

## 2. PubMed Novelty & Mechanistic Context
- **Existing NLRP3 Literature (`PMID:42163277`, 2026, *J Neuroinflammation*):** BMS-754807 (`20 mg/kg i.p.` in LPS-challenged WT, 5xFAD, and PS19 mice; `2.5 µM` in hiPSC-derived microglia/neurons) reduced pro-inflammatory cytokines, ROS, AKT/STAT3/NF-κB phosphorylation, and **NLRP3 inflammasome** activation. However, this study attributed NLRP3 suppression to **indirect upstream IGF-1R/IR blockade**, not direct engagement of the NLRP3 (`Q96P20`) NACHT pocket.
- **Direct NLRP3 Binding Novelty:** Direct physical binding/ATPase inhibition of purified NLRP3 by BMS-754807 remains experimentally unverified, and any putative micromolar/high-nanomolar NLRP3 activity is completely overshadowed by its picomolar/low-nanomolar kinase pharmacology.

---

## 3. ChEMBL Pharmacology & Kinase Selectivity (`CHEMBL575448`)
ChEMBL binding assays demonstrate potent multi-kinase inhibition that precludes selective NLRP3 modulation:
- **Primary On-Targets:** IGF-1R (`CHEMBL1957`): `Kd = 0.9615 nM`, `IC50 = 2.0 nM`; Insulin Receptor (`CHEMBL1981`): `Kd = 20.0 nM`.
- **High-Potency Off-Targets (`<50 nM`):**
  - **PLK4 (`CHEMBL3788`):** `Kd = 10.0 nM` (centrosome/mitotic regulator; aneuploidy risk)
  - **FAK1 / PTK2 (`CHEMBL2695`):** `Kd = 11.0 nM`
  - **MET (`CHEMBL3717`):** `Kd = 14.0 nM`
  - **AKT1 (`CHEMBL5859`):** `IC50 = 22.0 nM`
  - **Aurora kinase A (`CHEMBL4722`):** `Kd = 32.74 nM` (plus Aurora B `CHEMBL2185` `Kd = 154 nM` and PYK2 `CHEMBL5469` `Kd = 98 nM`)
- **Additional Literature Off-Targets:** TRKA, TRKB (`PMID:25748921`), and Aurora kinase-mediated G2/M arrest and polyploidy (`PMID:22987020`). Evaluated among clinical TKIs for MuSK inhibition (`PMID:43222787`).
- **Cardiac / CYP Panel:** hERG (`KCNH2`, `CHEMBL240`) `IC50 = 10,000 nM`; CYP2C19 (`CHEMBL3622`) `IC50 = 11,000 nM`; CYP2C9 (`CHEMBL3397`) `IC50 = 23,000 nM`; CYP3A4/2D6/1A2 (`CHEMBL340/289/3356`) `IC50 = 40,000 nM`.

---

## 4. Human Pharmacokinetics, Exposure & Availability
- **Clinical Dosing & PK (`NCT00569036`, `NCT00898716`, `NCT01225172`):** Orally administered tablet (`4–200 mg` QD in Phase 1; `100 mg` QD in Phase 2). Exhibits dose-proportional exposure across `2–60 mg`, rapid oral absorption (`Tmax ≈ 1–2 h`), and terminal `t1/2 ≈ 9–13 h`; high-fat food delays/lowers `Cmax` with comparable AUC.
- **PK Gaps & Tissue Penetration:** Exact human absolute oral bioavailability (`%F`), plasma protein binding (`fu`), and unbound plasma `Cmax` values are not disclosed in public abstracts. In murine DIPG models (`PMID:25748921`), systemic dosing yielded brain tumor concentrations well below the `0.13 µM` in vitro cytotoxic `IC50`. By comparison, `PMID:42163277` required `2.5 µM` in vitro to suppress microglial NLRP3 signaling.
- **CAS & Commercial/OTC Status:** CAS `1001350-96-4` is verified. BMS-754807 is **discontinued in clinical development** (`NCT01225172` and `NCT00908024` terminated; `WhyStopped`: *"Business objectives have changed"*), has **no FDA/EMA approval**, and is **not OTC** (sold strictly as a preclinical research reagent).

---

## 5. Clinical Safety & Toxicity Assessment
BMS-754807 carries unacceptable clinical and mechanistic risks for geroprotective use:
- **Human Phase 2 Safety (`NCT01225172`, `100 mg` oral QD alone `n=7` or + letrozole `n=52`):**
  - **On-target dysglycemia:** Impaired glucose tolerance in **48.1% (25/52)** (combo) and **57.1% (4/7)** (monotherapy), hyperglycemia in **40.4% (21/52)** and **14.3% (1/7)** (including Serious AEs for both), plus rebound hypoglycemia in **11.5% (6/52)** and **14.3% (1/7)**.
  - **GI & systemic toxicity:** Nausea **53.8% (28/52)** / **57.1% (4/7)**, diarrhea **38.5% (20/52)** / **42.9% (3/7)**, decreased appetite **34.6% (18/52)** / **42.9% (3/7)**, and Serious AEs in **21.2% (11/52)** (combo) and **14.3% (1/7)** (monotherapy), including dehydration, hyponatremia, infections, and cardiac tamponade.
- **Cytotoxicity & Mitotic Liability:** Broad antiproliferative/cytotoxic activity in human/pediatric cell panels (`IC50/EC50 = 0.13–0.62 µM`; `PMID:25748921`, `PMID:21298745`), G2/M arrest/polyploidy via Aurora kinase inhibition (`PMID:22987020`), and potent PLK4 (`10 nM`) / MET (`14 nM`) / FAK1 (`11 nM`) blockade.

**Conclusion:** Classified as **`REJECTED_CLINICAL_SAFETY`**. Direct NLRP3 engagement is unselective and biologically untenable relative to `1–33 nM` dual IGF-1R/IR and mitotic kinase inhibition, and clinical exposure causes high-frequency metabolic endocrine disruption and GI/cytotoxic adverse events.