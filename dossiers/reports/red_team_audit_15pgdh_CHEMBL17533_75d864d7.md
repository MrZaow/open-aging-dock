<!-- task_key=red_team_audit:15pgdh_CHEMBL17533 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit Summary: `15pgdh_CHEMBL17533` (`CHEMBL17533`)

**Verdict:** `DOWNGRADE_RISK` — Recommend **halting additional GPU MD compute** on `CHEMBL17533`. The `PROMISING_NOVEL` prior verdict rests on a mischaracterization of its primary pharmacology, a borderline MD trajectory (`2.99 Å` mean RMSD) inside a high-competition cofactor pocket (`NAD302_A`), scaffold-level mechanism-antagonistic off-targets (COX/PGE2 synthesis inhibition), and lack of verified CAS/commercial vendor access.

---

### 1. Challenge to `prior_verdict` & `prior_reason`
- **Mischaracterized "benign" CysLT1 pharmacology (Ritolukast thio-isostere):** `CHEMBL17533` (`CID 14548135`, `O=S(=O)(Nc1cccc(SCc2ccc3ccccc3n2)c1)C(F)(F)F`) is the direct thioether (`-S-CH2-`) bioisostere of **Ritolukast** (`CHEMBL17344`, Wy-48,252, `O=S(=O)(Nc1cccc(OCc2ccc3ccccc3n2)c1)C(F)(F)F`), a discontinued Phase II CysLT1 antagonist (`max_phase = 2.0`). In `CHEMBL1124479` (PMID `2498516`, *J. Med. Chem.* 1989; PubChem AIDs `76252`, `76254`, `76447`), `CHEMBL17533` was designed specifically as an orally active LTD4/CysLT1 antagonist, producing **97% peroral (PO) inhibition** and **85% intraduodenal inhibition** of LTD4-induced bronchoconstriction (and **59% PO inhibition** of ovalbumin-induced bronchoconstriction) in guinea pigs at 25 mg/kg. This is potent primary CysLT1 pharmacology, not benign background.
- **Invalid sibling comparison (`CHEMBL17809`):** `CHEMBL17809` (`O=S(=O)(Nc1cccc(OCc2cnc3ccccc3c2)c1)C(F)(F)F`) is a regioisomeric analog that scored `-3.0%` inhibition in the same 1989 screen (`CHEMBL1124479`). Lack of CysLT1 activity in an inactive regioisomer does not validate 15-PGDH selectivity or safety for `CHEMBL17533`.
- **Direct pharmacodynamic antagonism (COX / PGE2 synthesis inhibition):** Parent Ritolukast (`CHEMBL17344`) binds CysLT1 at `Ki = 35 nM` (`Kd = 23.99 nM`, `pKB = 7.7–7.8`; `CHEMBL1125472`, `CHEMBL1125922`) and inhibits **5-lipoxygenase** (`IC50 = 2,000–4,600 nM`), **cyclooxygenase** (`IC50 = 3,300–9,100 nM`), and **PGE2 synthesis** in mouse peritoneal macrophages (`IC50 = 4,300 nM`; `CHEMBL1125472`, `CHEMBL1124940`). Because 15-PGDH inhibition seeks to **elevate** tissue PGE2, scaffold-driven COX/PGE2-synthesis inhibition directly antagonizes the target mechanism.
- **Target pocket & MD fragility:** `CHEMBL17533` is docked onto **`NAD302_A`** (the conserved Rossmann-fold NAD+ cofactor site) rather than the substrate-selective PGE2 cleft used by validated 15-PGDH inhibitors (e.g., SW033291). Competing against ~0.3–1 mM intracellular NAD+/NADH creates a steep cellular shift and risks broad SDR/dehydrogenase promiscuity. Moreover, `md_rmsd_mean_A = 2.99 Å` sits right at the `3.0 Å` stability threshold, indicating marginal pose retention.

---

### 2. Novelty, PK Realism, Safety & Access Audit
- **PubMed Novelty & ChEMBL Status:** `0` PubMed/ChEMBL links exist between `CHEMBL17533` (or Ritolukast) and human 15-PGDH (`CHEMBL1293255`, which has `26,086` ChEMBL records). `0` clinical trials exist for `CHEMBL17533`; parent Ritolukast stalled after Phase II.
- **Oral %F & Unbound Cmax vs IC50 Realism:** Parent Ritolukast shows oral bioavailability `F = 49–102%` with highly variable half-life (`T1/2 = 0.5–17.7 h`, `CHEMBL1125472`). However, `CHEMBL17533` combines high lipophilicity (`XLogP = 4.4`, `ALogP = 4.79`, MW `398.43`) with an acidic aryl trifluoromethanesulfonamide (`-NH-SO2-CF3`), predicting very high plasma protein binding (`fu << 0.02`) and low free plasma Cmax. Reaching free intracellular concentrations high enough to displace NAD+ at 15-PGDH without saturating CysLT1 (nanomolar) or inhibiting COX/5-LOX (low micromolar) is pharmacologically unrealistic. Additionally, the `-S-CH2-` thioether introduces a metabolic soft spot (CYP/FMO S-oxidation to sulfoxide/sulfone) relative to Ritolukast's ether.
- **Chronic vs. Pulse Regimen Safety:**
  - *DILI / Class Liability:* `-lukast` CysLT1 antagonists carry clinical hepatotoxicity/DILI warnings (e.g., zafirlukast), and lipophilic acidic sulfonamides (`ALogP 4.79`) carry mitochondrial uncoupling / DILI risk on chronic dosing; parent Ritolukast was discontinued in development.
  - *On-Target & Neuro/CV Risks:* Chronic systemic 15-PGDH inhibition raises sustained PGE2-driven proliferative/tumor-microenvironment concerns (favoring pulse dosing only). CysLT1 antagonists also carry class neuropsychiatric warnings, and the lipophilic quinoline scaffold (`XLogP 4.4`, PSA `59.06 Å²` in ChEMBL / `92.7 Å²` in PubChem) warrants hERG counter-screening despite its acidic sulfonamide lowering basicity.
- **CAS & Vendor Access:** `pubchem_cas` is empty (no indexed CAS number). PubChem xrefs list only `DiscoveryGate`, `ChEMBL`, and `MolGenie`, with **no commercial catalog vendor availability** confirmed (`Catalog` phase reflects ChEMBL database status, not purchasability; custom synthesis would be required).

---

### 3. Recommendation
Downgrade to **`DOWNGRADE_RISK`**. Do not allocate further GPU MD compute to `CHEMBL17533`. If the scaffold is ever revisited experimentally, prioritize non-NAD+-competitive substrate-site chemotypes with verified commercial sourcing and counter-screen against CysLT1 (`CHEMBL5645`) and COX/PGE2 synthesis (`CHEMBL2095157`).