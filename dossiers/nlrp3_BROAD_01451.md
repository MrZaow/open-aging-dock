# OpenAgingLab Tier 1 Primary Audit: Dihydrotachysterol (`BROAD_01451`) vs. NLRP3 (`CHEMBL1741208`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen & Safety Classification:** **`REJECTED_CLINICAL_SAFETY`** (Unsuitable for chronic daily or intermittent anti-aging repurposing; high risk of prolonged, life-threatening hypercalcemia and vascular/renal calcification at supra-physiologic exposures, coupled with severe unbound $C_{\max}$ vs. affinity mismatch).
- **Compound Identity:** Dihydrotachysterol (`CHEMBL2356023`, `BROAD_01451`, CAS `67-96-9`, ATC `A11CC02`, MW `398.68 Da`, `ALogP = 7.72`, `PSA = 20.23 Å²`, `QED = 0.4699`, `max_phase = 4.0`).

---

## 2. Docking Summary & Structural Pose
- **Consensus Docking Score:** `-9.256 kcal/mol` (`conf1 = -9.529 kcal/mol`, `conf2 = -8.984 kcal/mol`), corresponding to an approximate theoretical dissociation constant of ~160 nM (if binding were enthalpically/entropically realized without desolvation penalties).
- **Predicted Binding Site & Contacts:** `15` total contacts (`1` polar contact) engaging `ALA227_A`, `ALA228_A`, `PRO352_A`, `ILE411_A`, `LEU413_A`, `PHE575_A`, `ARG578_A`, `GLN624_A`, `SER626_A`, and `LEU628_A` (canonical NACHT-domain hydrophobic cleft).
- **Limitations:** `max_tanimoto = 0.1124` (low structural similarity to known NLRP3 inhibitors), `md_verdict = null` (no molecular dynamics stability confirmation), and high lipophilicity (`ALogP = 7.72`, 1 Lipinski Ro5 violation) favoring nonspecific hydrophobic packing.

---

## 3. PubMed Novelty & ChEMBL Pharmacology
- **Direct NLRP3 Novelty:** **No experimental evidence** supports direct binding or inhibition of NLRP3 (`CHEMBL1741208`) by dihydrotachysterol in the NACHT pocket. Literature searches for `"DHT" + NLRP3` are frequently confounded by *dihydrotanshinone I* (a distinct *Salvia miltiorrhiza* diterpenoid) and *dihydrotestosterone* (explaining unrelated pre-fetched clinical trial hits such as `NCT00853697`). EuropePMC lists only 2 broad review articles mentioning dihydrotachysterol alongside NLRP3 (`PMID:38620788`, `PMID:35123268`).
- **Indirect VDR–NLRP3 Pathway Overlap:** Dihydrotachysterol is an FDA/globally launched synthetic vitamin D2 analog and **Vitamin D Receptor (`VDR`, UniProt `P11473`, `CHEMBL1977`) agonist** (ChEMBL mechanism `AGONIST`, `mec_id 6791`) after hepatic 25-hydroxylation to `25-hydroxydihydrotachysterol`. Notably, `PMID:31866999` demonstrated that ligand-activated VDR physically binds NLRP3 and blocks BRCC3-mediated deubiquitination to suppress inflammasome assembly and IL-1β/IL-18 release. Any apparent cellular anti-NLRP3 effect would therefore be confounded by VDR transcriptional activation rather than direct NLRP3 inhibition.
- **ChEMBL Off-Targets (`CHEMBL1201862`):** Weak micromolar screening potencies reported for `KAT2A` (`CHEMBL5501`, `6.31 uM` / `6309.6 nM`), `Geminin` (`CHEMBL1293278`, `13.3–21.1 uM`), `TDP1` (`CHEMBL1075138`, `16.8–33.5 uM`), `ROR-gamma` (`CHEMBL1293231`, `25.1–35.5 uM`), `USP1` (`CHEMBL1795087`, `28.2 uM`), `MLL` (`CHEMBL2093861`, `39.8 uM`), and direct parent `VDR` (`CHEMBL1977`, `44.7–56.2 uM`, consistent with prodrug requirement for hepatic 25-hydroxylation).

---

## 4. Oral Bioavailability, Human PK & Clinical Realism
- **Absorption & Formulation Variability:** Lipophilic secosteroid absorbed orally from the GI tract (fat-assisted), with substantial formulation-dependent variability. In a randomized crossover study of single `1 mg` oral doses in healthy volunteers (`PMID:7988630`), three formulations yielded mean total serum `AUC` values of `195.5–223 ng·h/mL`, whereas `A.T.10` oral solution produced a ~50% lower `AUC` (`111.5 ng·h/mL`, HPLC LOQ `0.5 ng/mL`).
- **Metabolism & Protein Binding:** Undergoes rapid hepatic 25-hydroxylation to active `25-hydroxydihydrotachysterol`, bypassing renal `1-alpha-hydroxylase` feedback. Circulating parent and metabolite are **>99% bound to plasma proteins** (vitamin D-binding protein and albumin).
- **Dose & Unbound $C_{\max}$ vs. Predicted Affinity:** Standard oral clinical dosing is `0.8–2.4 mg/day` loading and `0.2–1.0 mg/day` maintenance (mean ~`0.6 mg/day`). At `1 mg`, total plasma exposure corresponds to low-nanomolar concentrations, yielding **sub-nanomolar to picomolar unbound (free) $C_{\max}$**—orders of magnitude below both the predicted docking affinity (~`160 nM`) and ChEMBL micromolar potencies (`6.3–56.2 uM`). Achieving >=160 nM unbound concentration in humans is clinically impossible without catastrophic vitamin D toxicity.

---

## 5. Clinical Safety, Toxicity & Commercial Access
- **Dose-Limiting Toxicity (`REJECTED_CLINICAL_SAFETY`):** Narrow therapeutic index driven by unregulated VDR agonism, potent intestinal calcium absorption, and bone resorption. Overdosing or accumulation causes severe, **prolonged hypercalcemia**, hypercalciuria, nephrocalcinosis, metastatic soft-tissue/vascular calcification, and acute/chronic kidney injury (`PMID:20507648`, `PMID:12751020`, `PMID:10048291`). Because dihydrotachysterol partitions into adipose/tissue stores, hypercalcemic episodes persist for days to weeks after cessation and have required IV saline, glucocorticoids, and IV pamidronate (`PMID:20507648`).
- **Access & Regulatory Status:** Confirmed CAS **`67-96-9`**. Strictly **prescription-only (`Rx`)**, **NOT available OTC**, and largely **discontinued** in major markets (e.g., *Hytakerol* / *DHT Intensol* phased out in the US/Canada in favor of shorter-acting calcitriol or alfacalcidol), though still sold as a chemical research reagent (`BROAD_01451`) and legacy prescription formulation (`A.T.10`) in limited jurisdictions.