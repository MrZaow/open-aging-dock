<!-- task_key=red_team_audit:15pgdh_CHEMBL4435184 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `15pgdh_CHEMBL4435184` (`CHEMBL4435184` / CID `71725026`)

**Verdict:** `DOWNGRADE_RISK` — **Do not spend additional GPU MD compute** prioritizing this molecule as `PROMISING_NOVEL`. While docking/MD suggests stable binding in `NAD302_A` (`-10.745 kcal/mol`, mean RMSD `1.88 Å`, QED `0.71`, PAINS `0`), the prior assessment understates major pharmacological, structural, PK, and procurement liabilities.

---

### 1. Rebuttal of `prior_reason`: Confirmed Full D3R Agonist from a Patented CNS Series
* **Prior claim:** *"only weak 1.6 uM D3 off-target activity"*
* **Verified reality:** ChEMBL provenance (`CHEMBL4402608`, PMID `32342685`, *J. Med. Chem.* 2020; and patent `CHEMBL5729677` / `US-11634404-B2`, 2023) proves `CHEMBL4435184` (`KUC113711N` / `KSC-355-100-020`) is not a benign catalog hit—it is a medicinal chemistry analog from the **ML417 selective D3 dopamine receptor (D3R) agonist optimization campaign**.
* In ChEMBL (`CHEMBL4406524` / `CHEMBL4406531`; PubChem AID `1607335`), `CHEMBL4435184` is a **full agonist** at human D3R (`EC50 = 1600.0 nM`, `pChEMBL = 5.80`, **`Emax = 98.0%`** relative to dopamine in PathHunter $\beta$-arrestin recruitment), with selectivity over D2R (`IC50 > 50,000 nM` in `CHEMBL4406527`).
* **BBB / CNS Risk:** With MW `377.49`, `PSA = 48.57 Å²`, `HBD = 1`, `XLogP = 4.1` (`ALogP = 3.57`), and a basic aryl-piperazine amine, the scaffold is built for **brain penetration** (the ML417 series is CNS-penetrant). Peripheral 15-PGDH inhibition does not require CNS entry; brain-penetrant full D3R agonism introduces acute dopaminergic liabilities (nausea/emesis, orthostatic hypotension, somnolence, behavioral effects) whenever systemic unbound concentrations approach the high-nM to low-µM range.

---

### 2. PubMed Novelty & `NAD302_A` Cofactor-Pocket Realism
* **Zero target novelty/validation:** `pubmed_novelty` (`[]`), `pubmed_pk_safety` (`[]`), and `clinical_trials_count` (`0`) confirm zero experimental 15-PGDH biochemical, cellular, or in vivo data exist for `CHEMBL4435184`.
* **Cofactor competition barrier (`NAD302_A`):** Unlike validated 15-PGDH inhibitors (`SW033291`, $K_i \approx 0.1\text{ nM}$, which binds tightly to the `15-PGDH–NAD+` binary complex, or clinical oral candidate `MF-300`), `CHEMBL4435184` is modeled in the **`NAD302_A` (NAD+) pocket**. Any reversible ligand competing directly against physiological intracellular NAD+ (typically sub-millimolar, ~200–500 µM) suffers a severe Cheng–Prusoff potency shift in cells and poses broad off-target selectivity risks across human Rossmann-fold SDR dehydrogenases.

---

### 3. Oral %F, Unbound Plasma $C_{\max}$ vs $\text{IC}_{50}$, and Safety Margins
* **Unbound $C_{\max}$ vs $\text{EC}_{50}$ / $\text{IC}_{50}$ realism:** Because no 15-PGDH $\text{IC}_{50}$ exists and NAD+-site ligands require high unbound intracellular exposure to displace endogenous NAD+, achieving target engagement without triggering `1.6 µM` D3R full agonism (`Emax = 98%`) creates a narrow or inverted therapeutic index.
* **Metabolic / Oral %F risk:** The `4-ethylphenoxyethyl-piperazine` motif (`XLogP 4.1`) presents multiple CYP soft spots (benzylic oxidation at the 4-ethyl substituent, O-dealkylation of the aryl ether, and piperazine N-dealkylation), risking high first-pass clearance and poor oral bioavailability unless experimentally profiled.
* **hERG & DILI:** No compound-specific hERG or DILI assays exist (`pubmed_pk_safety: []`). Structurally, a lipophilic (`XLogP 4.1`) basic tertiary piperazine flanked by aromatic rings (indole-2-carboxamide + ethylphenyl ether) matches a classic **hERG channel blocker pharmacophore**, requiring direct patch-clamp clearance before progression.
* **Chronic vs Pulse Regimen & On-Target Pharmacology:** 15-PGDH inhibition elevates $\text{PGE}_2$. While short-term Phase 1 data for `MF-300` (SAD to 800 mg; MAD 200 mg/day × 5 days) and preclinical `SW033291` pulse dosing support acute regenerative safety, **chronic** systemic $\text{PGE}_2$ elevation carries mechanistic GI (motility/secretion, diarrhea), hemodynamic (vasodilation), and context-dependent proliferative/inflammatory risks. For `CHEMBL4435184`, even acute pulse dosing at high $C_{\max}$ risks D3R activation and QT/hERG liabilities.

---

### 4. CAS, Vendor Access, and IP Status
* Despite `"phase": "Catalog"`, **`pubchem_cas` is empty (`[]`)** and PubChem lists **no commercial Chemical Vendors** (`404 NotFound`).
* Synonyms (`KUC113711N`, `KSC-355-100-020`, `BDBM50528052`) trace to the University of Kansas Specialized Chemistry Center library, and the chemical matter falls under patent **`US-11634404-B2`** (2023). Acquisition requires custom synthesis and IP freedom-to-operate review rather than off-the-shelf catalog ordering.

---

### Recommended Next Steps (Only If Scaffold Remains of Interest)
1. **Halt further GPU MD** on `NAD302_A` for this compound; prioritize non-NAD+-competitive / binary-complex (`15-PGDH–NAD+`) scaffolds.
2. If pursued at all, run a **15-PGDH enzymatic $\text{IC}_{50}$ assay ($\pm$ high physiological NAD+)** alongside a **hERG patch-clamp** and **D3R counter-screen** before any analog synthesis.