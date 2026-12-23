# Tier 1 Primary Audit: Lufenuron (`rock2_BROAD_02581`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY`

---

## 1. Compound & Target Identity
- **Target:** Rho-associated protein kinase 2 (ROCK2) — `CHEMBL2973`, UniProt `O75116`
- **Candidate:** Lufenuron (`BROAD_02581`, `CHEMBL1364906`, PubChem `CID 71777`)
- **Verified CAS Numbers:** `103055-07-8` (parent; related/stereoisomeric CAS `130841-26-8`, `130841-22-4`)
- **SMILES:** `O=C(NC(=O)c1c(F)cccc1F)Nc1cc(Cl)c(OC(F)(F)[C@@H](F)C(F)(F)F)cc1Cl`
- **Physicochemical Profile:** MW `511.1 Da`, `XLogP = 6.4`, Rotatable Bonds = `5`, `QED = 0.477`
- **In Silico Docking (BroadHub):** Consensus `-9.848 kcal/mol` (`conf1 = -9.943`, `conf2 = -9.752`), `max_tanimoto = 0.2824`, `14` contacts (`2` polar) involving `ALA102_A, ALA119_A, ASP232_A, GLU170_A, GLY101_A, GLY99_A, ILE98_A, LEU123_A, LEU221_A, LYS121_A`. MD validation not performed (`md_verdict: null`).

---

## 2. Novelty & Target Pharmacology
- **PubMed & Clinical Novelty:** `0` PubMed results link lufenuron to ROCK2 or aging/geroscience (`pubmed_novelty: []`), and `0` human clinical trials exist (`clinical_trials_count: 0`).
- **ChEMBL Pharmacology (`CHEMBL1364906`):** Although BroadHub flags `phase: "Launched"` (reflecting veterinary/agrochemical library sourcing) and ChEMBL lists `max_phase: 2.0`, ChEMBL metadata confirms **`therapeutic_flag: False`**, **`oral: False`**, **`first_approval: None`**, and **`0` human drug indications**.
- **ROCK2 & Off-Target Activity:** There are **`0` measured bioactivity records (`IC50`/`Ki`/Kd)** for lufenuron against ROCK2 (`CHEMBL2973`, UniProt `O75116`) in ChEMBL. Across 213 recorded ChEMBL bioactivities, primary efficacy is restricted to arthropod chitin synthesis inhibition / insecticidal toxicity (e.g., *Dysdercus koenigii* `LD50 = 9.0 ug`, *Anastrepha* fertility assays). Weak micromolar qHTS off-target hits include microtubule-associated protein tau (`CHEMBL1293224`, Potency `1258.9 nM` / `1.26 uM` and `22387.2 nM`), ALOX15 (`CHEMBL2903`, `15848.9 nM` / `15.8 uM`), ROR-gamma (`CHEMBL1293231`, `17782.8 nM` / `17.8 uM`), and Menin/MLL (`CHEMBL2093861`, `17782.8 nM` / `17.8 uM`).

---

## 3. Human Oral Bioavailability, PK & Unbound Cmax vs. Affinity
- **Human Clinical PK:** Absent. Lufenuron is not an approved human drug; no validated human oral `%F` or clinical plasma `Cmax` dataset exists.
- **Mammalian/Veterinary PK:** In mammals (WHO/JMPR evaluations), oral absorption is strongly food/lipid-dependent and saturable (~70% within 24 h at `0.1–0.5 mg/kg`, dropping to ~20% at `100 mg/kg`). In dogs (standard veterinary dose `10 mg/kg` once monthly with food), `Tmax` is `2–8 h`, followed by deep sequestration into adipose tissue (`XLogP = 6.4`) and an extraordinarily prolonged terminal elimination half-life (`t1/2 = 15–50 days`, ~`360–1,200 hours`).
- **Exposure–Affinity Mismatch:** Under the WHO/JMPR human Acceptable Daily Intake (`ADI = 0–0.02 mg/kg/day`, i.e., `<= 1.4 mg/day` for a 70 kg adult), extreme lipophilicity (`XLogP = 6.4`) and heavy adipose/protein partitioning leave unbound plasma `Cmax` far too low to plausibly reach sub-micromolar/nanomolar ROCK2 occupancy—especially with zero experimental `IC50`/`Ki` confirmation on `CHEMBL2973`.

---

## 4. Clinical Safety & Commercial Status
- **Non-Drug / Pesticide Status:** Lufenuron is a benzoylurea insect growth regulator (agricultural pesticide and veterinary flea-control agent, e.g., *Program*, *Sentinel*). It is commercially available only as a veterinary antiparasitic or chemical/pesticide reagent, not as a human pharmaceutical or OTC supplement.
- **Mammalian & Ecotoxicological Hazards:**
  - **Neurotoxicity & Organ Toxicity:** In 2-year rodent regulatory studies (WHO/JMPR), the systemic `NOAEL` is `1.93 mg/kg/day`. Chronic or high-dose administration saturates peripheral fat depots, elevates brain concentrations, and triggers **tonic-clonic seizures/convulsions** alongside histopathological lesions in the **liver, lungs, gastrointestinal tract, and urinary tract**.
  - **Recent Safety Literature:** Zebrafish embryotoxicity reported for benzoylurea pesticides (`PMID:42626850`), integrated biomarker stress after dietary lufenuron in Nile tilapia (`PMID:41569473`), chronic non-target aquatic toxicity in *Daphnia magna* (`PMID:42257755`), and agricultural residue/resistance monitoring (`PMID:41219274`, `PMID:41831857`, `PMID:42940905`).
- **Regimen Assessment (`REJECTED_CLINICAL_SAFETY`):** Neither chronic daily dosing nor intermittent pulse dosing is viable for human aging repurposing given the unapproved pesticide status, multi-week adipose bioaccumulation (`t1/2` 15–50 days), narrow margin above `ADI 0.02 mg/kg/day`, and seizure/multi-organ toxicity risk.