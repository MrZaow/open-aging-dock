# Tier 1 Scientific Audit: BMS-770767 (`BROAD_00749`) vs. 11β-HSD1

## 1. Executive Summary & Regimen Classification
- **Overall Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Classification:** `CHRONIC_DAILY_CANDIDATE` *(provisional — intended for daily oral metabolic/glucocorticoid modulation, but requires public disclosure of human PK, unbound exposure, and Phase 2 safety readouts before advancement)*
- **Target:** 11-beta-hydroxysteroid dehydrogenase 1 (11β-HSD1; `CHEMBL4235`, `UniProt:P28845`)
- **Compound:** BMS-770767 (`CHEMBL4802167`, PubChem `CID:57809036`, `CAS:1875067-34-7`, MW `355.8` g/mol, XLogP `4`, QED `0.7673`, rotatable bonds `3`)
- **Commercial / OTC Availability:** **Research-only investigational compound** (no approved drug product or OTC availability; supplied strictly via specialty chemical vendors).

BMS-770767 is an oral Bristol-Myers Squibb Phase 2 11β-HSD1 inhibitor that completed two 28-day clinical trials (`NCT01046422`, `NCT01058083`) in metabolic populations, with zero PubMed publications directly linking BMS-770767 to aging or longevity (`pubmed_novelty = 0`). Despite favorable structural properties and strong predicted docking (`-10.511 kcal/mol`), critical quantitative human PK (`%F`, unbound `Cmax`), direct `CHEMBL4802167` enzymatic `IC50`/`Ki`, off-target/hERG profiling, and Phase 2 safety/biomarker outcomes remain unpublished (`hasResults = false`).

---

## 2. Target Validation, Docking & Novelty
- **Docking & Binding Mode:** Strong consensus binding score of **`-10.511 kcal/mol`** (`conf1 = -9.93 kcal/mol`, `conf2 = -11.091 kcal/mol`) with `15` contacts (`3` polar) engaging key catalytic/substrate-pocket residues (`SER170_A`, `ALA172_A`, `LEU171_A`, `GLY216_A`, `LEU217_A`, `ALA223_A`, `ALA226_A`, `ILE121_A`, `LEU126_A`) and cofactor **`NDP501_A`** (NADP+ pocket). `max_tanimoto = 0.28` indicates structural divergence from the baseline reference set, though BMS-770767 is already a known 11β-HSD1 clinical candidate.
- **PubMed Novelty (`0` direct aging hits for BMS-770767):**
  - Only `1` PubMed/EuropePMC record exists for BMS-770767 (`PMID:27460954`, Dec 2016, *J Labelled Comp Radiopharm*), describing `[14C]` and `[13C6]` radiolabeling for biotransformation and human ADME studies in type 2 diabetes.
  - While no studies evaluate BMS-770767 for aging/longevity, 11β-HSD1 (`HSD11B1`) inhibition is relevant to age-related glucocorticoid excess (e.g., bone loss, `PMID:42799270`). However, emerging work also notes potential context-dependent risks of `HSD11B1` loss, such as fibroblast-derived `HSD11B1` deficiency promoting lung cancer in never-smokers via steroid metabolic imbalance (`PMID:42151394`).

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **Direct ChEMBL Entry (`CHEMBL4802167`):** Annotated as `max_phase = 2.0`, but contains **0 deposited quantitative bioactivity records** (`IC50`/`Ki`) and no mechanism table entries in ChEMBL.
- **Close Analog Benchmark (`CHEMBL3318981`):** A `~76%` Tanimoto triazolopyridine analog in ChEMBL demonstrates **`IC50 = 5.1 nM`** against human 11β-HSD1 (`CHEMBL4235`). Published medicinal chemistry literature on BMS triazolopyridine bicyclo-heptanol scaffolds similarly reports low-nanomolar human 11β-HSD1 potency (`~12 nM` or lower), selectivity over 11β-HSD2, and weak major CYP inhibition (`IC50 > 20 uM` for CYP3A4, 2C9, 2D6).
- **Off-Target Gap:** No public secondary pharmacology panel (hERG, nuclear receptors such as PXR/GR/MR, or kinase/GPCR off-targets) is available for `CHEMBL4802167` in ChEMBL.

---

## 4. Human PK, Bioavailability (%F) & Exposure vs. Affinity
- **Clinical Dosing Regimen:** Oral capsules evaluated in Phase 2 at **`15 mg`, `50 mg`, `150 mg` QD**, and **`50 mg` BID** for `28 days` (`NCT01046422`, N=`76`, T2D ± metformin; `NCT01058083`, N=`81`, primary hypercholesterolemia on stable statins). *(Note: ChEMBL metadata erroneously flags `oral = false` despite confirmed oral capsule administration in both NCT records.)*
- **Missing Exposure Metrics:** Although `[14C]`-BMS-770767 was synthesized for a human ADME study (`PMID:27460954`), **absolute oral bioavailability (`%F`), first-pass gut/liver extraction, human plasma `Cmax`, plasma protein binding (`fu`), and unbound `Cmax` at 15–150 mg** have not been published. Thus, an empirical unbound `Cmax / IC50` target-coverage ratio cannot be verified.

---

## 5. Clinical Safety & Translational Gaps
- **Trial Completion Status:** Both `NCT01046422` and `NCT01058083` are listed as **`COMPLETED`** (`whyStopped = null`), indicating no overt early termination for acute toxicity during 28-day dosing. However, **`hasResults = false`** on both trials and no peer-reviewed clinical manuscript exists.
- **Unresolved Safety Questions:** No published data exist on DILI/transaminases, QTc/hERG liability, HPA-axis compensatory activation (ACTH, adrenal androgens, DHEA-S), or long-term (>28-day) safety. Combined with unverified human unbound `Cmax` and unpublished development rationale after Phase 2, **data gaps preclude an immediate `PROMISING_NOVEL` call**.

---

## 6. Verification Checklist
- [x] `CAS:1875067-34-7` and PubChem `CID:57809036` verified; research chemical only (not OTC/approved).
- [x] Target `CHEMBL4235` (`UniProt:P28845`) and compound `CHEMBL4802167` verified.
- [x] `0` PubMed aging hits for BMS-770767; `PMID:27460954` confirms BMS clinical T2D ADME program.
- [ ] Missing: Human `%F`, unbound `Cmax`, direct `CHEMBL4802167` `IC50`/`Ki`, hERG/DILI/HPA-axis Phase 2 data.