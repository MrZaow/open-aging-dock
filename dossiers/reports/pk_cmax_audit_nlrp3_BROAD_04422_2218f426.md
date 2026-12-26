<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04422 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical Pharmacokinetics & Translational Safety Audit: Toltrazuril (`BROAD_04422` / `nlrp3_BROAD_04422`)

**Target:** Human NLRP3 (`Q96P20`, `CHEMBL1741208`) | **Consensus Docking:** `-9.482 kcal/mol`  
**Compound:** Toltrazuril (`BAY VI 9142`, `NSC-759176`, `CHEMBL2104931`, CAS `69004-03-1`)  
**Verdict:** **`PK_SAFETY_BLOCK`**

---

## 1. Executive Summary & Regulatory Identity Trap

Despite the repurposing-library tag `"phase": "Launched"`, **toltrazuril is NOT approved for human use by the FDA, EMA, or any major human regulatory agency**. Its `"Launched"` designation reflects **veterinary commercialization** (`Baycox®`, `Forceris®`, `Procox®` with emodepside). Both toltrazuril and its irreversible active metabolite **ponazuril** (toltrazuril sulfone; `CHEMBL2104856`, `Marquis®`) return **HTTP 404** in OpenFDA human drug labeling (`drug/label.json`), appear only as **bulk compounding powders** (`finished: false`) in OpenFDA NDC (`38779-1843`, `60592-239`), and carry an explicit FDA veterinary warning **"Not for use in humans"** on `Marquis®` (FDA NADA `#141-188`, DailyMed SPL `888b1dde-fc9b-4022-b24b-7162da32e4e2`). In ChEMBL (`CHEMBL2104931`), `first_approval = null`, `oral = false`, `drug_indications = []`, and `mechanisms = []` (the `max_phase = 2.0` flag reflects USAN dictionary curation, `CHEMBL2107839`, not human clinical trials).

Crucially, **human exposure data exist indirectly via its active sulfone metabolite**: AlzeCure Pharma repurposed ponazuril as **`ACD855`** (a pan-Trk PAM) and evaluated it in humans, but **terminated development because ACD855 exhibited "a too long half-life in humans to allow further development"** (`PMID:38353689`, `PMC11001683`), forcing redesign to `ACD856` (`t1/2 ≈ 20 h`). No human `%F`, `Cmax`, `AUC`, or `fu` values for toltrazuril or `ACD855` are publicly disclosed. Combining this **confirmed human PK liability**, **zero human safety label**, **nonlinear saturable elimination** (`PMID:36570513`), **extreme tissue persistence** (176–270 day piglet kidney withdrawal intervals, `PMID:40441282`), **mammalian mitochondrial DHODH/Complex I inhibition at 10 uM** (`PMID:9776318`), **equine uterine edema at 6× dose** (`PMID:19746665`), and **absence of any experimental NLRP3 inhibition data**, toltrazuril receives a hard **`PK_SAFETY_BLOCK`** verdict for chronic human aging/NLRP3 repurposing.

---

## 2. Chemical Identity & Active Metabolite Profile

| Property | Toltrazuril (Parent) | Ponazuril / ACD855 (Sulfone Metabolite) |
| :--- | :--- | :--- |
| ChEMBL ID | `CHEMBL2104931` | `CHEMBL2104856` |
| Synonyms | `BAY VI 9142`, `NSC-759176`, `Baycox®` | Toltrazuril sulfone, `ACD855`, `Marquis®` |
| CAS / UNII / Cross-Refs | CAS `69004-03-1`; UNII `QVZ3IAR3JS`; PubChem CID `68591`; ChEBI `CHEBI:93130`; KEGG `D06187`; `DTXSID90219063` | NADA `#141-188` (equine paste 15% w/w) |
| InChIKey | `OCINXEZVIIVXFU-UHFFFAOYSA-N` | `VBUNOIXRZNJNAD-UHFFFAOYSA-N` |
| Formula / MW | `C18H14F3N3O4S` / **`425.39 Da`** | `C18H14F3N3O6S` / **`457.39 Da`** |
| ALogP / TPSA (Å²) | `2.94` / `86.09` | `1.62` / `120.23` |
| HBD / HBA / RotB / Ro5 | `1` / `7` / `4` / `0 violations` (QED `0.65`) | `1` / `8` / `4` / `0 violations` (QED `0.64`) |
| Aqueous Solubility | **`0.41 ug/mL`** (`0.96 uM`) at 25 °C (`PMID:29289823`) | Very low; Na salt improves oral `%F` (`PMID:21679197`) |

