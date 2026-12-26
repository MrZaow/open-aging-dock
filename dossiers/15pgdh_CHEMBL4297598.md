# Tier 1 Primary Audit: Linrodostat (`CHEMBL4297598`) vs. 15-PGDH (`CHEMBL1293255` / UniProt `P15428`)

## Verdict & Regimen Classification
- **Overall Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen & Safety Fit:** `REJECTED_CLINICAL_SAFETY` (unsuitable for chronic daily or intermittent geroprotective pulse dosing due to dose-limiting hepatotoxicity/DILI, 4-chloroaniline methemoglobinemia liability, irreversible sub-nanomolar IDO1 off-target inhibition, and pro-tumorigenic non-enzymatic IDO1 stabilization).

---

## 1. Computational Binding & PubMed Novelty
- **Target Novelty:** **Novel in silico hit.** Zero PubMed records link linrodostat (`BMS-986205`, `ONO-7701`) to 15-hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `HPGD`, `CHEMBL1293255`, UniProt `P15428`). It exhibits low structural similarity (`max_tanimoto = 0.2179`) to known 15-PGDH inhibitors.
- **Structure-Based Profile:** Strong consensus docking (`-11.245 kcal/mol`; conf1 `-11.535 kcal/mol`, conf2 `-10.955 kcal/mol`) with `15` contacts and `3` polar interactions engaging canonical 15-PGDH catalytic/cofactor pocket residues (`SER138_A`, `GLN148_A`, `PHE185_A`, `ALA140_A`, `GLY184_A`, `ILE190_A`, `LEU139_A`, `MET143_A`, `MET213_A`, and `NAD302_A`). MD simulation confirms `STABLE_BINDER` (`RMSD = 1.085 Å`, interaction energy `-38.27 kcal/mol`).
- **Experimental Gap:** No biochemical `IC50`/`Ki` against `P15428` exists; binding remains purely computational.

---

## 2. ChEMBL Pharmacology & Off-Target Liability
- **Primary Potency:** Linrodostat is an irreversible, ultra-potent inhibitor of **Indoleamine 2,3-dioxygenase 1 (`CHEMBL4685`, IDO1)** with ChEMBL bioactivities of `IC50 = 0.5 nM` (`pChEMBL = 9.30`) and `IC50 = 1.7 nM` (`pChEMBL = 8.77`).
- **Off-Target Conflict:** Because IDO1 inhibition is irreversible and occurs at sub-nanomolar concentrations, any systemic exposure intended to engage 15-PGDH would cause near-complete systemic blockade of tryptophan catabolism into kynurenine. Worse, recent mechanistic data show that linrodostat stabilizes a non-enzymatic IDO1 conformation that can exert **adverse pro-tumorigenic effects** (promoting tumor cell proliferation and migration in FTC-133 models; `PMID:41262240`).

---

## 3. Oral Bioavailability, Clinical PK & Dose Realism
- **Oral Delivery:** Evaluated clinically as oral **linrodostat mesylate** tablets (`NCT03378310` absorption study; `PMID:39670852` Phase 1/2 `25–400 mg QD`, expansion `100–200 mg QD`, MTD `200 mg QD`).
- **Physicochemical & PK Constraints:** `MW = 410.9 Da`, `QED = 0.5276`, `4` rotatable bonds, and high lipophilicity (`XLogP = 6.5`, ChEMBL `ALogP = 6.58`), suggesting high plasma protein binding and low unbound fraction (`fu`).
- **Clinical Exposure vs. Affinity:** In humans, oral doses `>= 50 mg QD` exceed whole-blood IDO1 `IC90` and suppress serum kynurenine by ~60% (`PMID:39670852`). However, absolute oral bioavailability (`%F`), unbound human plasma `Cmax` (`nM`/`uM`), and `t1/2` are not itemized in open-access clinical abstracts, leaving unbound target engagement for 15-PGDH unverified.

---

## 4. Clinical Safety, DILI & Trial Attrition
- **Hepatotoxicity (DILI):** Dose-dependent transaminase elevations (AST/ALT) are a consistent clinical liability:
  - In newly diagnosed glioblastoma (`NCT04047706`, `PMID:42189896`), **Grade 3 transaminase DLTs** occurred in `2` patients at `50 mg QD` and `3` patients at `100 mg QD` (with nivolumab + RT), restricting RP2D to `50 mg QD`.
  - In advanced HCC (`PMID:38038862`, `50–100 mg QD` + nivolumab), AST/ALT elevations occurred in `3/8` patients (`37.5%`), including Grade 3 AST elevation, plus Grade 3 hyperglycemia and pancreatitis requiring discontinuation.
  - Across `590` patients in Phase 1/2 (`NCT02658890`, `PMID:39670852`), Grade 3/4 AEs occurred in `50.1%–63.4%` (primarily immune-related in checkpoint inhibitor combinations).
- **Methemoglobinemia Alert:** Contains a 4-chloroaniline substituent (`Nc1ccc(Cl)cc1`); clinical protocols explicitly excluded patients with cytochrome b5 reductase deficiency, G6PD deficiency, or elevated baseline methemoglobin.
- **Clinical Attrition:** Phase 2 trials `NCT02750514` (`PMID:41702354`, NSCLC) and `NCT03854032` (HNSCC) were `TERMINATED`, and the linrodostat arm of Phase 3 ENERGIZE (`NCT03661320`, MIBC) was discontinued.

---

## 5. Chemical Identity & Commercial Access
- **Identifiers:** PubChem `CID 121328278`, CAS `1923833-60-6`, `CHEMBL4297598` (`max_phase = 3.0`).
- **Availability:** Investigational oncology drug only — **not FDA-approved, not available OTC, and not a cheap generic**. Available solely as a research chemical via specialty vendors (e.g., MedChemExpress, Selleckchem).