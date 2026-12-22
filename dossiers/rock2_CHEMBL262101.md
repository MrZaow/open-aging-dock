# Tier 1 Primary Audit: CIAFTALAN (`CHEMBL262101`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(disqualified from both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`)*

---

## 1. Chemical Identity, CAS Verification & Commercial Status
- **ChEMBL / PubChem IDs:** `CHEMBL262101` (CIAFTALAN), PubChem `CID 86280045` (`MW = 514.5 g/mol`, `XLogP = 6.4`, `RotatableBondCount = 0`, `QED = 0.2286`).
- **Verified CAS Numbers:** `574-93-6` (`29H,31H-phthalocyanine`, *CI 74100*, *Pigment Blue 16*, *Heliogen Blue G*, *Lionol Blue KW*, `CHEBI:34921`) and `521983-41-5`.
- **Identity & Commercial/OTC Availability:** The docked SMILES represents unsubstituted metal-free **phthalocyanine**, a rigid, planar macrocyclic industrial blue-green pigment and organic semiconductor chemical. Its zinc-coordinated derivative (**Ciaftalan zinc / CGP 55847**) is a second-generation **photodynamic therapy (PDT) photosensitizer** tested in discontinued Phase 1 oncology trials (`PMID:31820824`, `PMID:31336279`). It is **not an approved drug or OTC supplement** and is commercially available only as an industrial dye or laboratory chemical reagent.

---

## 2. Target Validation & PubMed Novelty (`ROCK2` / `UniProt:O75116`)
- **Aging Target Context:** Rho-associated protein kinase 2 (`CHEMBL2973`, `UniProt:O75116`) is a bona fide aging, fibrosis, and cellular senescence target (e.g., selective ROCK2 inhibition by belumosudil/KD025; `PMID:42836284`, `PMID:43105293`, `PMID:42312904`).
- **Novelty & Docking Critique:** Pre-fetched PubMed (`pubmed_novelty = []`), ClinicalTrials.gov (`clinical_trials_count = 0`), and EuropePMC queries confirm **zero published experimental evidence** linking CIAFTALAN (`CHEMBL262101`) or phthalocyanine (`574-93-6`) to `ROCK2` (`O75116`) inhibition, with **no verified `IC50` or `Ki` values** (sub-`uM` or `nM` kinase potency has never been demonstrated; live ChEMBL REST queries also timed out / returned HTTP 500). Despite a strong consensus docking score (`-11.684 kcal/mol`; `conf1 = -11.676`, `conf2 = -11.693`; `8` contacts across `ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `VAL106_A`, `LYS121_A`, `MET169_A`, `ASP232_A`, `PHE384_A`) and low similarity to known ligands (`max_tanimoto = 0.1887`), this represents a classic **planar macrocycle docking artifact** driven by hydrophobic shape complementarity in the ATP-binding cleft.

---

## 3. Oral Bioavailability (%F), Pharmacokinetics & Unbound Plasma $C_{\max}$
- **Severe Solubility & Aggregation Barrier:** Unsubstituted phthalocyanine (`XLogP = 6.4`, `0` rotatable bonds) forms insoluble $\pi-\pi$ stacked aggregates in aqueous and most organic media, conferring **virtually zero oral bioavailability (`%F` negligible)** and poor drug-likeness (`QED = 0.2286`).
- **Clinical Formulation & Unbound $C_{\max}$:** In Phase 1 oncology PDT trials, Ciaftalan zinc (`CGP 55847`) required **intravenous liposomal formulation** solely to achieve vascular/tumor delivery (`PMID:31336279`, `PMID:31820824`), binding serum lipoproteins/albumin and accumulating in liver/spleen reticuloendothelial tissues. Because no viable oral formulation or clinical oral dose exists, **unbound plasma $C_{\max}$ via oral administration cannot reach `nM` or `uM` concentrations** required for systemic `ROCK2` target engagement.

---

## 4. Clinical Safety & Disqualifying Liabilities
- **Phototoxicity & ROS-Mediated Cytotoxicity:** Phthalocyanine photosensitizers are intentionally cytotoxic agents that accumulate in mitochondria/Golgi and generate singlet oxygen and reactive oxygen species (ROS) upon red/near-infrared light exposure (`PMID:31820824`, `PMID:42970232`). Clinical deployment of PDT photosensitizers induces **prolonged cutaneous photosensitivity** (requiring strict sunlight avoidance) and localized cell death/necrosis.
- **Industrial Dye / Non-Drug Status:** Metal-free phthalocyanine (`CAS 574-93-6`) is an unformulated industrial pigment (`CI 74100`) lacking chronic systemic mammalian toxicology clearance for oral human use.

---

## 5. Final Recommendation
**REJECT (`REJECTED_CLINICAL_SAFETY`).** Do not advance `CHEMBL262101` (CIAFTALAN) to MD simulation or experimental `ROCK2` validation. It is an insoluble industrial pigment / discontinued IV PDT photosensitizer with negligible oral `%F`, no verified `ROCK2` (`O75116`) `IC50`/`Ki` activity, and disqualifying light-triggered ROS cytotoxicity.