---

## 3. Clinical & Translational Pharmacokinetic Parameter Table

> **Note:** No peer-reviewed human oral dose, `%F`, `Cmax`, `AUC`, or `fu` exists for toltrazuril. All quantitative PK values below derive from regulatory FDA NADA `#141-188` and peer-reviewed mammalian veterinary studies, alongside qualitative human `ACD855` disposition.

| PK Parameter | Human Status (Toltrazuril / `ACD855`) | Preclinical / Veterinary Reference Data | Key Source(s) |
| :--- | :--- | :--- | :--- |
| **Standard Oral Dose** | **None (not approved in humans).** Explicit `"Not for use in humans"` warning. | Toltrazuril: `15–20 mg/kg` PO single dose (cattle/pigs/lambs); `Toltramax 5%`: `50 mg/5 lb` (`~22 mg/kg`) q24h × 3–5 d. Ponazuril (`Marquis®`): `15 mg/kg` PO load, then `5 mg/kg` PO q24h × 27 d (horses). | FDA NADA `#141-188`; DailyMed `7f4ee73f-3ba4-4a0f-b713-bdedf71632b4`; `PMID:20332592` |
| **Oral Bioavailability (`%F`)** | **Not reported in humans.** | Ponazuril (piglets, 20 mg/kg PO vs IV): **`%F = 81%`** (NLME). Ponazuril Na salt (horse PO vs IV DMSO): **`~56%`** fasted / **`~52%`** fed; water suspension is `46%` relative to Na salt (~`26%` abs.). Solubility-limited for toltrazuril; HP-beta-CD complex raises rabbit `AUC0-inf` `2.29×` (`514.0 -> 1,176.9 mg·h/L`). | `PMID:36570513`; `PMID:21679197`; `PMID:29593381` |
| **Food / Lipid Effect** | **Unknown in humans.** | High-fat/lipid co-administration **increases** absorption: horses given ponazuril `5 mg/kg/d` + 2 oz corn oil had **`+37.8%`** SS serum (`4.5 -> 6.2 mg/L`, `P=0.004`) and **`+31.5%`** CSF (`0.162 -> 0.213 mg/L`, `P=0.03`). Na salt shows minimal feed attenuation (`56% -> 52%`). | `PMID:32301131`; `PMID:21679197` |
| **Metabolism (CYP / UGT)** | **No human CYP/UGT phenotyping published.** | Sequential hepatic S-oxidation of aryl-`SCF3`: **toltrazuril -> toltrazuril sulfoxide (short-lived) -> toltrazuril sulfone (ponazuril, terminal/stable)**. In rats, **CYP1A** induction (3-methylcholanthrene) alters enantioselective S-oxidation and decreases sulfoxide `AUC`. No Phase II/UGT conjugation reported; ponazuril resists further sulfur oxidation (`PMID:34440640`). | `PMID:8068496`; `PMID:20332592`; `PMID:34440640` |
| **Plasma Protein Binding (`fu`)** | **Not publicly measured/disclosed** (no equilibrium dialysis value retrieved). | Not reported in FDA NADA `#141-188` or EuropePMC abstracts. **Proxy inference:** equine steady-state CSF/serum ratio = **`0.034–0.038` (~`3.6%`)**; assuming passive BBB equilibrium (`Kp,uu,CSF <= 1`), `fu` is likely low (`~0.01–0.05`; **working proxy `fu = 0.036`** used for sensitivity math, flagged as unverified estimate). | Derived from FDA NADA `#141-188`; `PMID:19746666`; `PMID:32301131` |
| **Total `Cmax` (Plasma/Serum)** | **Not reported in humans.** | **Toltrazuril PO:** pig `10 mg/kg` = `4.24 ug/mL` (**`9.97 uM`**); pig `20 mg/kg` = `8.18 ug/mL` (**`19.2 uM`**); rabbit `10 mg/kg` = `8.02 ug/mL` (**`18.9 uM`**; HP-beta-CD `19.92 ug/mL` / `46.8 uM`). **Ponazuril PO:** piglet `5 mg/kg` = `5.83 ug/mL` (**`12.7 uM`**); cattle `5 mg/kg` = `4.82 ug/mL` (**`10.5 uM`**); goat `10 mg/kg` = `9.0 ug/mL` (**`19.7 uM`**); llama `20 mg/kg` = `23.6 mg/L` (**`51.6 uM`**); horse SS `5 mg/kg/d` = `4.33–5.59 mg/L` (**`9.47–12.2 uM`**; `+corn oil`: `6.2 mg/L` / **`13.6 uM`**); cat `50 mg/kg` = `7.49 ug/mL` (**`16.4 uM`**). | `PMID:20332592`; `PMID:29593381`; `PMID:24731142`; `PMID:19646093`; `PMID:26542450`; `PMID:21962282`; `PMID:32301131`; `PMID:35307837`; NADA `#141-188` |
| **Unbound `Cmax,u` (Est.)** | **Unknown;** see proxy math below. | At proxy **`fu = 0.036`**: pig `10–20 mg/kg` toltrazuril **`359–692 nM`** (`0.36–0.69 uM`); horse SS ponazuril **`440 nM`** (`0.44 uM`); horse `+oil` **`488 nM`** (`0.49 uM`). Directly measured **equine CSF `Cmax`** = **`354–466 nM`**. | Calculated (Section 4) |
| **`AUC` & `Tmax`** | **Not reported in humans.** | Toltrazuril rabbit `10 mg/kg`: `Tmax 24 h`, `AUC0-inf = 514.0 mg·h/L` (`1,208 uM·h`). Pig `10/20 mg/kg`: `Tmax 15/12 h`. Ponazuril piglet `5 mg/kg`: `Tmax 42 h`, `AUC = 1,383.4 ug·h/mL` (`3,025 uM·h`). Horse SS: `Tmax 18.2 d` serum / `15.4 d` CSF. Llama `20 mg/kg`: `AUC = 7,516 h·mg/L` (`16,432 uM·h`). | `PMID:29593381`; `PMID:20332592`; `PMID:24731142`; `PMID:21962282`; NADA `#141-188` |
| **Elimination `t1/2`, `Vd`, & Excretion** | **`ACD855` (ponazuril): "too long half-life in humans"** (halted in Phase 1; numeric value undisclosed). Compare redesign `ACD856` `t1/2 ~20 h`. | **Parent toltrazuril (pig):** `48.7–68.9 h`. **Sulfone (ponazuril):** pig `231–245 h` (**~10 d** after toltrazuril PO) or `135.3 h` (ponazuril PO); horse `4.3–4.5 d`; cattle `~58 h`; goat `129 h`; llama `135.5 h`. **Nonlinear MM clearance** (piglets): `Km = 10.8 ug/mL`, `Vm = 0.083 mg/kg/h`, `Vd = 735 mL/kg`. **86.42% fecal vs 0.31% urinary** excretion over `0–1,020 h` (~42.5 d). | `PMID:38353689`; `PMID:20332592`; `PMID:36570513`; `PMID:24731142`; `PMID:19646093`; `PMID:26542450`; `PMID:21962282` |
| **BBB / Tissue Distribution** | **Unknown in humans.** | **Equine CSF/serum = `3.4–3.8%`** (`0.21/5.59`, `0.162/4.33`, `0.162/4.5`, `0.213/6.2 mg/L`). High tissue persistence: piglet kidney WDI **`176 d` (MRL) / `270 d` (LOD)**; muscle `90 d`, fat `81 d`, liver `72 d` (`PMID:40441282`). Jejunal accumulation (`PMID:34577103`); egg yolk sulfone **`5,567 ug/kg`** (`70 d` to zero, `PMID:34020367`); ewe placental transfer **`68%`** newborn/dam plasma (`PMID:32067240`). | NADA `#141-188`; `PMID:32301131`; `PMID:19746666`; `PMID:40441282`; `PMID:34577103`; `PMID:34020367`; `PMID:32067240` |

