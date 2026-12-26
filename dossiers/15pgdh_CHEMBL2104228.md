# Primary Scientific Audit: DECLENPERONE (CHEMBL2104228) vs. 15-PGDH (CHEMBL1293255)

## 1. Identity & Commercial / Regulatory Status
- **Compound**: Declenperone (`CHEMBL2104228`, PubChem `CID:71744`, CAS `63388-37-4`, `R-33204` / `R 33,204`, `NSC-328505`, `DB19700`, `D03666`, `CHEBI:750711`, UNII `280VGV0X4H`)
- **Structure & Physicochemistry**: `C22H24FN3O2` (`O=C(c1ccc(F)cc1)C1CCN(CCCn2c(=O)[nH]c3ccccc32)CC1`), MW `381.45` g/mol, `XLogP` `3.1` (ChEMBL `alogp` `3.45`), `PSA` `58.10` Å², `HBD` `1`, `HBA` `4`, `RTB` `6`, `0` Ro5 violations, `QED` `0.6656`.
- **Approval & OTC Availability**: Unapproved legacy Janssen butyrophenone derivative (`first_approval: null`, `max_phase: 2.0` in ChEMBL37, `oral: false`, `atc_classifications: []`, `clinical_trials_count: 0`). Not commercially marketed as a human drug or OTC product; CAS `63388-37-4` is only available as a chemical/research reagent.

## 2. Target Validation & PubMed Novelty
- **Target**: 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `CHEMBL1293255`, `UniProt:P15428`), a validated aging "gerozyme" whose inhibition restores PGE2 signaling and reactivates muscle regeneration in aging and sarcopenia (`PMID:43017731`, `PMID:42706321`, `PMID:42228536`).
- **Novelty**: **100% computationally novel** against 15-PGDH (`pubmed_novelty: []`, `chembl_total_nM_records: 0`, `max_tanimoto: 0.1948` vs. known 15-PGDH inhibitors). No PubMed entries link declenperone (`R-33204` / `63388-37-4`) to 15-PGDH or aging.

## 3. Computational Binding & MD Stability
- **Docking**: Strong consensus score of `-10.529 kcal/mol` (`conf1: -10.891 kcal/mol`, `conf2: -10.167 kcal/mol`), forming `18` contacts (`4` polar) across active-site and cofactor-adjacent residues `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`.
- **Molecular Dynamics**: Classified `STABLE_BINDER` with low ligand RMSD (`1.873` Å) and favorable interaction energy (`-41.78 kcal/mol`).
- **Experimental Potency Gap**: `0` ChEMBL bioactivity records exist (`nM`/`uM` `IC50` or `Ki` for 15-PGDH are unmeasured).

## 4. ChEMBL Pharmacology, Human PK & Clinical Safety
- **Known Class Pharmacology**: Structurally a 4-(4-fluorobenzoyl)piperidine benzimidazolone butyrophenone related to lenperone, milenperone, and ketanserin; historically studied as a veterinary sedative and central dopamine D2 receptor antagonist with weaker 5-HT2A antagonism. ChEMBL lists `0` quantitative `nM`/`uM` `IC50`/`Ki` records for declenperone across all targets (including D2, 5-HT2A, and hERG).
- **Oral Bioavailability (%F) & Unbound Cmax vs. Affinity**: No published human `%F`, gut-liver first-pass metabolism, clinical dosing, or unbound plasma `Cmax` data exist (`pubmed_pk_safety: []`, `clinical_trials_count: 0`, ChEMBL `oral: false`). Consequently, an unbound `Cmax` vs. predicted sub-micromolar/nanomolar affinity margin cannot be calculated.
- **Safety Profile**: ChEMBL reports `black_box_warning: 0` and `withdrawn_flag: false` (reflecting non-approval rather than benign safety). Low `PSA` (`58.10` Å²) and `XLogP` (`3.1`) predict high BBB penetration, posing class-level CNS liabilities (extrapyramidal symptoms, sedation, hyperprolactinemia from D2 blockade) and unquantified hERG (`IKr`) / QT prolongation risk typical of butyrophenones. No human DILI, cytotoxicity, or carcinogenicity datasets are published.

## 5. Regimen Fit & Conclusion
- **Regimen Fit Classification**: Currently `REJECTED_CLINICAL_SAFETY` as a direct repurposing candidate for `CHRONIC_DAILY_CANDIDATE` dosing, and unsuitable even for `INTERMITTENT_PULSE_ONLY` without prior experimental de-risking, due to `oral: false` status, central D2-antagonist butyrophenone class liabilities, and total absence of human PK/safety data.
- **Next Steps**: Require recombinant `UniProt:P15428` 15-PGDH enzymatic `IC50`/`Ki` assay (`nM` range confirmation), hERG patch-clamp and D2/5-HT2A counter-screening, and hepatocyte/oral `%F` PK profiling before any analog optimization.