# Primary Audit: Risperidone (`BROAD_03765` / `CHEMBL85`) vs. Human NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for chronic daily or intermittent pulse geroprotective use)

---

## 1. Computational & Structural Summary
- **Compound:** Risperidone (`CHEMBL85`, PubChem CID `5073`, CAS `106266-06-2`), MW `410.5` g/mol, XLogP `2.7`, QED `0.6577`, 4 rotatable bonds, `max_tanimoto = 0.2178`.
- **Target:** Human NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`).
- **In Silico Binding:** Consensus docking score `-9.931 kcal/mol` (`conf1`: `-9.849 kcal/mol`, `conf2`: `-10.014 kcal/mol`) with `13` total contacts (`2` polar) at `ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, MET408_A, MET661_A, PHE575_A, PRO352_A, THR439_A`.
- **MD Simulation:** `STABLE_BINDER` (`md_rmsd_mean_A = 2.884` Å, `md_interaction_kcal = -33.48` kcal/mol). No experimental biochemical `IC50`/`Kd` against purified NLRP3 is cataloged in ChEMBL.

---

## 2. PubMed Novelty & Target Biology Paradox
- **No Direct NLRP3 Inhibition Demonstrated:** Literature queries show no validated direct NLRP3 ATPase/inflammasome inhibitory activity for risperidone.
- **Opposing Pyroptotic Activation (`PMID:35615587`):** In *Frontiers in Aging Neuroscience* (2022), `PMID:35615587` demonstrated that risperidone (`0.1–10 µM` over 72 h) **reduced astrocyte viability and upregulated NLRP3, caspase-1, GSDMD, NLRC4, NLRP6, caspase-4, and IL-1β**, inducing **NLRP3/caspase-1-mediated astrocyte pyroptosis** and membrane pore formation (mitigated only by co-treatment with a selective histamine H1 agonist).
- **Other Preclinical Context (`PMID:36641890`):** While `PMID:36641890` reported cognitive amelioration in 1,2-diacetylbenzene-exposed mice via prolactin signaling, direct cellular evidence (`PMID:35615587`) indicates inflammasome activation/pyroptotic neurotoxicity rather than NLRP3 inhibition.

---

## 3. Human Oral Bioavailability, PK & Dose Realism
- **Oral Absorption & First-Pass Metabolism:** Absolute human oral bioavailability is **`%F = 70%`** (CV 25%; relative tablet vs. oral solution bioavailability `94%`; unaffected by food). Risperidone undergoes extensive hepatic **CYP2D6** first-pass metabolism to its active metabolite **9-hydroxyrisperidone (paliperidone)**, with `Tmax ~ 1 h` for parent risperidone and `~3 h` (CYP2D6 extensive metabolizers) to `~17 h` (poor metabolizers) for 9-hydroxyrisperidone.
- **Plasma Protein Binding & Clinical Unbound Exposure:** Risperidone is **`~90%` plasma protein bound** (paliperidone `~77%` bound). Across standard low/geriatric oral regimens (`0.5–2.0 mg/day`), steady-state trough combined active-moiety plasma levels are `~5.8–24.0 ng/mL` (`~14–58 nM` total), yielding **unbound plasma levels of only `~1.4–5.8 nM`** (10% free fraction).
- **Pharmacology Mismatch:** High-affinity antagonism at human **5-HT2A (`Ki = 0.16–0.4 nM`)** and **D2 (`Ki = 1.5–3.1 nM`)** receptors (`CHEMBL85`) saturates CNS monoaminergic signaling at sub-10 nM unbound concentrations. Achieving hypothetical micromolar NLRP3 occupancy—or the `0.1–10 µM` exposures studied in `PMID:35615587`—is clinically impossible without severe neurotoxicity and cardiotoxicity.

---

## 4. Clinical Safety & Regulatory Disqualification
- **FDA Black Box Warning:** Carries an FDA Boxed Warning for **increased mortality** (primarily cardiovascular failure/sudden death and pneumonia) and **increased cerebrovascular adverse events (stroke, TIA)** in **elderly patients with dementia-related psychosis**.
- **Cardiotoxicity / hERG Liability:** Potent **hERG (`Kv11.1`) channel blocker** with patch-clamp `IC50` values of **`160–261 nM`** (`0.16–0.92 µM` across expression systems; paliperidone `IC50 ~ 0.57 µM`), creating QT prolongation and torsades de pointes risk.
- **Systemic & CNS Liabilities:** Extrapyramidal symptoms (EPS), tardive dyskinesia, neuroleptic malignant syndrome, hyperprolactinemia, orthostatic hypotension, metabolic syndrome/dysglycemia, and astrocytic pyroptosis (`PMID:35615587`) directly conflict with longevity or geroprotective deployment.

---

## 5. Lab & Commercial Access
- **CAS Number:** `106266-06-2` (verified via PubChem `CID 5073`).
- **Availability:** Widely available as a low-cost **generic prescription-only (Rx) drug** and from chemical vendors for laboratory research; **not available OTC**.

---

## 6. Final Determination
Despite favorable in silico docking (`-9.931 kcal/mol`) and MD stability (`2.884` Å) against `Q96P20` (`CHEMBL1741208`), risperidone (`CHEMBL85`) is **rejected (`REJECTED_CLINICAL_SAFETY`)** due to its FDA Black Box mortality warning in aging populations, potent hERG inhibition (`IC50 ~ 160–261 nM`), sub-nanomolar 5-HT2A/D2 off-target pharmacology (`Ki ~ 0.16–3.1 nM`), and published induction of NLRP3/caspase-1 astrocytic pyroptosis (`PMID:35615587`).