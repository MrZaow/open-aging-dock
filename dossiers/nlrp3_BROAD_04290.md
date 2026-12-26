## Tier 1 Primary Audit: Tecovirimat (`BROAD_04290`) vs. NLRP3 (`CHEMBL1741208`)

### 1. Executive Summary & Regimen Classification
- **Verdict:** `PROMISING_NOVEL` (advance to Tier 2 MD & *in vitro* NLRP3 validation)
- **Regimen & Safety Classification:** **`INTERMITTENT_PULSE_ONLY`**
- **Rationale:** Tecovirimat (`CHEMBL1257073`, PubChem CID `16124688`, CAS `869572-92-9`) is a launched oral orthopoxvirus antiviral exhibiting strong predicted consensus docking affinity (`-9.43 kcal/mol`; `12` contacts, `3` polar) to the human **NLRP3** NACHT domain (`CHEMBL1741208`, UniProt `Q96P20`) with high structural novelty (`max_tanimoto = 0.225`, QED `0.6368`, MW `376.3`, XLogP `2.6`). At its approved `600 mg BID` oral dose (taken with food), human unbound steady-state plasma `Cmax` (`1.00–1.32 uM` / `1,004–1,320 nM`) comfortably covers sub-micromolar target engagement without QT/hERG liability or high cytotoxicity. However, absence of >28-day chronic/carcinogenicity studies and a narrow `2.6–4x` preclinical `Cmax` margin to canine CNS convulsions restrict clinical repurposing to **`INTERMITTENT_PULSE_ONLY`** regimens.

---

### 2. Target Engagement & PubMed / ChEMBL Novelty
- **Docking Pose & Binding Site:** Consensus score `-9.43 kcal/mol` (`conf1: -9.847 kcal/mol`, `conf2: -9.014 kcal/mol`) across `12` total contacts (`3` polar) involving `ALA227_A, ALA228_A, PRO352_A, PHE410_A, ILE411_A, THR439_A, ARG578_A, LEU628_A, MET661_A, ASP662_A`—spanning the Walker A (`ALA227/ALA228`) and NACHT allosteric pocket region of NLRP3 (UniProt `Q96P20`). Molecular dynamics (`md_verdict`) is pending (`null`).
- **PubMed Novelty:** Pre-fetched PubMed novelty query returned `0` hits linking tecovirimat to direct NLRP3 inhibition. Literature co-mentions (`PMID:42848952`, `PMID:42537781`, `PMID:42906372`) evaluate tecovirimat strictly for orthopoxvirus (mpox) treatment; inflammasome studies only note viral activation of host AIM2/NLRP3 pathways rather than direct NLRP3 modulation by tecovirimat.
- **ChEMBL Pharmacology (`CHEMBL1257073`):** `0` recorded bioactivities (`IC50`/`Ki`) against human NLRP3 (`CHEMBL1741208`). Its sole annotated mechanism in ChEMBL is viral **`Envelope phospholipase OPG057 inhibitor` (`CHEMBL5308522`, VP37/F13)**, with antiviral `EC50 = 50–100 nM` against Vaccinia virus (`CHEMBL613493`) and `EC50 = 480 nM` against Cowpox virus (`CHEMBL612672`).

---

### 3. Oral Bioavailability, Metabolism & Clinical PK vs. Affinity
- **Oral Absorption & Food Effect:** Preclinical oral bioavailability (`%F`) is `~45%` (mouse), `15%` (rabbit), and `50%` (NHP); human absolute `%F` is not established, but a moderate- or high-fat meal increases systemic exposure (`AUC24hr`) by `~39%` (FDA TPOXX label requires dosing within 30 min post-meal). Lipophilicity (`XLogP 2.6`) and single rotatable bond support oral capsule absorption without specialized liposomal/phytosome delivery.
- **Metabolism & Clearance:** Cleared primarily via **amide bond hydrolysis** and **glucuronidation** mediated by `UGT1A1` and `UGT1A4` (minor CYP contribution; `~73%` urinary excretion as metabolites, `~23%` fecal). Terminal `t1/2` is `~20 h`, `Tmax` is `4–6 h`, `Vz/F ~ 1,030 L`, and `CL/F ~ 31 L/hr`.
- **Unbound Plasma `Cmax` vs. Predicted Affinity:** At `600 mg BID` (<120 kg, steady state reached by Day 6; `NCT02474589`, `NCT04971109`), total plasma `Cmax` is `2,100–2,159 ng/mL` (`5.58–5.74 uM`; trough `Cmin = 587–845 ng/mL` or `1.56–2.25 uM`). Given `77%–82%` human plasma protein binding (`fu = 0.18–0.23`), **unbound steady-state `Cmax` is `1.00–1.32 uM` (`1,004–1,320 nM`)** (unbound `Cmin ~ 0.28–0.52 uM`). This clinically achieved unbound concentration matches or exceeds the formal thermodynamic equivalent of `-9.43 kcal/mol` (`~120 nM`, within standard docking error), supporting realistic target coverage if experimental NLRP3 `IC50` is `<= 1 uM`.

---

### 4. Clinical Safety & Toxicology Audit
- **Human Trial Safety (`NCT02474589`, `NCT04971109`, `NCT04392739`):** Evaluated up to 14–28 days in healthy adults (and >120 kg subjects). Most common AEs (`>=2%`) are headache, nausea, abdominal pain, and vomiting. Co-administration with repaglinide can induce mild-to-moderate hypoglycemia (CYP2C8 DDI caution). `NCT06156566` (Phase 4 mpox) was terminated.
- **Cardiac / hERG & Cytotoxicity:** FDA clinical pharmacology review confirms **no clinically relevant QT prolongation** at therapeutic exposures. *In vitro* HFF (`CHEMBL614071`) cytotoxicity is low (`CC50 = 100,000 nM` / `100 uM`).
- **Chronic Liabilities (`INTERMITTENT_PULSE_ONLY` Driver):** Repeat-dose dog toxicology revealed **dose-limiting neurotoxicity (convulsions/seizures, tremors, ataxia) at `2.6x–4x` human clinical `Cmax`**, plus mild rat liver weight/bilirubin elevations. Because TPOXX was approved under the FDA Animal Rule for acute 14-day smallpox treatment, **carcinogenicity studies are waived/absent** and >28-day chronic human safety is untested—precluding chronic daily use.

---

### 5. Commercial, Lab & OTC Access
- **CAS & Research Vendors:** Verified CAS `869572-92-9` (monohydrate `816458-31-8`). Readily available for *in vitro* validation as RUO powder from **Sigma-Aldrich (`SML3863`)** and **MedChemExpress (`HY-14805`)**.
- **Clinical Access:** **Not OTC and no cheap generic.** Marketed as prescription-only branded **`TPOXX`** (SIGA Technologies), largely restricted to government stockpiles and expanded-access protocols.

---

### 6. Recommended Next Steps
1. Run Tier 2 MD simulation (`100 ns`) on the NLRP3 NACHT pocket (`Q96P20`) to verify binding stability (`md_verdict`).
2. Test RUO tecovirimat (`CAS 869572-92-9`) in human macrophage/THP-1 LPS + nigericin assays to establish experimental NLRP3 `IC50` (IL-1beta release & ASC speck formation) relative to its `1.00–1.32 uM` clinical unbound `Cmax`.