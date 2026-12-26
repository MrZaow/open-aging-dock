# Primary Scientific Audit: Dolutegravir (`BROAD_01500` / `CHEMBL1229211`) vs. Human NLRP3 (`CHEMBL1741208`)

## 1. Executive Summary & Verdict
- **Verdict**: `UNCERTAIN_NEEDS_DATA`
- **Regimen Classification**: `INTERMITTENT_PULSE_ONLY` (prescription-only HIV-1 integrase inhibitor; unsuitable for unmonitored chronic daily anti-aging use without direct NLRP3 biochemical validation and hepatic monitoring).
- **Rationale**: Dolutegravir exhibits strong consensus docking (`-9.665 kcal/mol`) and high structural novelty (`max_tanimoto = 0.1942`) against the NLRP3 NACHT domain (`CHEMBL1741208`, `UniProt:Q96P20`), with no prior direct NLRP3 binding confirmed in the literature. However, MD validation is absent (`md_verdict: null`), high plasma protein binding ($\ge 98.9\%$) limits unbound clinical $C_{max}$ to $\le 96\text{ nM}$ at 50 mg QD, and published cellular studies show both BRD9-mediated pyroptosis attenuation (`PMID:41943612`) and cART-associated NLRP3 transcriptional activation (`PMID:37047241`, `PMID:37148425`).

---

## 2. Docking & Structural Novelty
- **Target**: Human NACHT, LRR and PYD domains-containing protein 3 (NLRP3; `CHEMBL1741208`, `UniProt:Q96P20`).
- **Ligand**: Dolutegravir (`BROAD_01500`, `CHEMBL1229211`, MW `419.38 g/mol`, QED `0.7825`, Max Phase `4.0`).
- **Scores & Interactions**:
  - Consensus affinity: **`-9.665 kcal/mol`** (`conf1_kcal`: `-9.394 kcal/mol`, `conf2_kcal`: `-9.936 kcal/mol`; rough thermodynamic estimate $K_d \approx 82\text{ nM}$ at 298 K, unvalidated by MD).
  - Contacts: `11` total contacts (`3` polar) engaging `ALA227_A, ARG578_A, ASP662_A, ILE411_A, MET408_A, MET661_A, PHE575_A, THR439_A, TYR443_A, TYR632_A`.
  - Tanimoto similarity to known NLRP3 ligands: **`0.1942`** (novel scaffold).
  - Molecular Dynamics: Not yet run (`md_verdict: null`, `md_rmsd_mean_A: null`).

---

## 3. PubMed Novelty & ChEMBL Pharmacology
- **Direct NLRP3 Novelty**: No PubMed record demonstrates direct dolutegravir binding or enzymatic/ATPase inhibition of NLRP3 (`Q96P20`).
- **Conflicting & Confounding Literature**:
  - `PMID:41943612` (2026) identified dolutegravir via virtual screening and cellular thermal shift assays as a **direct BRD9 inhibitor** that attenuated high-glucose-induced pyroptosis in peritoneal mesothelial cells—indicating that any observed anti-pyroptotic phenotype could stem from BRD9 epigenetic modulation rather than direct NLRP3 blockade.
  - Conversely, `PMID:37148425` (2023) and `PMID:37047241` (2023) reported that dolutegravir-containing cART regimens (TDF/3TC/DTG) promoted **transcriptional activation of the NLRP3 inflammasome**, dysregulated autophagy in microglia, and insulin resistance in HepG2 liver cells.
- **ChEMBL Known Pharmacology**: Potent HIV-1 integrase strand transfer inhibitor (`CHEMBL3471`, `IC50 = 2.7 nM`; `CHEMBL378`, `IC50 = 0.5–2.0 nM`; `CHEMBL613758`, `IC50 = 1.7–22.0 nM`).

---

## 4. Oral Bioavailability, PK & Unbound Cmax Realism
- **Absorption & Formulation**: Rapid oral absorption ($T_{max} = 2\text{--}3\text{ h}$); absolute human `%F` is not established in FDA labeling, though high-fat meals increase AUC and $C_{max}$. Standard oral tablets achieve high systemic exposure without liposomal or phytosome delivery systems.
- **First-Pass & Clearance**: Primarily cleared via hepatic **UGT1A1** glucuronidation with minor **CYP3A4** oxidation; terminal half-life $t_{1/2} \approx 14\text{ h}$ (~53% fecal unchanged, ~18.9% urinary metabolites).
- **Unbound $C_{max}$ vs. Predicted Affinity**:
  - At the standard 50 mg once-daily fasted clinical dose, steady-state total plasma $C_{max} \approx 3.67\text{ }\mu\text{g/mL}$ (**$8.75\text{ }\mu\text{M}$**).
  - Plasma protein binding is **$\ge 98.9\%$** (unbound fraction $f_u \le 1.1\%$), yielding an **unbound plasma $C_{max,u} \le 0.096\text{ }\mu\text{M}$ (~96 nM)**.
  - Even assuming ideal docking translation (~82 nM), the clinical unbound exposure sits right at the boundary with minimal therapeutic window if true NLRP3 $IC_{50}$ lies in the micromolar range.

---

## 5. Clinical Safety & Regimen Fit (`INTERMITTENT_PULSE_ONLY`)
- **Regulatory Safety Profile**: Single-agent dolutegravir (*Tivicay*) has `black_box_warning = 0` in ChEMBL/FDA labeling and extensive Phase 3/4 clinical trial experience (`NCT03547908`, `NCT02370979`, `NCT03754803`, `NCT04487145`, `NCT05585307`). Combination tablets (e.g., with lamivudine/tenofovir) carry boxed warnings for acute HBV exacerbations.
- **Key Risks**: Asymptomatic ALT/AST elevations ($>3\times\text{ULN}$ in 2–5%), rare post-marketing **drug-induced liver injury (DILI)** / acute liver failure, severe systemic **hypersensitivity reactions** with multi-organ/hepatic dysfunction, HBV/HCV exacerbation risk, and metabolic/weight-gain concerns in cART.
- **Regimen Classification (`INTERMITTENT_PULSE_ONLY`)**: Not suitable as a chronic daily OTC geroprotector due to Rx-only HIV antiretroviral status, DILI/hypersensitivity risk, tight unbound PK margin ($\le 96\text{ nM}$), and conflicting pro- vs. anti-inflammasome reports.

---

## 6. Lab Access, CAS & Recommendations
- **CAS Numbers**: `1051375-16-6` (free acid); `1051375-19-9` (sodium salt).
- **Availability**: Prescription-only drug (*Tivicay*, ViiV Healthcare; regional generic availability varies with patent exclusivity); **not OTC**. Available as a standard chemical reagent (e.g., Cayman Chemical, LGC Standards) for in vitro assays.
- **Next Steps**:
  1. Run MD simulation on the NLRP3 NACHT complex (`CHEMBL1741208`) to verify binding stability.
  2. Test direct NLRP3 ATPase / IL-1β inhibition ($IC_{50}$) in cell-free and THP-1/macrophage assays alongside a BRD9-knockout control (`PMID:41943612`) to separate direct NLRP3 activity from BRD9 off-target effects.