# Tier 1 Primary Audit: Nemiralisib (`BROAD_02986`) vs. sEH / EPHX2 (`CHEMBL2409`)

## 1. Compound & Target Identity
- **Candidate**: Nemiralisib (`GSK2269557`, `CHEMBL2216859`; succinate salt `CHEMBL4297193`; HCl salt `CHEMBL5314409`), CAS `1254036-71-9` (free base) / `1254036-77-5` (HCl salt), PubChem CID `49784002`.
- **Regulatory / Commercial Status**: Investigational Phase 2 asset (discontinued/stalled in respiratory trials; **not FDA-approved, not OTC**). Available solely as a research reagent from chemical vendors (e.g., MedChemExpress, Selleck Chemicals, Sigma-Aldrich, MedKoo).
- **Target**: Human soluble epoxide hydrolase (`sEH` / `EPHX2`, `CHEMBL2409`, UniProt `P34913` / `HYES_HUMAN`).
- **In Silico Docking & Physicochemical Profile**: Consensus score **-11.721 kcal/mol** (`conf1`: `-11.826 kcal/mol`; `conf2`: `-11.616 kcal/mol`), `14` contacts (`2` polar) engaging active-site residues including catalytic `ASP335_A` alongside `ASP496_A`, `GLN384_A`, `TRP336_A`, `PHE381_A`, `PHE497_A`, `LEU408_A`, `LEU499_A`, `MET339_A`, and `PHE267_A`. No MD validation has been performed (`md_verdict: null`). `MW = 440.55 Da`, `XLogP = 3.9` (`LogD7.4 = 3.49`), `PSA = 76.98 Å²`, `QED = 0.4068`.

---

## 2. PubMed Novelty & Pharmacology / Off-Target Assessment
- **Repurposing Novelty (High)**: ChEMBL contains **0 bioactivity records** for nemiralisib against `CHEMBL2409` (`EPHX2`). EuropePMC queries combining `nemiralisib`/`GSK2269557` with `EPHX2`/`epoxide hydrolase`/`sEH` returned only `4` respiratory landscape/review articles (`PMID:38731891`, `PMID:38155869`, `PMID:26244017`, `PMID:31334840`) that discuss PI3Kδ and sEH inhibitors separately; **no study reports nemiralisib binding or inhibiting EPHX2**. Structural similarity to known `CHEMBL2409` ligands is very low (`max_tanimoto = 0.1319`). No longevity/healthspan trials exist (`42` aging-keyword hits relate to geriatric COPD/bronchiectasis/APDS reviews such as `PMID:42479305`, `PMID:42652680`).
- **Primary Pharmacology & Severe Off-Target Dominance (PI3Kδ)**: Nemiralisib is an ultra-potent, selective inhibitor of **PI3Kδ (`CHEMBL3130`)** with **`Ki = 0.1259 nM`** (`pChEMBL = 9.90`; `IC50 < 100 nM`; `PMID:30532965`, `PMID:22924688`), showing >12,000-fold selectivity over PI3Kβ (`CHEMBL3145`, `IC50 = 1584.89 nM`), ~40,000-fold over PI3Kα (`CHEMBL4005`, `IC50 = 5011.87 nM`), and ~50,000-fold over PI3Kγ (`CHEMBL3267`, `IC50 = 6309.57 nM`).
- **DDI / CYP Liability**: In vitro and clinical DDI studies (`PMID:32009006`, `NCT03398421`) establish nemiralisib as a **CYP3A4 substrate, a potent metabolism-dependent inhibitor (MDI) of CYP3A4, and a P-gp substrate**; co-administration with itraconazole (`200 mg QD`) increased inhaled nemiralisib `AUC0-inf` by **2.01-fold**.

---

