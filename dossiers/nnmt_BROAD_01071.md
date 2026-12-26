# Primary Audit: Chloroxine (`BROAD_01071`) vs. NNMT (`CHEMBL2346486`)

## 1. Executive Summary & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` systemic geroprotective repurposing)
- **Target:** Nicotinamide N-methyltransferase (NNMT; `CHEMBL2346486`, UniProt `P40261`)
- **Compound:** Chloroxine (`CHEMBL1200596`, PubChem CID `2722`, CAS `773-76-2`, 5,7-dichloro-8-hydroxyquinoline; MW `214.04`, XLogP `3.5`, QED `0.7295`, max Tanimoto `0.1957`)

While chloroxine is novel against NNMT and displays stable in silico active-site binding (`-8.626 kcal/mol`, MD `RMSD 0.737 Å`, `12` contacts including cofactor `SAH301_A`), it is **rejected on clinical safety and PK grounds**: its annotated mechanism is DNA damage via free-radical generation (`PMID:7513790`), it exhibits low-micromolar mammalian cytotoxicity and DNA-repair inhibition (`1.26–2.5 uM` in HepG2/LNCaP/HEK293T), it belongs to the halogenated 8-hydroxyquinoline class associated with neurotoxicity (SMON), and it lacks validated human systemic oral bioavailability.

---

## 2. PubMed Novelty & ChEMBL Pharmacology
- **NNMT Novelty:** **0** PubMed publications link chloroxine or 5,7-dichloro-8-hydroxyquinoline to NNMT (`P40261`), and **0** clinical trials exist (`clinical_trials_count: 0`). No experimental NNMT `IC50`/`Ki` is recorded in ChEMBL.
- **Annotated Mechanism (`CHEMBL1200596`):** ChEMBL (`mec_id 1830`, citing `PMID:7513790`) annotates chloroxine as a **DNA inhibitor** (*"Generates free radicals causing DNA damage"*).
- **Off-Target & Promiscuity Profile (`255` ChEMBL bioactivities):**
  - `Tyrosyl-DNA phosphodiesterase 1` (`CHEMBL1075138`): potency `446.7 nM` and `7.08 uM` (`7079.5 nM`)
  - `Prelamin-A/C` (`CHEMBL1293235`): potency `3.98 uM` (`3981.1 nM`) and `6.31 uM`
  - `Huntingtin` (`CHEMBL5514`): potency `2.82 uM` (`2818.4 nM`) and `8.91 uM`
  - `ALDH1A1` (`CHEMBL3577`): potency `7.08 uM` (`7079.5 nM`)
  - Weak activity on epigenetic methyltransferases: `Menin-MLL` (`CHEMBL2093861`, `28.2 uM`) and `EHMT2`/`G9a` (`CHEMBL6032`, `39.8 uM`)
  - Human `PXR` (`NR1I2`, `CHEMBL3401`): `107.9%` efficacy CYP3A4 reporter activation (`EC50 = 39.8 uM`)

---

## 3. Oral Bioavailability, Delivery & PK/Dose Realism
- **Approved Route (`CHEMBL1200596`):** Max Phase 4 **`topical: true`, `oral: false`, `parenteral: false`** (US FDA-approved as 2% medicated shampoo *Capitrol* for seborrheic dermatitis/dandruff). Transdermal absorption across intact scalp skin is negligible.
- **Oral Exposure & First-Pass Metabolism:** Historically marketed regionally as oral tablets (*Endiaron*, `250 mg`) for luminal intestinal infections/amebiasis, where it acts locally in the GI lumen with low systemic absorption. No modern human oral bioavailability (`%F`), unbound plasma `Cmax`, or AUC is established. Like other 8-hydroxyquinolines, absorbed drug undergoes rapid hepatic glucuronidation/sulfation of the C8 phenolic hydroxyl.
- **PK vs. Affinity Gap:** Predicted NNMT binding (`-8.626 kcal/mol`) implies mid-nanomolar affinity (~`470 nM`), which is unachievable safely in human unbound plasma without overcoming poor oral PK—and pursuing systemic delivery (e.g., lipid/derivative reformulation) is contraindicated by mammalian cytotoxicity at `1.26–2.5 uM`.

---

## 4. Clinical Safety Assessment (`REJECTED_CLINICAL_SAFETY`)
- **Genotoxicity & DNA-Repair Inhibition:** Generates free radicals causing DNA damage (`PMID:7513790`, `PMID:1820340`), binds ct-DNA (`PMID:31972466`), and inhibits ELG1/ATAD5-dependent DNA repair in human HEK293T cells (`CHEMBL1741209`, `2.31 uM` potency; genotoxicity screen `29.1 uM`). `PMID:33854036` confirms chloroxine suppresses DNA-damage tolerance pathways.
- **Mammalian Cytotoxicity:** Cytotoxic to human **HepG2** (`CHEMBL395`, `1.26 uM` / `1258.9 nM`), **LNCaP** (`CHEMBL612518`, `CC50 = 2.50 uM` / `2500 nM`), p53-mutant lines (`CHEMBL4096`, `3.16–7.94 uM`), and Schwann **S16** cells (`40.5 uM`).
- **Class Neurotoxicity & Cardiac Liability:** As a metal-chelating (`Zn2+`/`Cu2+`) halogenated 8-hydroxyquinoline structurally analogous to clioquinol, systemic accumulation carries class-level **subacute myelo-optic neuropathy (SMON)** neurotoxicity scrutiny that led to global withdrawal of oral halogenated hydroxyquinolines. DrugCentral also reports moderate predicted hERG inhibition (`pIC50 ~4.47`).
- **DDI Risk:** Activates human PXR (`CHEMBL3401`), risking `CYP3A4` induction.

---

## 5. Lab & Commercial Availability
- **CAS:** `773-76-2` (PubChem CID `2722`).
- **Access:** Widely available from chemical suppliers (MedChemExpress, Ambeed, Fisher, LGC) for in vitro research, and as topical 2% shampoo (*Capitrol*) or regional oral GI tablets (*Endiaron*); **not** suitable or safe as an OTC systemic supplement or chronic longevity candidate.