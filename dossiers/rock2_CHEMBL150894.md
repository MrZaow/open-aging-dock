# Primary Audit: CEP-5214 (`CHEMBL150894`) vs. ROCK2 (`CHEMBL2973` / UniProt `O75116`)

## 1. Executive Summary & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (unsuitable for chronic daily or intermittent geroprotective dosing)
- **Compound Identity:** **CEP-5214** (`CHEMBL150894`, PubChem `CID:10275001`, CAS `402857-39-0`; MW `440.5 g/mol`, XLogP `3.9`, 6 rotatable bonds, QED `0.3941`), an indenopyrrolocarbazole small-molecule kinase inhibitor. Its water-soluble *N,N*-dimethylglycine ester prodrug is **CEP-7055** (PubChem `CID:9936664`).
- **Docking & Novelty Snapshot:** Consensus docking to ROCK2 (`CHEMBL2973`) is `-9.832 kcal/mol` (`conf1`: `-9.684 kcal/mol`, `conf2`: `-9.98 kcal/mol`; 13 contacts, 4 polar; `max_tanimoto = 0.1633`; `md_verdict = null`). PubMed shows **0 publications** (`pubmed_novelty = []`) linking CEP-5214 or CEP-7055 to ROCK2 or aging/longevity.

## 2. Pharmacology & Off-Target Liability Profile
*(Note: The ChEMBL REST API returned HTTP 500 during both pre-fetch and live verification; quantitative pharmacology was verified directly via PubChem BioAssay for `CID:10275001` and PubMed primary literature.)*

CEP-5214 is not a selective ROCK2 inhibitor; it is a **low-nanomolar pan-VEGFR and FLT3 oncology kinase inhibitor** (`PMID:14640546`, `PMID:14522925`):
- **FLT3** (`P36888`): `IC50 = 1.6 nM` (`0.0016 uM`, AID 213582)
- **VEGFR-3 / FLT-4** (`P35916`): `IC50 = 4 nM` (`0.004 uM`, AID 216621; `17 nM` in `PMID:14522925`)
- **VEGFR-2 / KDR** (`P35968`): `IC50 = 8 nM` (`0.008 uM`, AID 216780; `18 nM` biochemical and `~10 nM` HUVEC autophosphorylation in `PMID:14522925`)
- **VEGFR-1 / FLT-1** (`P17948`): `IC50 = 16 nM` (`0.016 uM`, AID 216637; `12 nM` in `PMID:14522925`)
- **c-KIT** (`P10721`): `IC50 = 57 nM` (`0.057 uM`, AID 163726)
- **FGFR1** (`P11362`): `IC50 = 162 nM` (`0.162 uM`, AID 73446)
- **PDGFR-beta** (`P09619`): `IC50 = 406 nM` (`0.406 uM`, AID 161398)
- **JNK1** (`P45983`): `IC50 = 448 nM` (`0.448 uM`, AID 219490)
- **Lower-potency / inactive targets (`IC50 >= 3–10 uM`):** Chk1 (`O14757`, `3 uM`), Chk2 (`O96017`, `3 uM`), TrkA (`P04629`, `3 uM`), CDK1 (`P06493`, `10 uM`), p38-alpha (`Q16539`, `10 uM`), PKC (`P05696`, `10 uM`), TIE-2 (`Q02763`, `10 uM`), and IRK (`P06213`, `10 uM`).

No biochemical `IC50` or `Ki` for ROCK2 (`O75116`) is documented in PubChem BioAssay or PubMed. Even if CEP-5214 possessed weak off-target ROCK2 activity, any systemic exposure capable of engaging ROCK2 would overwhelmingly saturate FLT3 (`1.6 nM`), VEGFR-1/2/3 (`4–18 nM`), and c-KIT (`57 nM`).

## 3. Oral Bioavailability, PK & Cmax vs. Affinity
- **Parent Oral Insolubility:** Unmodified CEP-5214 (`CHEMBL150894`) exhibits poor aqueous solubility that limits direct oral absorption (`PMID:14640546`).
- **Prodrug Requirement & Preclinical PK:** Conversion to the *N,N*-dimethylglycine ester prodrug **CEP-7055** (`CID:9936664`) increased aqueous solubility (~4,000-fold), yielding rodent oral bioavailability (`%F`) of ~15–20% after rapid in vivo ester cleavage back to CEP-5214 (`PMID:14640546`). In rats dosed at `30 mg/kg`, CEP-5214 plasma `Cmax` reached `0.22699 uM` (`~227 nM`, PubChem AID 14473 / `PMID:14640546`), with ~39% plasma protein binding (AGP), corresponding to ~`138 nM` unbound—already ~8–85-fold above its `IC50` for FLT3 and VEGFR-1/2/3.
- **Human PK Gap:** Although CEP-7055 entered and completed Phase 1 oncology trials (`PMID:12949633`, `PMID:16891460`), `clinical_trials_count = 0` on ClinicalTrials.gov and no peer-reviewed human Phase 1 MTD, `%F`, or unbound `Cmax` values were published before clinical discontinuation.

## 4. Clinical Safety, Commercial Status & Repurposing Risk
- **On-Target Anti-Angiogenic & Hematopoietic Toxicity:** Potent dual pan-VEGFR (`4–18 nM`) plus FLT3 (`1.6 nM`) and c-KIT (`57 nM`) inhibition carries class-defining risks of hypertension, impaired microvascular integrity/wound healing, hemorrhage, thromboembolism, proteinuria, and myelosuppression, which are incompatible with non-oncology aging prophylaxis. Specific hERG `IC50` and human DILI datasets are absent from public records, and clinical development of CEP-7055 was discontinued.
- **CAS & Availability:** CAS `402857-39-0` is verified for CEP-5214 (`CID:10275001`). It is **not** an approved drug or OTC supplement; it is supplied solely as a research reagent (e.g., MedChemExpress, MedKoo).

## 5. Key References
- `PMID:14640546` (Gingrich et al., *J Med Chem* 2003): SAR, VEGFR-1/2/3 `IC50` (16/8/4 nM), rat `Cmax` (`0.22699 uM`), and CEP-7055 prodrug design.
- `PMID:14522925` (Ruggeri et al., *Cancer Res* 2003): Preclinical anti-angiogenic pharmacology (VEGFR-1/2/3 `IC50` 12/18/17 nM, HUVEC `IC50 ~10 nM`) and Phase 1 entry.
- `PMID:16891460` (Jones-Bolin et al., *Mol Cancer Ther* 2006): Orthotopic tumor combination studies noting completion of Phase 1 oncology trials for CEP-7055.
- `PMID:12949633` (Bayés et al., *Methods Find Exp Clin Pharmacol* 2003): Early clinical trial tracking of CEP-7055.