*(IM `Forceris®` note: `PMID:38898550` confirms IM toltrazuril 20 mg/kg raises piglet parent `AUC +40%` and ponazuril `Cmax +39%` / `AUC +34%` vs oral `Baycox®`.)*

---

## 4. Free-Concentration Arithmetic & NLRP3 Engagement Matrix

Using exact molar conversions (`C [uM] = C [ug/mL] × 1,000 / MW`) and `Cmax,u = Cmax,total × fu`:
- **Toltrazuril (`MW = 425.39`):** pig `10 mg/kg` = `4.24 × 1,000 / 425.39 = 9.967 uM`; pig `20 mg/kg` = `8.18 × 1,000 / 425.39 = 19.229 uM`; rabbit `10 mg/kg` = `8.02 × 1,000 / 425.39 = 18.853 uM`.
- **Ponazuril (`MW = 457.39`):** horse SS (NADA `#141-188`) = `5.59 × 1,000 / 457.39 = 12.222 uM`; horse SS `+oil` = `6.20 × 1,000 / 457.39 = 13.555 uM`; horse CSF (NADA `#141-188`) = `0.210 × 1,000 / 457.39 = 0.459 uM (459 nM)`.

| Scenario (Regimen / Matrix) | `Cmax,total` | `fu` (Status) | `Cmax,u = Cmax × fu` | `Cmax,u / 100 nM` | `Cmax,u / 1 uM` | `Cmax,u / 10 uM` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Toltrazuril, pig 10 mg/kg PO | `9.97 uM` | `0.010` (sens.) | **`99.7 nM`** (`0.100 uM`) | `1.00×` | `0.10×` | `0.010×` |
| Toltrazuril, pig 10 mg/kg PO | `9.97 uM` | **`0.036`** (CSF proxy) | **`358.8 nM`** (`0.359 uM`) | **`3.59×`** | `0.36×` | `0.036×` |
| Toltrazuril, pig 20 mg/kg PO | `19.23 uM` | **`0.036`** (CSF proxy) | **`692.3 nM`** (`0.692 uM`) | **`6.92×`** | `0.69×` | `0.069×` |
| Toltrazuril, pig 20 mg/kg PO | `19.23 uM` | `0.100` (sens.) | **`1,922.9 nM`** (`1.923 uM`) | `19.2×` | `1.92×` | `0.192×` |
| Toltrazuril, rabbit 10 mg/kg PO | `18.85 uM` | **`0.036`** (CSF proxy) | **`678.7 nM`** (`0.679 uM`) | **`6.79×`** | `0.68×` | `0.068×` |
| Ponazuril, horse 5 mg/kg/d SS | `12.22 uM` | **`0.036`** (CSF proxy) | **`440.0 nM`** (`0.440 uM`) | **`4.40×`** | `0.44×` | `0.044×` |
| Ponazuril, horse **CSF** (NADA) | `0.459 uM` | `~1.0` (measured CSF) | **`459.1 nM`** (`0.459 uM`) | **`4.59×`** | `0.46×` | `0.046×` |
| Ponazuril, horse **CSF** `+oil` | `0.466 uM` | `~1.0` (measured CSF) | **`465.7 nM`** (`0.466 uM`) | **`4.66×`** | `0.47×` | `0.047×` |

