<!-- task_key=red_team_audit:15pgdh_CHEMBL3310767 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Red-Team Audit: `15pgdh_CHEMBL3310767`

**Verdict:** `DOWNGRADE_RISK` (Downgrade from `PROMISING_NOVEL`; halt further GPU MD compute until experimental 15-PGDH IC50, metabolic stability, and counter-screens are obtained)

---

## 1. Critical Challenge to `prior_verdict` & `prior_reason`

The prior assessment classified `CHEMBL3310767` (PubChem CID `118706786`; `2-(phenoxymethyl)-N-(pyridin-4-ylmethyl)-4,5,6,7-tetrahydropyrazolo[1,5-a]pyridin-4-amine`) as `PROMISING_NOVEL` based on structural alert absence (PAINS 0, QED `0.75`), docking (`-10.024 kcal/mol` on `NAD302_A`), MD stability (`2.524 Å` mean RMSD), and *"~9x reduced mGlu5 off-target (2,570 nM)"*. This framing has four major flaws:

1. **Illusory selectivity without on-target data:** `CHEMBL3310767` has **zero** experimental 15-PGDH enzymatic or cellular potency data (`0` ChEMBL/PubMed 15-PGDH records). Calling `2,570 nM` mGlu5 activity "reduced off-target" compares against more potent mGlu5 analogs in its parent SAR series—not against 15-PGDH. If experimental 15-PGDH IC50 is >300–1,000 nM, the selectivity margin over mGlu5 collapses.
2. **Active functional CNS off-target (mGlu5 PAM):** ChEMBL records (`CHEMBL3374988`, `CHEMBL3374989`, doc `CHEMBL3351812`) show `CHEMBL3310767` is a confirmed cell-based **positive allosteric modulator (PAM)** of rat mGlu5 (`EC50 = 2,570.4–2,573.0 nM`, `pChEMBL = 5.59`, `68.0%` activity relative to glutamate).
3. **NAD+ cofactor pocket competition (`NAD302_A`):** Docking/MD targets the `NAD302_A` cofactor site (`2.524 Å` mean RMSD—moderate backbone/ligand drift rather than tight sub-1.5 Å lock). High intracellular NAD+ concentrations create substantial Cheng-Prusoff rightward shifts for NAD+-competitive inhibitors, forcing higher unbound exposure to achieve cellular 15-PGDH inhibition.
4. **Unresolved chirality:** The SMILES `c1ccc(OCc2cc3n(n2)CCCC3NCc2ccncc2)cc1` contains an unspecified stereocenter at C-4 of the tetrahydropyrazolo[1,5-a]pyridine core; docking/MD on an unspecified racemate leaves eutomer/distomer binding and off-target split unknown.

---

## 2. PubMed Novelty & Literature Reality Check

- **Novelty for 15-PGDH:** `pubmed_novelty: []`, `pubmed_pk_safety: []`, and `clinical_trials_count: 0` confirm zero published links between `CHEMBL3310767` (or its 6 nearest ≥70% ChEMBL analogs: `CHEMBL3310759`, `CHEMBL3310766`, `CHEMBL3310764`, `CHEMBL3310763`, `CHEMBL3310765`, `CHEMBL3310762`) and 15-PGDH. True target novelty, but zero experimental validation.
- **Direct PK Red Flag in Source Paper (`PMID 24961642`):** `CHEMBL3310767` comes directly from *Bioorg Med Chem Lett* 2014 (`PMID 24961642`, *"Discovery and SAR of a novel series of metabotropic glutamate receptor 5 positive allosteric modulators with high ligand efficiency"*, lead `VU0462054`). The authors explicitly report that across this exact scaffold—even after exploring ketone replacements including amino variants—**"oxidative metabolism and in vivo clearance remained problematic for the series."**

---

## 3. PK, Oral `%F`, Unbound `Cmax` vs. `IC50` Realism

- **Physicochemical profile:** `C20H22N4O`, MW `334.42`, `ALogP 3.48` (`XLogP 2`), `TPSA 51.97 Å²`, `HBD 1`, `HBA 5`, `RB 6`, `3` aromatic rings.
- **Metabolic & `%F` realism:** The molecule combines three classic CYP soft spots: an unsubstituted phenoxymethyl ether (`O-CH2-Ph`), a saturated tetrahydropyridine ring, and a basic secondary `N-(pyridin-4-ylmethyl)` amine. Given the series-wide oxidative metabolism and high in vivo clearance documented in `PMID 24961642`, achieving durable oral `%F` and sustained unbound plasma `Cmax` above a hypothetical NAD+-competing 15-PGDH `IC50` is highly improbable without substantial metabolic blocking.
- **Window compression:** Even if 15-PGDH cellular `IC50` reached ~200–500 nM, maintaining `Cmax,u` ≥ `IC90` in vivo while facing rapid CYP clearance would push peak plasma/brain levels near or above the `2.57 µM` mGlu5 PAM threshold.

---

## 4. Safety, Regimen (Chronic vs. Pulse), and BBB Assessment

- **BBB & CNS Risk (High):** With MW `334.42`, `TPSA 51.97 Å²`, `HBD 1`, and a lipophilic basic amine originally optimized as a CNS mGlu5 PAM series, strong BBB penetration is expected. Brain exposure to an mGlu5 PAM (`EC50 = 2.57 µM`, `68%` Emax) carries class risks of **excitotoxicity, seizures, and neurotoxicity**.
- **hERG & DILI (Untested):** A basic secondary amine flanked by lipophilic aromatic/heteroaromatic rings (`ALogP 3.48`, 3 aromatic rings) warrants hERG counter-screening; no experimental hERG, Ames, or hepatotoxicity (DILI) data exist.
- **15-PGDH On-Target Primary Pharmacology (Chronic vs. Pulse):** 15-PGDH degrades $\text{PGE}_2$ and functions as a recognized **tumor suppressor** (frequently downregulated in colorectal, breast, lung, and liver cancers). While short-term/pulse 15-PGDH inhibition (e.g., preclinical tool `SW033291`) elevates tissue $\text{PGE}_2$ (~2-fold) to accelerate bone marrow, colon mucosal, liver, and lung repair/anti-fibrotic recovery, **chronic systemic inhibition raises tumorigenesis / occult tumor-promotion risks** and prostanoid-mediated cardiovascular concerns. No small-molecule 15-PGDH inhibitor has established human clinical safety (ClinicalTrials.gov `15-PGDH/HPGD` hits are limited to observational/vitamin D biomarker studies such as `NCT01465113`, `NCT01647776`). Any future use of this target favors **pulse/acute regimens**, not chronic daily geroprotection.

---

## 5. CAS / Vendor Access & Next Gates

- **Supply & Identity Gaps:** `pubchem_cas: []`; PubChem lists only database synonyms (`CHEMBL3310767`, `BDBM50047377`) with **no CAS number** and no verified commercial vendor links in PubChem TOC. Despite `phase: "Catalog"`, off-the-shelf availability and enantiopurity are unverified; custom synthesis or chiral separation would likely be required.
- **Stop-Go Criteria Before Further MD Compute:**
  1. Verify vendor availability/identity (or resynthesize single enantiomers) prior to investing more GPU time.
  2. Run biochemical **15-PGDH enzymatic IC50** (± excess NAD+ to test `NAD302_A` competition).
  3. Run **human/mouse liver microsomal stability (`CLint`)** to determine if `PMID 24961642` clearance liability kills the analog.
  4. Run **human mGlu5 PAM** and **hERG** counter-screens if potency <100 nM and `CLint` is acceptable.