## 3. Human Bioavailability (%F), Exposure vs. Affinity Margin
- **Human Oral Bioavailability (`%F`) & First-Pass ADME**: Although preclinical DMPK in ChEMBL (`CHEMBL3301361`) reported low rodent oral `%F < 2.0%` (`CL = 50 mL/min/kg`), a definitive human `[14C]` IV microtracer + oral/inhaled crossover study (`PMID:31649125`, healthy men, `n=6`, `800 µg` oral / `1000 µg` inhaled) demonstrated **human oral bioavailability `%F = 35%`** (`F_abs = 0.48`, high gut-wall escape `F_g = 0.83`, low hepatic extraction `E_h = 0.10`), **inhaled bioavailability `38%`** (`F_lung = 29%`), low systemic blood clearance (`CL = 10.0 L/h`), large `Vss = 728 L`, and a long terminal half-life (**`t1/2 = 40–55 h`**, `PMID:31649125`, `PMID:30303626`), with biliary excretion/enterohepatic recirculation.
- **Unbound Plasma `Cmax` vs. Predicted Affinity**:
  - In healthy adults (`PMID:30055824`, `NCT02691325`), single inhaled Ellipta doses yielded total plasma `Cmax = 174.3 pg/mL` (`0.396 nM`) at `100 µg` and `398.9 pg/mL` (`0.905 nM`) at `200 µg` (charcoal block confirmed ~23% oral contribution). Repeat daily dosing (`PMID:30303626`, `200–700 µg QD`) yields `1.5–1.7×` `Cmax` accumulation (`2.4–3.0×` `AUC0-24`) at steady state (day 6–7). Scaling linearly (`PMID:34113095`), at `750–1000 µg/day`, steady-state total `Cmax` is `~5.2–7.0 nM`.
  - With human plasma protein binding **`PPB = 96.42%–97.0%`** (`fu ≈ 0.030–0.036`, ChEMBL), unbound **`Cmax,u`** at clinical doses (`100–1000 µg/day`) is only **`~0.012–0.25 nM`**.
  - **Therapeutic Window Failure**: Even if `-11.721 kcal/mol` translated optimistically to low-nanomolar `EPHX2` binding (`~2.5 nM`), clinical `Cmax,u` (`≤0.25 nM`) is **≥10-fold below target engagement** (and likely `>100–1000×` below typical unvalidated docking hit `IC50`s), while already exceeding **`PI3Kδ Ki = 0.126 nM`**.

---

## 4. Clinical Safety & Regimen Classification
- **Clinical Trial Safety (`NCT02593539`, `NCT02691325`, `NCT03189589`, `NCT01762878`, `NCT01462617`, `NCT02130635`)**: Across Phase 1/2 respiratory trials (`N=938` in 12-week COPD study `PMID:34113095`; asthma `PMID:30217958`; APDS `PMID:36841351`; systematic review `PMID:38503629`), inhaled nemiralisib (`12.5–2000 µg/day`) had **no black-box warning (`black_box_warning = 0`)**, no DILI or hERG clinical signals reported, and acceptable short-term tolerability (main AE: dose-dependent post-inhalation cough up to `35%–80%`), though all efficacy endpoints in COPD, asthma, and APDS failed.
- **Systemic Toxicity Uncertainty**: Oral systemic safety above microgram exposures is **untested in humans**; chronic systemic PI3Kδ blockade carries known class risks (opportunistic infections, immune-mediated colitis, pneumonitis, transaminitis), compounded by **CYP3A4 MDI DDI risk** (`PMID:32009006`).
- **Regimen Classification**: **`INTERMITTENT_PULSE_ONLY`** (contingent on wet-lab EPHX2 verification). Chronic daily systemic administration (`CHRONIC_DAILY_CANDIDATE`) is **not viable** due to sub-nanomolar PI3Kδ immunosuppression (`Ki = 0.126 nM`) and CYP3A4 MDI; if biochemical testing shows `EPHX2 IC50 > 10 nM` (no selectivity window over PI3Kδ), reclassify to `REJECTED_CLINICAL_SAFETY`.

## 5. Required Next Verification Steps
1. **Biochemical EPHX2 (`P34913`) enzymatic `IC50`/`Ki` assay** and 100 ns MD simulation (`md_verdict` currently `null`).
2. **Selectivity check**: Confirm whether any EPHX2 engagement occurs below the `0.126 nM` PI3Kδ `Ki` threshold (unlikely without scaffold redesign).