**Interpretation:** Unlike exposure-starved repurposing hits, veterinary oral dosing **does** reach high total micromolar concentrations (`10–20 uM`) and free/CSF exposures of `~350–690 nM`. Thus, if human dosing ever replicated veterinary exposure, it would cover a `100 nM` target (`3.6–6.9×`), fall sub-threshold at `1 uM` (`0.36–0.69×`), and fail at `10 uM` (`0.04–0.07×`). **The barrier is safety and human elimination kinetics, not low absorption.**

---

## 5. ClinicalTrials.gov & Human Translational Audit

- **`NCT03383523` (Pre-fetched match — FALSE POSITIVE):** Title: *Relative Bioavailability Study of Emodepside IR-tablets and Solution* (Phase 1, Completed, DNDi, Filariasis). Toltrazuril is **NOT administered**; it appears solely in `otherNames` referencing the veterinary combo `Procox® (in combination with toltrazuril) FOR VETERINARY USE`.
- **Exact CT.gov intervention searches:** `toltrazuril sulfone` = **0**, `BAY VI 9142` = **0**, `ACD855` = **0**. Hits returned by free-text `ponazuril` (e.g., `NCT05797870`, `NCT00271232`) are false-positive brand/device collisions (`Marquis` ICD models, etc.).
- **Adjacent triazinetrione lineage (AlzeCure Pharma):** Following termination of **`ACD855` (ponazuril)** for **prohibitively long human `t1/2`** (`PMID:38353689`), the redesigned analog **`ACD856`** completed 3 Phase 0/1 trials in **Alzheimer disease / cognition disorder**: **`NCT05783830`** (Early Phase 1 microdose), **`NCT05077631`** (Phase 1 SAD, `1–150 mg`), and **`NCT05077501`** (Phase 1 MAD, `10/30/90 mg` q24h × 7 d; CSF-penetrant, `t1/2 ~19–20 h`, `PMID:39204102`).
- **Aging / longevity / NLRP3 trials of toltrazuril or ponazuril:** **Zero.**

