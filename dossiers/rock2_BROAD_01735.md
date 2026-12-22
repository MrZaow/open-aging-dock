# Primary Scientific Audit: EW-7197 (Vactosertib) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Verdict
* **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
* **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` (not suitable for `CHRONIC_DAILY_CANDIDATE`)
* **Compound:** EW-7197 / TEW-7197 / Vactosertib (`CHEMBL3260567`, PubChem `CID:54766013`, CAS `1352608-82-2`)
* **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`)

EW-7197 exhibits strong predicted consensus docking to `ROCK2` (`-10.248 kcal/mol`; `conf1 = -10.006`, `conf2 = -10.49 kcal/mol`; 14 contacts, 1 polar contact across `ILE98_A`–`ASP232_A`) and high scaffold novelty (`max_tanimoto = 0.1702`), with zero prior `ROCK2` publications in PubMed. However, **no experimental `ROCK2` biochemical data exist** in ChEMBL (`0` records for `CHEMBL3260567` vs. `CHEMBL2973`) or PubMed, MD validation is absent (`md_verdict: null`), and EW-7197 is a highly potent **ALK5/ALK4/VEGFR2** kinase inhibitor (`IC50 = 11–97 nM`), creating major off-target pharmacology hurdles for aging repurposing.

---

## 2. Target Novelty & Structural Rationale
* **PubMed & ChEMBL Novelty:** Literature query for `(vactosertib OR EW-7197 OR TEW-7197) AND ROCK2` returned **0 hits**, confirming true mechanistic novelty against `O75116`. Direct lookup of `CHEMBL3260567` against `CHEMBL2973` also returned **0 bioactivity entries**.
* **Docking & Physicochemical Profile:** Consensus score `-10.248 kcal/mol` with interactions at `ALA119_A, ASP232_A, GLU105_A, GLU170_A, GLY101_A, GLY104_A, ILE98_A, LEU123_A, LEU221_A, LYS121_A` (hinge/P-loop/DFG-region kinase pocket). Molecular weight `399.4 Da`, `XLogP = 3.2`, `5` rotatable bonds, `QED = 0.4618`.

---

## 3. Pharmacology & Off-Target Selectivity (`CHEMBL3260567`)
EW-7197 is clinically developed as a selective ATP-competitive TGF-beta type I receptor (`ALK5`) inhibitor, not a `ROCK2` inhibitor:
* **TGF-beta receptor type-1 (`CHEMBL4439` / `CHEMBL2021750`):** `IC50 = 11.0–16.5 nM`, `Ki = 6.296–20.59 nM`
* **Activin receptor type-1B / ALK4 (`CHEMBL5310`):** `IC50 = 13.0 nM`
* **RIPK2 (`CHEMBL5014`):** `IC50 = 54.0 nM`
* **VEGFR2 / KDR (`CHEMBL279`):** `IC50 = 97.0 nM`
* **p38alpha / MAPK14 (`CHEMBL260`):** `IC50 = 1720.0 nM`
* **BMP/Activin family (`CHEMBL5311`, `CHEMBL5903`, `CHEMBL5275`, `CHEMBL5476`):** `IC50 = 10000.0 nM`

At any systemically active dose, nanomolar inhibition of `ALK5`, `ALK4`, `RIPK2`, and `VEGFR2` will dominate in vivo pharmacology unless `ROCK2` affinity is proven to be low-nanomolar or sub-nanomolar.

---

## 4. Pharmacokinetics, Bioavailability & Unbound Exposure vs. Affinity
* **Preclinical PK (`CHEMBL3260908`, rat):** Oral bioavailability `%F = 51.0%`, `t1/2 = 2.5 h`, `CL = 60.0 mL/min/kg`, `Vdss = 1.3 L/kg`, `Cmax = 4055.78 nM` (`1620 ng/mL`).
* **Human Clinical PK (`NCT02160106`, `PMID:31300967`, `PMID:31673825`):** In 29 patients with advanced solid tumors dosed orally at `30–340 mg` QD (fasted), absorption was rapid (`median tmax = 1.2–1.5 h`) with rapid elimination (`median t1/2 = 3.0–3.2 h`), dose-proportional AUC, apparent clearance `CL/F = 29–31.9 L/h`, apparent distribution volume `Vd/F = 133 L` (`Vc/F = 82.9 L`), and negligible 5-day accumulation (`0.87`).
* **Unbound Exposure vs. Predicted Affinity:** At the Phase 1b oncology MTD of `200 mg` BID (`NCT03143985`, `PMID:39191755`), approximate peak total plasma concentrations estimated from `dose / (Vd/F)` are low-micromolar (`~1–3 uM`, exact clinical `Cmax` not reported in `PMID:31300967` abstract). With ~97% plasma protein binding (`fu ≈ 0.03`), unbound `Cmax,u` (~`30–90 nM`) exceeds `ALK5`/`ALK4` `IC50` (`11–13 nM`) and approaches `RIPK2`/`VEGFR2` `IC50` (`54–97 nM`). Because `ROCK2` biochemical `IC50`/`Ki` is unknown, target engagement cannot be confirmed.

---

## 5. Clinical Safety, Commercial Status & Regimen Fit
* **Safety & Toxicology:** Low hERG liability (`CHEMBL240`, `IC50 = 31040.0 nM` / `31.04 uM`); minimal CYP1A2/2C9/2C19/2D6/3A4 inhibition (`IC50 > 10000 nM`; `44.8%` CYP3A4 inhibition at `10 uM`); dog telemetry `NOAEL = 100.0 mg/kg` (`CHEMBL373`). Phase 1/2 trials (`NCT02160106`, `NCT03143985` [`PMID:39191755`], `NCT03724851` [`PMID:42481476`]; note `NCT05400122` suspended and `NCT03844750` terminated) showed manageable TRAEs (fatigue, nausea, abdominal pain, myalgia, anemia, transient transaminase elevations) without severe acute cardiotoxicity.
* **Regimen Justification (`INTERMITTENT_PULSE_ONLY`):** Chronic daily geroprotective dosing (`CHRONIC_DAILY_CANDIDATE`) is inappropriate because continuous systemic `ALK5`/`ALK4` + `VEGFR2` inhibition carries long-term risks of immune suppression, impaired wound healing, vascular/valvular remodeling, and hypertension; oncology trials accordingly use intermittent schedules (e.g., 5 days on / 2 days off).
* **CAS & Commercial Availability:** CAS `1352608-82-2` verified. **Not FDA-approved and not OTC**; Phase 1/2 investigational drug available solely as a research reagent.

## 6. Recommended Next Steps
1. Run molecular dynamics (`md_verdict`) on the `ROCK2` (`O75116`) complex to test pose stability.
2. Measure direct `ROCK2` (`CHEMBL2973`) `IC50`/`Ki` in vitro; deprioritize unless potency is `< 10 nM` (competitive with `ALK5`).