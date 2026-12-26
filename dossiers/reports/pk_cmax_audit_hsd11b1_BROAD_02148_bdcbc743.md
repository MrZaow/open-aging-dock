<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_02148 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Hydroxyprogesterone Acetate (`hsd11b1_BROAD_02148`)

## 1. Compound Identity & Regulatory Status
- **Name / Synonyms:** Hydroxyprogesterone acetate (17α-hydroxyprogesterone acetate, 17α-acetoxyprogesterone, OHPA; historical brands **Prodox**, **Gestageno**)
- **Identifiers:** PubChem CID `10156152` | CAS `302-23-8`, `17308-02-0` | ChEMBL `CHEMBL3273984` | KEGG `D08053` | ATC `G03DA03` | UNII `L124O66YSI`
- **Physicochemical Properties:** $\text{C}_{23}\text{H}_{32}\text{O}_4$, MW `372.5 g/mol`, XLogP `3.7`, 3 rotatable bonds.
- **Critical Disambiguation:** OHPA is chemically distinct from **hydroxyprogesterone caproate** (OHPC / Makena, CAS `630-56-8`, IM depot withdrawn by the FDA in 2023) and **medroxyprogesterone acetate** (MPA / Provera / DMPA, 6α-methyl analog).
- **Marketing Status:** OHPA (Prodox) was introduced in 1957 and is **discontinued / no longer marketed in any country**; no active FDA or EMA product label exists.

## 2. Human Dosing, Bioavailability (%F), Plasma Cmax & BBB Penetration
- **Historical Human Dosing:**
  - **Oral:** **25 mg and 50 mg oral tablets** (Prodox, Upjohn; e.g., 25 mg oral OHPA compared against 5 mg oral MPA in functional uterine bleeding, PMID `13639329`), and **100 mg OHPA + 80 µg mestranol** sequential oral contraceptive (*Hormolidin*, early 1970s).
  - **Parenteral:** **150–350 mg IM** microcrystalline aqueous suspension (uterine duration of action 9–16 days).
- **Direct Human PK Data Gap:** Because OHPA was developed in the 1950s (PMID `13475464`) and displaced by MPA before modern LC-MS/RIA PK profiling, **no quantitative human `%F`, `Cmax`, `fu`, `t1/2`, or CSF/brain-to-plasma `BBB` values are reported** in FDA/EMA labels, ChEMBL, or PubMed/EuropePMC PK studies. Literature describes oral `%F` as **very low** (though active compared to unesterified progesterone).
- **Structural Analog Benchmark (Oral Medroxyprogesterone Acetate, FDA Provera Label):**
  - **Oral `%F`:** Absolute `%F` is not formally established in humans; food increases MPA `Cmax` by 50–70% and AUC by 18–33%. Because OHPA lacks MPA's metabolic-blocking 6α-methyl substituent (requiring ~5× higher clinical doses: 25 mg vs. 5 mg), OHPA's oral `%F` is expected to be **lower than MPA**.
  - **Total & Unbound `Cmax`:** Oral MPA 20 mg (single dose) yields mean total `Cmax` = **1.01 ng/mL** (`2.61 nM` for MPA), and 10 mg/day steady-state yields **0.71 ng/mL** (`1.84 nM`). Even under an optimistic linear dose-scaling assumption for 25–50 mg OHPA (ignoring faster A/B-ring clearance), total `Cmax` would lie around **~2.5–6.7 nM** (and likely lower). Applying MPA's plasma protein binding (**86–90%**, predominantly albumin, no SHBG binding; `fu` = **0.10–0.14**) gives an estimated **unbound human `Cmax` ≈ 0.2–1.0 nM** (sub-nanomolar upper bound).
  - **Half-Life (`t1/2`):** Uncharacterized orally for OHPA (MPA oral `t1/2` = **12–16 hours** single dose, **16.6 hours** steady state).
  - **BBB Penetration:** As a lipophilic pregnane steroid (`MW 372.5`, `XLogP 3.7`), CNS penetration is qualitatively expected (analogous to MPA's central gonadotropin suppression and CNS labeling), but quantitative brain/CSF `Kp,uu` values are unavailable.

## 3. Target Potency vs. Unbound Exposure & ClinicalTrials.gov Audit
- **Target Potency (`11β-HSD1` / `HSD11B1`):** `consensus_kcal = -10.253 kcal/mol` corresponds thermodynamically ($\Delta G = RT \ln K_i$) to ~`30 nM` idealized $K_d$, though docking/consensus scores typically overestimate true biochemical potency by 10–100× (plausible experimental $\text{IC}_{50}$: **30 nM to >1–10 µM**). ChEMBL (`CHEMBL3273984`) contains **zero** 11β-HSD1 assay data for OHPA (published 11β-HSD1 steroid inhibitors are primarily 11α/11β-hydroxyprogesterone derivatives).
- **PK/PD Margin & Endocrine Block:** Estimated unbound human `Cmax` (**~0.2–1.0 nM**) is **30–150× below** even an idealized 30 nM potency and >1,000× below micromolar potency. Furthermore, OHPA is a potent **progesterone receptor (PR) agonist** (PMID `18060946`: $\text{PR}_A\ \text{IC}_{50} = 16.8\text{ nM}$, $\text{PR}_B\ \text{IC}_{50} = 12.6\text{ nM}$; ChEMBL RBA = `67%`), so escalating systemic exposure to reach 11β-HSD1 engagement would saturate PR and cause severe endocrine/metabolic/thromboembolic and geriatric CNS liabilities.
- **ClinicalTrials.gov Audit:** All 5 pre-fetched trials (`NCT01296152`, `NCT01966575`, `NCT05767086`, `NCT01421368`, `NCT01607320`) enrolled reproductive-age women (ages 13–50) and tested **DMPA/MPA, dydrogesterone, generic progestins, or raloxifene/clomiphene**—**none** tested OHPA or aging/age-related indications.

## 4. Verdict: `PK_LOW_EXPOSURE`
OHPA has **very low, unquantified oral bioavailability**, is **discontinued globally**, and achieves an estimated **sub-nanomolar unbound `Cmax` (~0.2–1 nM by MPA benchmark)** that is far below plausible 11β-HSD1 inhibitory potency, while potent on-target PR agonism (`12.6–16.8 nM`) prevents dose escalation and precludes chronic systemic repurposing (no formulation workaround can decouple systemic 11β-HSD1 exposure from PR toxicity).