---

## 6. Safety Disqualifiers, Polypharmacology & Target Reality Check

1. **Disqualifying Human Elimination Kinetics (`ACD855` precedent):** Conversion of toltrazuril to ponazuril yields an exceptionally stable sulfone exhibiting saturable Michaelis-Menten clearance (`Km = 10.8 ug/mL`, `PMID:36570513`), fecal-dominant slow excretion (`86.4%` over 42.5 d), extreme organ persistence (`176–270 d` kidney WDI, `PMID:40441282`), and confirmed **excessive human `t1/2`** precluding clinical progression (`PMID:38353689`). For chronic geroprotection, irreversible accumulation severely amplifies toxicity and washout risk.
2. **Mammalian Mitochondrial Toxicity (Critical Red Flag):** In isolated rat liver mitochondria, **10 uM toltrazuril completely inhibited DHODH-dependent oxygen consumption and caused ~75% inhibition of NADH oxidation (Complex I)** (`PMID:9776318`, *Biochem Pharmacol* 1998) — directly overlapping veterinary total plasma `Cmax` (`9.97–19.2 uM`; horse SS ponazuril / `10 uM` = `1.22×`). Chronic mitochondrial Complex I/DHODH blockade poses high risk of lactic acidosis, hepatotoxicity, myelosuppression, and false-positive NLRP3 suppression in vitro.
3. **Reproductive, Endocrine & Tissue Safety Signals:** FDA NADA `#141-188` (`PMID:19746665`) documented **moderate uterine epithelial edema in 3/4 mares** dosed at `30 mg/kg/d` (6× clinical) for 28–56 days. Subchronic hepatotoxic and reproductive hazards of toltrazuril sulfone motivate strict food-residue surveillance (`PMID:41666411`). Toltrazuril crosses the ovine placenta (`68%` newborn/dam plasma, `PMID:32067240`), with in silico human placental transfer concerns (`PMID:42450187`) and elevated IL-6/MIF cytokine release in *T. gondii*-infected human BeWo trophoblasts (`PMID:28798905`). OpenFDA Animal & Veterinary reports list `11` toltrazuril and `490` ponazuril events (note: confounded by severe underlying disease/compounding).
4. **Off-Target Neurotrophin Polypharmacology:** Ponazuril (`ACD855`) is a verified **TrkA/TrkB positive allosteric modulator** (`EC50 = 1.9 / 3.2 uM`, `PMID:34440640`), adding unintended RTK signaling liability if repurposed purely as an NLRP3 inhibitor.
5. **NLRP3 Target Validation Gap:** Zero bioactivity records exist for toltrazuril (`CHEMBL2104931`: 13 assays — *T. gondii* `IC50 = 940 nM`, SARS-CoV-2 `>20 uM`, HDAC6/SAMHD1 inactive) or ponazuril (`CHEMBL2104856`: *T. gondii* `IC50 = 6.0 nM`, TDP1 `16.8–26.6 uM`) against human **NLRP3 (`CHEMBL1741208`)**, and zero EuropePMC papers demonstrate direct NLRP3 inflammasome inhibition. Docking (`-9.482 kcal/mol`) reflects a lipophilic triazinetrione-aryl-`SCF3` fit without empirical confirmation.

