# Primary Scientific Audit: Nesuparib (CHEMBL5095245) vs. 15-PGDH (CHEMBL1293255)

**Verdict & Regimen Classification:** `REJECTED_CLINICAL_SAFETY`

---

## 1. Compound Identification & Commercial Status
- **Name / Synonyms:** Nesuparib (`JPI-547`, `NOV140201`), Onconic Therapeutics / Jeil Pharmaceutical
- **Identifiers:** `CHEMBL5095245` | PubChem `CID 124134768` | CAS `2055357-64-5`
- **Physicochemical Profile:** MW `400.5 Da`, `XLogP = 1.8`, `3` rotatable bonds, `QED = 0.7023`
- **Commercial / OTC Availability:** **Not commercially marketed and not OTC.** Nesuparib is an unapproved, investigational Phase 1/2 oncology agent restricted to clinical trials and research-grade chemical supply.

---

## 2. Target Novelty & In Silico Binding Assessment (15-PGDH)
- **Aging Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, `UniProt: P15428`).
- **Literature Novelty (`PubMed`):** **0 publications** link nesuparib (`JPI-547`) to `15-PGDH` / `HPGD`. All indexed literature (`PMID:42286682`, `PMID:42092176`, `PMID:41514313`, `PMID:40959288`) concerns oncology indications via PARP1/2 and tankyrase 1/2 inhibition.
- **Computational Profile:** Consensus docking `-10.779 kcal/mol` (`-11.138` / `-10.42 kcal/mol`), `max_tanimoto = 0.2235`, `18` contacts (`4` polar) involving `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A`, and `STABLE_BINDER` MD behavior (`RMSD = 1.094 Å`, interaction energy `-43.05 kcal/mol`). Despite favorable predicted binding, there is zero biochemical or cellular validation against `P15428`.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
Nesuparib is a **picomolar-to-low-nanomolar multi-kinase and DNA-repair/Wnt inhibitor** rather than a selective 15-PGDH ligand:
- **ACK1 / TNK2 (`CHEMBL4599`):** `IC50 = 1.48 nM` (`pChEMBL = 8.83`)
- **PARP1 (`CHEMBL3105`):** `IC50 = 2.35 nM` (`pChEMBL = 8.63`)
- **TNK1 (`CHEMBL5334`):** `IC50 = 5.07 nM` (`pChEMBL = 8.29`)
- **Additional Verified Primary Pharmacology:** Dual inhibition of **PARP1/2** and **Tankyrase 1/2 (TNKS1/2)** causing chromatin PARP1 trapping, suppression of homologous recombination (`RAD51`), disruption of Wnt/β-catenin and YAP/Hippo signaling, G2/M cell-cycle arrest, and apoptosis (`PMID:40959288`, `PMID:42092176`, `PMID:42286682`).

---

## 4. Human Oral Bioavailability, PK & Exposure vs. Affinity
- **Clinical Dosing & PK (`NCT04335604`, Phase 1):** Evaluated at `50–200 mg QD` orally in 21-day cycles; `MTD = 200 mg QD`, `RP2D = 150 mg QD`. Oral absorption was demonstrated with `Tmax = 0.25–8 h`, apparent terminal `t1/2 = 18–31 h`, and dose-proportional mean `Cmax` and `AUC` (`50–200 mg`), achieving ~`53%` PAR inhibition in peripheral PBMCs at `Cmax`.
- **Unreported Quantitative Parameters:** Exact human absolute oral bioavailability (`%F`), unbound fraction (`fu`), and quantitative plasma `Cmax` (`ng/mL` or `nM`) are not publicly disclosed in peer-reviewed full text (a dedicated food/ethnicity PK study, `NCT07570186`, is not yet recruiting).
- **Exposure–Selectivity Mismatch:** Achieving ~53% PBMC PAR inhibition in humans confirms unbound systemic exposure reaches the **low-nanomolar range** (`~1–10 nM`), directly engaging `PARP1` (`IC50 = 2.35 nM`), `ACK1` (`1.48 nM`), `TNK1` (`5.07 nM`), and `TNKS1/2`. Any systemic dose capable of engaging an unvalidated off-target like 15-PGDH will unavoidably trigger full cytotoxic/genotoxic on-target pharmacology.

---

## 5. Clinical Safety & Geroscience Suitability
- **Clinical Toxicities (`NCT04335604`, `PMID:41514313`, `NCT05257993`):**
  - **High-Grade Adverse Events:** `59.1%` of Phase 1 patients experienced Grade 3/4 treatment-related adverse events requiring dose interruptions or reductions.
  - **Hepatotoxicity (DLTs):** Dose-limiting Grade 3 ALT/AST elevations occurred at `100 mg` and `200 mg` QD.
  - **Myelosuppression:** Anemia, thrombocytopenia, and neutropenia each occurred in `>20%` of patients (consistent with PARP2 trapping in bone marrow progenitors), requiring intermittent schedules (e.g., `5 days on / 2 days off` at `12.5–25 mg` in chemotherapy combinations).
- **Mechanistic Contraindication for Aging:** `15-PGDH` inhibition in geroscience aims to preserve `PGE2` to promote stem-cell tissue regeneration. By contrast, nesuparib induces **DNA-damage cytotoxicity, G2/M arrest, bone marrow suppression, hepatotoxicity, and Wnt/β-catenin blockade** (`TNKS1/2` inhibition impairs intestinal crypt and tissue stem-cell renewal). It is active exclusively in oncology trials (`NCT06502743`, `NCT05257993`, `NCT05475184`, `NCT07364422`, `NCT07370818`, `NCT07891169`).

**Regimen Fit:** `REJECTED_CLINICAL_SAFETY` — unacceptable genotoxic, myelosuppressive, hepatotoxic, and anti-regenerative (PARP1/2 + TNKS1/2 + ACK1/TNK1) safety liabilities for any chronic or intermittent aging regimen.