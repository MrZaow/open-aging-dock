<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01734 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: EVP4593 (QNZ) -> 15-PGDH (`15pgdh_BROAD_01734`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Preclinical PK and Human Exposure Gaps
- **Clinical Status**: Strictly preclinical quinazolinediamine tool (`EVP4593` / `QNZ`; `CHEMBL522502`, `max_phase=None`, `0` ClinicalTrials.gov studies, OpenFDA `404`).
- **Human & Animal PK**: **Zero human `%F`, `Cmax`, `fu`, `t1/2`, or CSF/BBB PK** values exist. In rodent models (Huntington's, diabetic retinopathy, noise/3-NP hearing loss, myeloma xenografts), `EVP4593` was dosed parenterally (i.p. or caudal vein i.v.; `PMID:35871734`, `PMID:33913264`, `PMID:42440520`) without published plasma `Cmax` or oral `%F`. Properties (`MW 356.43`, `ALogP 4.66`, `PSA 73.06 A^2`, `HBD 2`, `0` Ro5, `QED 0.49`) permit cell/tissue entry, and `PDR5` efflux modulation was observed in yeast (`PMID:37179969`).

## 2. ChEMBL Potency, Mitochondrial Toxicity, and Cytotoxicity
- **Potent Polypharmacology (`3` potent ChEMBL records)**: Inhibits **NF-kappaB activation (`IC50 = 11.0 nM`, `pChEMBL = 7.96`, `PMID:19726185`)**, *Plasmodium berghei* liver-stage infection (`IC50 = 12.0 nM`, `pChEMBL = 7.92`, `PMID:22586124`), *P. falciparum* (`IC50 = 1,170 nM`), and neuronal `TRPC6`-mediated store-operated calcium entry (`nSOCE`, `PMID:31055008`, `PMID:36555369`). Zero experimental `15-PGDH` bioactivity in ChEMBL; docking `-10.36 kcal/mol` (`STABLE_BINDER`, `1.051 A`).
- **Mitochondrial Complex I & Apoptotic Toxicity**: `EVP4593` directly inhibits **mitochondrial respiratory Complex I (`NADH-ubiquinone oxidoreductase`)** at the quinone pocket with **`IC50 = 14–25 nM`** in isolated mitochondria (`PMID:37179969`, `PMID:36349549`), triggering **reactive oxygen species (ROS) generation, ATP depletion, and mitochondrial structural fragmentation** (`PMID:37179969`, `PMID:35577908`). Although HepG2 acute cytotoxicity `IC50` was `59,000 nM` (`PMID:22586124`), `QNZ` suppresses fibroblast proliferation (`PMID:37175413`), induces ER-stress/mitochondrial **caspase-9/-8/-3 and PARP-mediated apoptosis** (`Mcl-1`, `SIRT1`, `p-Chk2`, `CDK4` loss in myeloma; `PMID:42440520`), and impairs non-fermentable growth above `15–25 uM` (`PMID:37179969`).

## 3. Audit Rationale
- **Conclusion**: Absent human PK paired with `14–25 nM` mitochondrial Complex I respiration toxicity (ROS/ATP collapse, `PMID:37179969`), `11 nM` NF-κB immunosuppression (`PMID:19726185`), and apoptotic cytotoxicity (`PMID:42440520`) imposes `PK_SAFETY_BLOCK`.