# Tier 1 Primary Audit: Pifusertib (`CHEMBL4297329`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective dosing)*

Pifusertib (`TAS-117`) is an unapproved, investigational Phase 2 oncology pan-AKT allosteric inhibitor (`1.1–6.6 nM` potency) with a narrow clinical therapeutic window (`RP2D = 16 mg/day` QD; febrile neutropenia DLT at `20 mg/day` QD) and `60.0%` Grade >=3 adverse drug reactions in Phase 1 (`PMID:38411735`, `PMID:41475241`). Despite strong in silico docking/MD stability against `EPHX2`, potent systemic AKT blockade precludes safe non-oncology aging repurposing.

---

## 2. Compound Identity, Regulatory Status & Commercial Availability
- **Preferred Name / Synonyms:** Pifusertib (`TAS-117`, `TAS 117`, `UNII-QI52W1ZIIB`)
- **Identifiers:** `CHEMBL4297329` (also cross-linked to `CHEMBL3701747` in PubChem), PubChem `CID:66555816`, CAS `1402602-94-1` (verified via PubChem).
- **Physicochemical Properties:** `MW = 424.5 g/mol`, `XLogP = 2.5`, `RotatableBondCount = 3`, `QED = 0.5113`.
- **SMILES:** `C[C@]1(O)C[C@@](N)(c2ccc(-c3nc4n(c3-c3ccccc3)COc3ccncc3-4)cc2)C1`
- **Commercial / OTC Availability:** **Not approved / not OTC** (`first_approval: None` in ChEMBL; max clinical phase `2.0`). Developed by Taiho for solid tumors and hematologic malignancies; commercially accessible only as a research-grade reagent (e.g., `BDBM126588`, `GLXC-15322`), not as a marketed prescription or OTC product.

---

## 3. Target Novelty & Structural/MD Profile (`EPHX2` / `sEH`)
- **Target:** Bifunctional epoxide hydrolase 2 / soluble epoxide hydrolase (`CHEMBL2409`, UniProt `P34913`).
- **PubMed Novelty:** A PubMed E-utilities search for `(pifusertib OR TAS-117 OR TAS117) AND (EPHX2 OR "epoxide hydrolase")` returned **0 publications**, and ChEMBL contains **0 experimental nM bioactivity records** (`chembl_total_nM_records: 0`) linking pifusertib to `CHEMBL2409`. Thus, EPHX2 targeting is **literature-novel**.
- **In Silico Docking & MD:**
  - Consensus affinity: **`-12.267 kcal/mol`** (`conf1: -12.583 kcal/mol`, `conf2: -11.951 kcal/mol`).
  - Scaffold novelty: **`max_tanimoto = 0.1444`** vs. known ChEMBL EPHX2 ligands.
  - Binding-site engagement: `16` total contacts (`2` polar), engaging catalytic/pocket residues `ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU408_A`, `LEU499_A`, `MET339_A`, `MET419_A`, `PHE267_A`, `PHE387_A`, `PHE497_A`.
  - Molecular Dynamics: **`STABLE_BINDER`** with mean RMSD **`1.221 Å`** and interaction energy **`-43.96 kcal/mol`**.

---

## 4. Known ChEMBL Pharmacology & Off-Target Liability
- **Primary Annotated Mechanism (`CHEMBL4297329`):** Negative allosteric modulator of **Serine/threonine-protein kinase AKT** (`CHEMBL2111353`; AKT1 UniProt `P31749`, AKT2 UniProt `P31751`, AKT3 UniProt `Q9Y243`).
- **Potency (`CHEMBL3701747` kinase assays):**
  - **AKT2 (`CHEMBL2431`):** `IC50 = 1.1 nM`
  - **AKT1 (`CHEMBL4282`):** `IC50 = 6.6 nM`
