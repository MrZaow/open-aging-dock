# Primary Audit: Ibcasertib (Chiauranib / CS2164) for 15-PGDH Inhibition

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for chronic daily or intermittent geroprotective pulse dosing)

---

## 1. Compound & Target Identity
- **Compound:** Ibcasertib (synonyms: Chiauranib, CS2164, CS-2164)
- **Identifiers:** `CHEMBL5095033` | PubChem `CID 49779393` | CAS `1256349-48-0` | Formula `C27H21N3O3` | MW `435.48` (`435.5`) g/mol
- **Physicochemical Profile:** `XLogP 5.1` (ChEMBL `ALogP 6.02`), `PSA 86.47 Å²`, `HBD 2`, `HBA 5`, `RotatableBonds 5`, `QED 0.3296`, 1 Lipinski Ro5 violation (high lipophilicity)
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`), `CHEMBL1293255`, UniProt `P15428`

---

## 2. Computational Binding & MD Evidence
- **Consensus Docking:** `-10.662 kcal/mol` (Conf1: `-11.089 kcal/mol`; Conf2: `-10.234 kcal/mol`)
- **Structural Novelty:** `max_tanimoto = 0.2262` relative to known 15-PGDH binders
- **Binding Pose Contacts:** 15 total contacts (2 polar) within the catalytic/cofactor cleft (`SER138_A`, `LEU139_A`, `ALA140_A`, `GLN148_A`, `GLY184_A`, `PHE185_A`, `ILE190_A`, `ILE194_A`, `MET213_A`, plus `NAD302_A`)
- **Molecular Dynamics:** `STABLE_BINDER` with mean ligand RMSD `1.068 Å` and interaction energy `-46.42 kcal/mol`

---

## 3. PubMed Novelty & ChEMBL Pharmacology
- **Literature Novelty:** PubMed and EuropePMC searches (`(chiauranib OR CS2164 OR ibcasertib) AND (15-PGDH OR HPGD OR hydroxyprostaglandin OR prostaglandin)`) returned **0 publications**. All published studies focus on oncology rather than prostaglandin metabolism or aging gerozyme modulation. Thus, predicted 15-PGDH engagement is **computationally novel** and unvalidated experimentally.
- **Known High-Affinity Targets (Off-Targets for 15-PGDH):**
  - **PDGFRα (`CHEMBL2007`):** `IC50 = 7.0 nM` (`pChEMBL = 8.15`) in ChEMBL.
  - **Multi-kinase oncology profile (`PMID:28004478`, ChEMBL mechanisms):** Potent **single-digit nanomolar (`IC50 < 10 nM`)** inhibitor of angiogenesis RTKs (**VEGFR1/2/3** [`CHEMBL2095227`], **PDGFRα**, **c-Kit**), mitotic **Aurora B kinase** (`CHEMBL2185`), and macrophage **CSF-1R**.
  - **Downstream Cytotoxicity:** Induces G2/M cell-cycle arrest via Aurora B blockade (`PMID:28004478`), apoptosis, ROS accumulation, p53 pathway activation (`PMID:33294260`), and `γ-H2AX` DNA-damage persistence when combined with radiation (`PMID:41845287`).

---

## 4. Oral Bioavailability, Human Clinical PK & Dose Realism
- **Clinical Development:** Orally administered investigational oncology drug in China (Phase 1–3, e.g., `NCT02122809` Phase 1; `NCT03166891` / `NCT03901118` Phase 1b/2 ovarian [`PMID:39123210`]; `NCT04830813` Phase 3 SCLC; `NCT04921527` Phase 3 ovarian; `NCT07445295` Phase 3 PDAC; `NCT05371899` `[14C]` mass balance).
- **Human PK (`NCT02122809`, `PMID:30642372`):** At continuous oral doses of `10–65 mg/day`, ibcasertib shows linear, dose-dependent PK with rapid absorption (`Tmax ~2 h`, range `1–4 h`) and slow elimination (`t1/2 ~25.6 h`), reaching steady state by day 8 with ~2-fold systemic accumulation.
- **PK Gaps vs. Affinity:** Exact human absolute oral bioavailability (`%F`), plasma protein binding (`fu`), and unbound plasma `Cmax` (`nM`) are not disclosed in the available public abstracts. Even assuming favorable oral exposure at the `50 mg/day` RP2D/MTD, single-digit nanomolar potency against PDGFRα (`IC50 = 7.0 nM`), VEGFR2, Aurora B, and CSF-1R guarantees **complete off-target kinase saturation** at any concentration likely to engage 15-PGDH.

---

## 5. Safety & Regimen Assessment (`REJECTED_CLINICAL_SAFETY`)
1. **Severe Clinical Toxicities at Oncology Doses (`PMID:30642372`, `NCT02122809`):** MTD is `50 mg/day`; DLT at `65 mg/day` was **Grade 3 hypertension**. Common treatment-related adverse events included **fatigue (61.1%)**, **proteinuria (44.4%)**, **hematuria (38.9%)**, **hypothyroidism (38.9%)**, **hypertriglyceridemia (33.3%)**, and **hypertension (33.3%)**.
2. **Mechanistic Contradiction with Tissue Regeneration:** 15-PGDH inhibition is pursued in aging to boost local `PGE2` and promote tissue/muscle regeneration. Concurrent nanomolar **Aurora B** inhibition (mitotic arrest/aneuploidy in proliferating stem/progenitor cells) and **VEGFR1-3** blockade (endothelial toxicity, hypertension, renal proteinuria, impaired angiogenesis/wound healing) directly antagonize regenerative endpoints and preclude chronic or pulse-dose geroprotective use.

---

## 6. Lab & OTC Access
- **CAS Number:** `1256349-48-0` (confirmed).
- **Availability:** Research-grade reagent only from specialty chemical suppliers (e.g., MedChemExpress, Selleckchem). **Not** FDA/EMA-approved, **not** an OTC supplement, and **not** available as an approved cheap generic.