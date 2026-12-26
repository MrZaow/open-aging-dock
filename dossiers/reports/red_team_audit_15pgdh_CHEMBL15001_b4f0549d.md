<!-- task_key=red_team_audit:15pgdh_CHEMBL15001 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `15pgdh_CHEMBL15001` (`CHEMBL15001`)

**Audit Verdict:** `DOWNGRADE_RISK` (halt additional GPU MD compute pending wet-lab & sourcing verification)

---

### 1. Challenge to `prior_verdict` (`PROMISING_NOVEL`) & `prior_reason`
- **Cofactor-Site (`NAD302_A`) Artifact Risk:** `CHEMBL15001` (`4-hydroxy-3-[(3-methylphenyl)methylsulfanyl]-6-phenylpyran-2-one`; CID `54681225`) scored `-10.479 kcal/mol` with `1.26 Å` MD RMSD **onto `NAD302_A`**. In human 15-PGDH (UniProt `P15428`, PDB `2GDZ`), potent validated inhibitors such as `SW033291` (`CHEMBL4070789`, `Ki = 0.06 nM`) and `CHEMBL6151495` (`IC50 = 0.05 nM`) occupy the prostaglandin substrate cleft adjacent to NAD+, engaging `Ser138`, `Tyr151`, and `Gln148` rather than displacing the cofactor. Direct competition at `NAD302_A` would face massive intracellular NAD+ competition and high promiscuity across human `NAD(P)+`-dependent SDR enzymes (`SDR36C1` homologs).
- **Zero Experimental 15-PGDH Evidence:** `CHEMBL1293255` (human 15-PGDH) contains `26,086` bioactivity records, yet `CHEMBL15001` has **0** tested records on 15-PGDH or any dehydrogenase. Its sole ChEMBL record (`CHEMBL243`, HIV-1 protease, `IC50 = 8,540 nM`, `pChEMBL = 5.07`, assay `CHEMBL763239`, doc `CHEMBL1149949`) and PubChem BioAssays (AID `162183`, `1963988`, `2061329`) reflect legacy anti-HIV screening (`Q72874`).
- **Chemical Novelty Caveat:** While PubMed links `CHEMBL15001` to 15-PGDH in **0** papers (`pubmed_novelty: []`), the scaffold is **not** novel chemical matter—it is a 1996 Pharmacia/Upjohn-era nonpeptidic HIV-1 protease lead series (*Bioorg Med Chem Lett*, `CHEMBL1149949`, alongside para-tolyl analog `CHEMBL14262`, `IC50 = 4,580 nM`, `pChEMBL = 5.34`).

---

### 2. Oral %F, Unbound Plasma `Cmax` vs. `IC50` Realism
| Property | Value (ChEMBL / PubChem) | PK / Developability Implication |
| :--- | :--- | :--- |
| Formula / MW | `C19H16O3S` / `324.40` | Compact (`23` heavy atoms, `QED 0.71`, `0` Ro5 violations) |
| Lipophilicity | `alogp 4.61` / `XLogP 4.4` | High lipophilicity; metabolic & PPB liability |
| Polarity / Rotatable Bonds | `TPSA 50.44` (ChEMBL) / `71.8 Å²` (PubChem), `RTB 4`, `HBD 1`, `HBA 4` | Acidic 4-hydroxy-2-pyrone enol is ionized at pH 7.4 |
| Metabolic Soft Spot | Benzylic thioether (`-S-CH2-`) | Prone to CYP S-oxidation (sulfoxide/sulfone) & S-dealkylation |

- **High Plasma Protein Binding (PPB) Trap:** 4-Hydroxy-2-pyrones behave as lipophilic vinylogous acids (structurally related to 4-hydroxycoumarins). Literature on this chemotype highlights very high serum protein binding, severely depressing unbound `Cmax,u` and shifting cellular `IC50` upward. Without sub-10 nM intrinsic 15-PGDH potency, achieving pharmacologically relevant unbound exposure against intracellular NAD+ is unrealistic.

---

### 3. Chronic vs. Pulse Regimen Safety & Off-Target Risks
- **On-Target Biology (Chronic vs. Pulse):** 15-PGDH degrades `PGE2`. While recent studies support pulse/acute or localized inhibition for tissue regeneration and fibrotic/neurodegenerative indications (`PMID: 40643509`, `42398271`, `42419638`, `42748895`), endogenous 15-PGDH functions as a **tumor suppressor** (`PMID: 40708835`). ClinicalTrials.gov (`NCT01403103`, `NCT01465113`, `NCT01647776`, `NCT00923949`, `NCT01661764`) exclusively investigates *upregulating* 15-PGDH for cancer prevention; **chronic systemic dosing** poses on-target pro-tumorigenic (`PGE2`-driven GI/epithelial neoplasia) and inflammatory risks, restricting viability to **intermittent/pulse regimens**.
- **Scaffold-Specific Toxicities:**
  - **Coagulation / VKOR & Albumin Displacement:** Direct structural lineage to 4-hydroxycoumarin anticoagulants (phenprocoumon/warfarin) warrants counter-screening against VKOR / clotting pathways.
  - **DILI Risk:** `alogp = 4.61` combined with an oxidizable benzylic thioether (`-S-CH2-`) creates reactive-metabolite / S-dealkylation risk under chronic exposure.
  - **hERG & BBB:** Lacks a basic amine (lowering classic hERG pharmacophore risk, though `alogp 4.61` with `3` aromatic rings still merits screening); anionic enolate state at pH 7.4 plus high PPB limits free brain `Kp,uu`.

---

### 4. CAS & Vendor Access
- **Sourcing Gap:** Despite `"phase": "Catalog"`, PubChem records **no CAS number** (`pubchem_cas: []`) and **no commercial Chemical Vendors** (`404 PUGVIEW.NotFound` on `CID 54681225`; synonyms limited to `CHEMBL15001`, `SCHEMBL6964536`, `BDBM50287037`, `WMSBSVNHGFBMSQ-UHFFFAOYSA-N`). Wet-lab testing will likely require custom synthesis or legacy archive retrieval.

---

### 5. Recommended Gate Before Any Further Compute
1. **Do not allocate additional GPU MD compute** to `CHEMBL15001` in its current state.
2. Verify physical sample availability/synthesis feasibility; if sourced, run a **15-PGDH (`P15428`) enzymatic IC50 assay +/- 1 mM NAD+ titration** plus an **SDR dehydrogenase selectivity panel**, **PPB (`fu,p`)**, and **VKOR/coagulation counter-screen** before any further modeling.