- **Cellular/Oncology Activity:** `83` quantitative records in `CHEMBL4297329` reflect synergistic cytotoxicity (`CI = 0.217–1.08`) in human multiple myeloma cell lines (`MM1.S`, `NCI-H929`, `OPM-2`), where TAS-117 triggers apoptosis, autophagy, and ER stress (`PMID:24934808`).
- **Repurposing Implication:** Because pifusertib inhibits pan-AKT in the **low-nanomolar range (`1.1–6.6 nM`)**, any systemic exposure intended for EPHX2 engagement will inevitably cause profound on-target AKT pathway suppression (demonstrated clinically by phosphorylated PRAS40 reduction in `PMID:38411735`).

---

## 5. Human Oral Bioavailability, PK & Unbound `Cmax` vs. Affinity
- **Oral Exposure & PK:** Although ChEMBL flags `oral: False` (reflecting unapproved status), TAS-117 is orally bioavailable and dosed orally in all clinical studies (`NCT03017521`, `NCT04770246`, `jRCT2080222728`). Across `8–32 mg/day`, human PK is **dose-proportional** (`PMID:38411735`), with oral $T_{max} \approx 2\text{–}4\text{ h}$, terminal $t_{1/2} \approx 22\text{–}32\text{ h}$, and **3- to 4-fold accumulation** of `Cmax` and `AUC` with repeated once-daily dosing.
- **Unbound `Cmax` vs. Affinity Gap:** Exact quantitative human absolute oral bioavailability (`%F`), plasma protein binding ($f_{u,p}$), and numeric plasma `Cmax` (`ng/mL` / `nM`) at the `16 mg/day` RP2D were not reported in the retrieved PubMed abstracts, and no experimental EPHX2 `IC50`/`Ki` exists. However, clinical pharmacodynamic AKT target engagement (p-PRAS40 suppression and 29.4% hyperglycemia) proves that `16 mg/day` achieves free systemic concentrations well above the `1.1–6.6 nM` AKT `IC50`.

---

## 6. Clinical Safety Assessment
- **Clinical Trial Landscape:**
  - `jRCT2080222728` (Phase 1, `PMID:38411735`, $n=65$ treated): Established `16 mg/day` continuous QD and `24 mg/day` intermittent (`4 days on / 3 days off`, 21-day cycle) as tolerated oncology schedules. In the safety assessment phase (`n=43`), **`98.5%`** experienced AEs/ADRs, with **Grade >=3 AEs in `67.7%`** and **Grade >=3 ADRs in `60.0%`**.
  - `NCT03017521` (Phase 2 K-BASKET, `COMPLETED`, $n=13$, `PMID:33723724`): `16 mg` QD (GI) or `24 mg` intermittent (non-GI) in *PIK3CA/AKT*-mutated refractory tumors.
  - `NCT04770246` / `EudraCT:2020-004770-22` (Phase 1/2, `TERMINATED` due to insufficient accrual, `PMID:41475241`, $n=17$ in Part A): **DLTs** occurred at **`20 mg` QD (febrile neutropenia)** and **`28 mg` intermittent (Grade 3 oral mucositis)**. Common treatment-related AEs (all-grade / Grade >=3) were **rash (`58.8%` / `17.6%`)**, **fatigue (`35.3%` / `1%`)**, **pruritus (`29.4%` / `0%`)**, **hyperglycemia (`29.4%` / `1%`)**, and **decreased appetite (`17.6%` / `0%`)**.
  - `PMID:41986640` reports a single Cowden syndrome (*PTEN*) breast cancer patient with 3.8-year durable stabilization, which does not offset cohort-level oncology toxicity.
- **Disqualifying Safety Risks:** Despite `black_box_warning: 0` (unapproved drug), the **razor-thin margin** between RP2D (`16 mg` QD) and severe DLT (`20 mg` QD febrile neutropenia), high incidence of **Grade >=3 ADRs (`60.0%`)**, **severe rash (`17.6%` Grade >=3)**, **oral mucositis**, and **mechanism-based hyperglycemia (`29.4%`)** make pifusertib clinically unsafe for chronic or intermittent anti-aging repurposing.