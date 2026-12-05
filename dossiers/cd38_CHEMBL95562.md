# Scientific Audit Dossier: cd38_CHEMBL95562 (CHEMBL95562)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL95562` | PubChem `CID 286807`  
**Canonical SMILES:** `CC1(C)N=C(N)N=C(N)N1c1cccc(CNC(=O)Nc2cccc(C#N)c2)c1`  
**InChIKey:** `OTIOCWZVXQZACT-UHFFFAOYSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
Despite strong ensemble docking (`-10.944 kcal/mol` vs. `-10.48 kcal/mol` cutoff) and 37 °C MD stability (`STABLE_BINDER`, `2.427 Å` RMSD, `-26.9 kcal/mol`) against CD38, `CHEMBL95562` is a **single-digit nanomolar mammalian dihydrofolate reductase (DHFR) inhibitor (`Log 1/C = 8.19`, i.e., `6.46 nM`)** belonging to the classic **2,4-diamino-6,6-dimethyl-1,6-dihydro-1,3,5-triazine (Baker triazine) antifolate** class (Document `CHEMBL1125208`, PMID `1895302`). Note that ChEMBL stores this potency as `Log 1/C = 8.19` with `standard_units = null`, so automated `standard_units=nM` filters overlook a **~6.5 nM cytotoxic antifolate off-target**. Potent mammalian DHFR inhibition causes myelosuppression, GI mucositis, and teratogenicity, warranting immediate **`REJECTED_CLINICAL_SAFETY`**.

---

## 2. Verified Off-Target & Antifolates Pharmacology (`ChEMBL` & `PubChem`)

### 2.1 Direct Potent Off-Target (< 100 nM)
- **Dihydrofolate reductase (`CHEMBL4564`, `Mus musculus` L1210 leukemia, UniProt `P00375`):** `Log 1/C = 8.19` -> **`C = 10^-8.19 M = 6.46 nM`** (PubChem `AID 57473`, ChEMBL Document `CHEMBL1125208`, PMID `1895302`, *J. Med. Chem.* 1991, DOI `10.1021/jm00113a022`).
- **Mechanism & Safety Liability:** The `2,4-diamino-6,6-dimethyl-1,6-dihydro-1,3,5-triazine` headgroup is a high-affinity active-site folate antagonist (cycloguanil / Baker triazine pharmacophore). Nanomolar inhibition of mammalian DHFR depletes tetrahydrofolate, arrests thymidylate/purine DNA synthesis in proliferating tissues, and drives dose-limiting **hematologic toxicity (myelosuppression/pancytopenia), mucosal toxicity, and teratogenicity**—diametrically incompatible with chronic systemic CD38/NAD⁺ longevity dosing.

### 2.2 Corroborating Mammalian DHFR Cousins (>= 70% Tanimoto in `CHEMBL1125208`)
All close neighbors in `CHEMBL1125208` show consistent `< 35 nM` mammalian DHFR inhibition across mouse and rat orthologs:
- `CHEMBL415696` (75.8% sim, *m*-Cl phenylurea): mouse DHFR (`CHEMBL4564`) `Log 1/C = 8.05` (**`8.9 nM`**).
- `CHEMBL329233` (73.4% sim, *m*-OMe phenylurea): mouse DHFR (`CHEMBL4564`) `Log 1/C = 8.02` (**`9.5 nM`**).
- `CHEMBL95544` (71.2% sim, *m*-SO2F phenylurea): rat DHFR (`CHEMBL2363`) `Log 1/C = 7.62` (**`24.0 nM`**).
- `CHEMBL94039` (78.0% sim, unsubstituted phenylurea): rat DHFR (`CHEMBL2363`) `Log 1/C = 7.52` (**`30.2 nM`**).

---

## 3. Physicochemical, Docking & MD Summary
- **ChEMBL Properties:** `C20H22N8O`, MW `390.45 Da`, `alogp = 2.07`, `HBD = 4`, `HBA = 7`, `TPSA = 144.92 Å²`, `QED = 0.6313` (`0.63`), `max_phase = null` (Catalog).
- **Docking & MD (`4XJT` / `4XJS`):** Consensus **`-10.944 kcal/mol`** (`conf1_kcal = -11.703`, `conf2_kcal = -10.185`, `Δ = 1.518 kcal/mol`), `12` contacts / `4` polar (`ASP156_A, GLU146_A, LYS129_A, LYS190_A, NA7402_A, SER186_A, SER224_A, THR221_A, TRP125_A, TRP189_A`), OpenMM 37 °C MD `STABLE_BINDER` (`2.427 Å` RMSD, `-26.9 kcal/mol`).
- **Rejection Rationale:** Computational CD38 pocket affinity cannot compensate for an already-proven **6.5 nM mammalian DHFR antifolate** off-target (`PMID 1895302`).