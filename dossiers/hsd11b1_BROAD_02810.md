# Primary Scientific Audit: MK-2295 (`BROAD_02810`) vs. 11β-HSD1 (`CHEMBL4235`)

## Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`)
- **Target:** 11-beta-hydroxysteroid dehydrogenase 1 (11β-HSD1; `CHEMBL4235`, UniProt `P28845`)
- **Docked Compound:** `MK-2295` (`NGD-8243`, `CHEMBL214796`, PubChem `CID 11247522`, CAS `573678-04-3`)

MK-2295 is a discontinued Phase 2 **TRPV1 (`CHEMBL4794`) antagonist** developed for pain (`NCT00387140`). Although docking predicts strong binding to 11β-HSD1 (`-10.244 kcal/mol`) with zero prior literature linking MK-2295 to `HSD11B1`, systemic exposure causes dose-limiting **on-target hyperthermia and prolonged impairment of noxious heat sensation (burn/scalding risk)** at nanomolar plasma concentrations (`PMID:22520471`, `PMID:31926897`). In addition, a chemical-registry mismatch exists between the docked quinazoline (`CID 11247522`) and a second structure indexed under `MK-2295` in PubChem (`CID 126961388`, CAS `1855897-95-8`).

---

## 1. Chemical Identity & Registry Discrepancy
- **Docked Structure (`TASK JSON`):** `FC(F)(F)c1ccc(Nc2ncnc3cc(-c4ncccc4C(F)(F)F)ccc23)cc1` — 4-aminoquinazoline scaffold (`CHEMBL214796`, `CID 11247522`, CAS `573678-04-3`, synonyms `NGD-8243`, `MK-2295-005`; MW `434.34 Da`, `alogP = 6.47`, `QED = 0.3755`).
- **Pre-fetched PubChem Mismatch:** PubChem `CID 126961388` (CAS `1855897-95-8`, UNII `X7ZL2B4O1U`, MW `586.7 Da`) is a distinct fluorophenyl-pyrimidinyl-methylpiperazinyl-nicotinic acid mesylate salt also annotated as `MK-2295`.
- **Commercial / OTC Availability:** Research chemical only (`573678-04-3` / `1855897-95-8` sold by chemical suppliers); **not FDA/EMA-approved, not marketed, and not available OTC**.

---

## 2. Target Novelty & In Silico Docking Assessment
- **Literature Novelty (`EuropePMC`):** `0` co-occurrences for `("MK-2295" OR "NGD-8243" OR "MK2295")` with `HSD11B1` / `11beta-HSD1` / `hydroxysteroid dehydrogenase` (versus `33` hits for `"MK-2295"` and `3` for `"NGD-8243"`, predominantly TRPV1/pain studies). No experimental `IC50` or `Ki` exists against `CHEMBL4235` (`P28845`).
- **Docking & Scaffold Novelty:** Consensus score `-10.244 kcal/mol` (`conf1 = -9.693 kcal/mol`, `conf2 = -10.796 kcal/mol`), `max_tanimoto = 0.2`, `14` contacts (`3` polar) engaging catalytic/cofactor pocket residues (`SER170_A`, `NDP501_A`, `ALA172_A`, `LEU171_A`, `ILE121_A`, `LEU126_A`, `GLY216_A`, `LEU217_A`, `ALA223_A`, `MET233_A`).

---

## 3. ChEMBL Pharmacology, Off-Targets & Exposure vs. Affinity
- **Primary Pharmacology (`CHEMBL214796`):** Potent polymodal antagonist of human TRPV1 (`CHEMBL4794`, `IC50 = 0.8–1.1 nM`, `pChEMBL = 8.96`, `PMID:16870426`) and rat TRPV1 (`CHEMBL5102`, `IC50 = 1.4 nM`).
- **ChEMBL Off-Target / Toxicity Panel:** Low `KCNH2` (hERG, `CHEMBL240`) inhibition (`8.0%`), minimal `HDAC6` (`CHEMBL1865`) or DNA glycosylase inhibition (`<27%`), and no gross cytotoxicity in `U2OS` or `HEK-293T` growth-rate assays (`0.71–1.0`).
- **Pharmacokinetics & Exposure Window:**
  - *Rat PK (`CHEMBL376`, `PMID:16870426`, `PMID:18662872`):* Oral `F = 8.0–99.0%` (formulation-dependent), `T1/2 = 8.0–8.1 h`, `CL = 23.0 mL/min/kg`, `Vdss = 12.5–13.0 L/kg`, `Cmax = 29.93–232.54 nM`. Poor aqueous solubility (`0.0–16.0 ug/mL`) and `3.0%` microsomal stability metric in ChEMBL.
  - *Human PK/PD:* Absolute human oral `%F` and unbound `Cmax` are unpublished (`NCT00387140` has `hasResults = False`). However, Phase 1/2 PK/PD modeling (`PMID:31926897`) established human plasma `EC50` values of `57.9 nM` (capsaicin-induced dermal vasodilation), `69.9 nM` (core body temperature elevation), `267 nM` (warmth sensation impairment), and `292 nM` (hot-water hand withdrawal delay).
  - *Affinity Mismatch:* Even if unvalidated docking (`-10.244 kcal/mol`) translated to double-digit nanomolar 11β-HSD1 binding, required plasma concentrations would saturate TRPV1 (`IC50 = 0.8–1.1 nM`) and overlap directly with the human hyperthermia `EC50` (`69.9 nM`).

---

## 4. Clinical Safety & Discontinuation Rationale
- **Clinical History:** Investigated by Merck Sharp & Dohme (`NCT00387140`, Phase 2, `N = 89`, postoperative dental pain, `COMPLETED`, no results posted) and discontinued from development (`PMID:22520471`).
- **Mechanism-Based Liabilities:**
  1. **Hyperthermia:** Systemic blockade of proton/polymodal TRPV1 activation disrupts thermoregulation, causing acute core body temperature increases (`EC50 = 69.9 nM`, `PMID:31926897`).
  2. **Thermal Injury / Burn Risk:** Blunted perception of noxious heat (`EC50 = 267–292 nM`) with prolonged elevation of heat-pain thresholds persisting even after drug clearance (`PMID:22520471`), creating unacceptable accidental burn/scalding risk—especially for chronic or intermittent geroprotective use in older adults.