---

## 7. Final Verdict & Translational Recommendation

**Verdict: `PK_SAFETY_BLOCK`.** Do **not** advance toltrazuril (`BROAD_04422`) toward human chronic NLRP3 dosing. It is an unapproved veterinary drug whose active sulfone metabolite (`ponazuril`/`ACD855`) already failed human development due to an excessive half-life, and whose parent scaffold exhibits mammalian mitochondrial DHODH/Complex I toxicity (`10 uM`) alongside uterine edema and transplacental exposure signals. Any future scaffold exploration on the triazinetrione core would require: (i) experimental human NLRP3/ASC/IL-1beta biochemical & cellular confirmation **counter-screened for Complex I/DHODH cytotoxicity and TrkA/TrkB PAM activity**, and (ii) **medicinal-chemistry redesign** analogous to `ACD856` to achieve a drug-like human `t1/2` (`~15–24 h`) and full IND-enabling safety package.

## 8. Verified References

- **ChEMBL / UniProt:** `CHEMBL2104931`, `CHEMBL2104856`, `CHEMBL1741208`, `Q96P20` (`NLRP3_HUMAN`), `CHEMBL5230160`, `CHEMBL4651402`, `CHEMBL4808148`, `CHEMBL5483193`, `CHEMBL1201862`.
- **Regulatory:** FDA NADA `#141-188` (`Marquis®`, DailyMed `888b1dde-fc9b-4022-b24b-7162da32e4e2`); DailyMed `Toltramax 5%` (`7f4ee73f-3ba4-4a0f-b713-bdedf71632b4`); OpenFDA NDC `38779-1843`, `60592-239`.
- **ClinicalTrials.gov:** `NCT03383523` (false positive, emodepside); `NCT05077631`, `NCT05783830`, `NCT05077501` (`ACD856`).
- **Literature:** `PMID:38353689` (`10.1007/s00228-024-03645-1`); `PMID:34440640` (`10.3390/cells10081871`); `PMID:39204102` (`10.3390/ph17080997`); `PMID:9776318` (`10.1016/s0006-2952(98)00131-2`); `PMID:8068496` (`10.1002/chir.530060503`); `PMID:20332592` (`10.1292/jvms.09-0524`); `PMID:36570513` (`10.3389/fvets.2022.1054417`); `PMID:24731142` (`10.1111/jvp.12126`); `PMID:38898550` (`10.1111/jvp.13464`); `PMID:34577103` (`10.3390/molecules26185633`); `PMID:29593381` (`10.2147/dddt.s157611`); `PMID:29289823` (`10.1016/j.colsurfb.2017.12.018`); `PMID:32301131` (`10.1111/jvim.15765`); `PMID:19746666`; `PMID:19746665`; `PMID:21679197` (`10.1111/j.1365-2885.2011.01315.x`); `PMID:19646093` (`10.1111/j.1365-2885.2008.01039.x`); `PMID:26542450` (`10.1111/jvp.12273`); `PMID:35307837` (`10.1111/jvp.13047`); `PMID:21962282` (`10.2460/ajvr.72.10.1386`); `PMID:32067240` (`10.1111/jvp.12845`); `PMID:40441282` (`10.1016/j.yrtph.2025.105860`); `PMID:34020367` (`10.1016/j.foodchem.2021.130054`); `PMID:41666411` (`10.1039/d5ay01781e`); `PMID:42450187` (`10.3390/ijms27135921`); `PMID:28798905` (`10.3389/fcimb.2017.00340`).