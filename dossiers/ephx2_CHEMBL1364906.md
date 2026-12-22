# Tier 1 Primary Audit: LUFENURON (`CHEMBL1364906`) vs. EPHX2 (`CHEMBL2409`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY`
- **Summary:** Lufenuron (`CHEMBL1364906`, CAS `103055-07-8`) is a veterinary ectoparasiticide and agricultural benzoylphenylurea pesticide—not a human-approved pharmaceutical (`clinical_trials_count = 0`, ChEMBL `oral = False`, `first_approval = None`). Despite strong *in silico* docking to human soluble epoxide hydrolase (`EPHX2` / `UniProt:P34913`, consensus `-11.261 kcal/mol`) driven by its acylurea core, it lacks human PK/bioavailability data, exhibits extreme lipophilicity (`XLogP = 6.4`) with adipose bioaccumulation, and carries vertebrate organ/biochemical toxicity signals.

---

## 2. Target & PubMed Novelty
- **Target:** Soluble epoxide hydrolase (`sEH` / `EPHX2`, `CHEMBL2409`, `UniProt:P34913`), a bifunctional enzyme involved in cardiovascular and inflammaging regulation (`PMID:43101376`, `PMID:41521072`).
- **Novelty Check:** Zero experimental studies link lufenuron to mammalian `EPHX2` / sEH inhibition (`pubmed_novelty = 0`; Europe PMC search for `lufenuron AND (EPHX2 OR "epoxide hydrolase" OR sEH)` returned no enzymatic binding or `IC50`/`Ki` records).
- **Structural Docking Assessment:** Lufenuron scored `-11.261 kcal/mol` consensus (`conf1: -11.151 kcal/mol`, `conf2: -11.371 kcal/mol`, `13` contacts, `8` polar) engaging key pocket residues (`ASP335_A`, `TRP336_A`, `TRP525_A`, `GLN384_A`, `MET339_A`, `MET419_A`, `PHE267_A`, `THR360_A`, `LEU408_A`, `LEU499_A`). Although structural similarity to known `EPHX2` ligands is low (`max_tanimoto = 0.2877`), its benzoylphenylurea moiety mimics canonical urea-based sEH inhibitor pharmacophores.

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- ChEMBL (`CHEMBL1364906`) lists `max_phase = 2.0` without human drug indications (`drug_indications = []`) or curated human mechanisms (`mechanisms = []`), reflecting non-human/veterinary or antifungal screening status rather than human clinical development.
- Across `25` curated nM bioactivity records, **no `EPHX2` (`CHEMBL2409`) assay data exist** (`IC50`/`Ki` unmeasured). Recorded hits are weak, non-selective µM-range HTS potencies (`pChEMBL 4.65–5.90`):
  - Microtubule-associated protein tau (`CHEMBL1293224`): `1258.9 nM` (`1.26 µM`, `pChEMBL 5.90`) and `22387.2 nM` (`pChEMBL 4.65`)
  - Ubiquitin carboxyl-terminal hydrolase 1 (`CHEMBL1795087`): `11220.2 nM` (`11.22 µM`)
  - Ubiquitin carboxyl-terminal hydrolase 2 (`CHEMBL1293227`): `12589.3 nM` (`12.59 µM`, `pChEMBL 4.90`)
  - Nuclear receptor ROR-gamma (`CHEMBL1293231`): `12589.3–17782.8 nM` (`pChEMBL 4.75–4.90`)
  - Arachidonate 15-lipoxygenase `ALOX15` (`CHEMBL2903`): `15848.9 nM` (`15.85 µM`, `pChEMBL 4.80`)
  - Menin/MLL (`CHEMBL2093861`): `17782.8 nM`; Nrf2 (`CHEMBL1075094`): `19331.2 nM`; PMP22 (`CHEMBL2007624`): `17769.3–32196.8 nM`; *Plasmodium falciparum* (`CHEMBL364`): `13459.1–19011.5 nM`.

---

## 4. Human Oral Bioavailability, PK & Cmax vs. Affinity
- **Physicochemical Profile (`CID 71777`):** MW `511.1 Da`, `XLogP = 6.4`, `5` rotatable bonds, `QED = 0.477`, ChEMBL `oral = False`.
- **Human PK Gap:** No human oral bioavailability (`%F`), first-pass metabolism, or unbound plasma `Cmax` data exist (`0` human trials).
- **Animal PK:** In veterinary species (dogs, cats, horses), oral `%F` is low and highly dependent on concurrent dietary fat; absorbed compound partitions heavily into adipose tissue with slow biliary/fecal elimination and a prolonged tissue half-life. Realistic, safe unbound human `Cmax` cannot be established against predicted sEH affinity.

---

## 5. Clinical Safety, CAS Verification & Availability
- **CAS & Commercial Status:** Verified primary CAS **`103055-07-8`** (secondary CAS `130841-26-8`, `130841-22-4`). Commercially sold **only** as veterinary flea/antiparasitic products (e.g., *Program*, *Sentinel*), agricultural pesticide formulations, or research reagents—**not approved or available OTC for human use**. Veterinary/antifungal repurposing studies (e.g., *Sporothrix brasiliensis*, `PMID:38050607`; dermatophytosis) have not established human safety or efficacy.
- **Toxicology & Non-Drug Disqualification:** Although mammals lack chitin synthase (yielding low acute oral lethality), regulatory chronic rodent evaluations (WHO JMPR / EPA) identify **liver and thyroid** toxicity at high doses, and recent avian/vertebrate studies report hematological, hepatic/antioxidant enzyme, and histopathological toxicity (`PMID:40138283`, `PMID:39988040`), alongside chronic aquatic toxicity (`PMID:42257755`). Unapproved veterinary/pesticide status, adipose persistence (`XLogP = 6.4`), and absence of human safety/PK data preclude chronic or pulse human dosing.