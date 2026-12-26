<!-- task_key=red_team_audit:nlrp3_CHEMBL21841 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Red-Team Audit: `nlrp3_CHEMBL21841` (`CHEMBL21841` / PubChem CID `9977253`)

## Verdict: `DOWNGRADE_RISK`
Do **not** allocate additional GPU MD compute to `CHEMBL21841` (`-9.599 kcal/mol`, `STABLE_BINDER`, MD RMSD `1.213 Å`) until experimental NLRP3 binding, commercial/synthetic access, and 5-LOX selectivity are resolved. The `prior_verdict` (`PROMISING_NOVEL`) relies on two faulty premises: that `CHEMBL21841` is an accessible `Catalog` compound and that `1.1 µM` non-redox 5-LOX inhibition is a "safe background."

---

## 1. Scaffold Provenance & PubMed Novelty
- **Literature Identity:** `CHEMBL21841` (`6-[3-Fluoro-5-(4-hydroxy-tetrahydro-pyran-4-yl)-phenoxymethyl]-1-methyl-1H-quinolin-2-one`, SMILES `Cn1c(=O)ccc2cc(COc3cc(F)cc(C4(O)CCOCC4)c3)ccc21`) has **1 total nM bioactivity record** in ChEMBL: `IC50 = 1100.0 nM` (`pChEMBL = 5.96`) against human 5-lipoxygenase (`CHEMBL215`) in **human whole blood** (Assay `CHEMBL618007`, Document `CHEMBL1127840`, `PMID: 8289184`, *J. Med. Chem.* 1994, `10.1021/jm00027a014`).
- **Clinical Series Context:** It is the 4-hydroxytetrahydropyran analog of Zeneca's non-redox 5-LOX inhibitor **ZD2138** (`CHEMBL20403`, ICI-D2138, 4-methoxytetrahydropyran).
- **NLRP3 Novelty & Assay Confounding Risk:** `pubmed_novelty` is empty (`0` PubMed hits for `(ZD2138 OR ICI-D2138) AND NLRP3`; `clinical_trials_count = 0`). There is **zero experimental evidence** that `CHEMBL21841` engages NLRP3. Crucially, 5-LOX inhibition suppresses leukotriene-driven NF-κB priming (Signal 1), which can indirectly blunt macrophage/microglial NLRP3/IL-1β output—creating a major **false-positive risk** in cell-based inflammasome assays unless direct biophysical NLRP3 binding is proven.

---

## 2. Oral `%F`, Unbound `Cmax` vs. `IC50` Realism
- **Physicochemical Profile:** MW `383.42`, ALogP `3.25` (PubChem XLogP `2.4`), TPSA `60.69 Å²`, HBD `1`, HBA `5`, rotatable bonds `4`, QED `0.75`, Ro5 violations `0`.
- **Active Primary Pharmacology at ~1 µM:** The `1.1 µM` 5-LOX `IC50` (`CHEMBL618007`) was measured in **human whole blood**, which already incorporates plasma protein binding. Consequently, if oral dosing achieves systemic exposure sufficient to engage an unvalidated NLRP3 target (typically sub-µM to low-µM unbound `Cmax` for early hits), **5-LOX inhibition is already pharmacologically active**—it is not a clean selectivity window.
- **PK Extrapolation Risk:** `pubmed_pk_safety` is empty (`%F` and `Cmax` unmeasured for `CHEMBL21841`). While parent `ZD2138` (`CHEMBL20403`) showed oral activity and an ~12 h human half-life in early volunteer studies (before failing to attenuate late-phase allergen-induced bronchoconstriction in Phase II asthma studies), replacing the 4-methoxy group with a free tertiary alcohol (`HBD = 1`, lower XLogP `2.4`) introduces potential Phase II conjugation/clearance differences that remain completely uncharacterized.

---

## 3. Chronic vs. Pulse Regimen Safety (DILI, hERG, BBB, Off-Target)
- **On-Target Primary Pharmacology (5-LOX):** Chronic systemic 5-LOX blockade impairs leukotriene (`LTB4`, `CysLT`) signaling needed for innate host defense and neutrophil recruitment—undesirable for chronic aging/geroprotection unless pulse-dosed or proven dispensable at NLRP3-active doses.
- **DILI & hERG:** Zero hepatotoxicity or hERG patch-clamp data exist for `CHEMBL21841`. Non-redox quinolone 5-LOX inhibitors avoid the iron-chelation/redox liability of hydroxamates (e.g., zileuton), and `CHEMBL21841` lacks a basic amine, which lowers classical hERG risk; however, chronic hepatic safety of the N-methyl-2-quinolone / aryloxymethyl-ether core and any reactive metabolism remain unverified.
- **BBB Permeability:** TPSA `60.69 Å²`, MW `383.4`, HBD `1`, XLogP `2.4` fall within typical CNS-permeable space, but P-gp efflux and brain/plasma `Kp,uu` are unknown.

---

## 4. CAS & Commercial Vendor Access (`Catalog` Misclassification)
- `pubchem_cas` is empty (`[]`), and PubChem `SourceCategories` for CID `9977253` lists **zero commercial chemical vendors** (only curation/patent/legacy sources: `BindingDB`, `ChEMBL`, `SureChEMBL`, `PATENTSCOPE (WIPO)`, `Google Patents`, `IBM`, `MolGenie`, `ChemSpider`, `DiscoveryGate`, `NextBio`, `Thomson Pharma`).
- The `phase: "Catalog"` label is therefore unsupported; acquiring `CHEMBL21841` likely requires custom synthesis (e.g., via `PMID: 8289184` routes).

---

## 5. Gating Criteria Before Any Further Compute
1. **Verify physical access** (confirm custom synthesis cost or check whether commercially sourced `ZD2138` / `CHEMBL20403` docks/binds comparably).
2. **Direct biophysical NLRP3 binding** (SPR/MST/nanoDSF or MCC950-site competition) paired with **whole-blood 5-LOX counter-screen** (`IC50` ratio >30–100× over NLRP3).
3. **ADME/Tox triage:** hERG, human hepatocyte clearance/DILI markers, MDCK-MDR1 efflux, and mouse oral PK (`%F`, unbound `Cmax`).