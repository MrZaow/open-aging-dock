# Tier 1 Primary Audit: SB-705498 (`BROAD_03933`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Verdict & Key Finding

- **Audit Verdict:** **`REJECTED_CLINICAL_SAFETY`** *(direct systemic clinical repurposing)*
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for chronic daily or intermittent systemic geroprotective dosing)
- **Bottom Line:** Although SB-705498 (`CHEMBL207433`, `(3R)`-enantiomer) represents a **genuinely novel computational hypothesis** against ROCK2 (`0` PubMed hits, `0` ChEMBL/PubChem ROCK2 or ROCK1 records, `max_tanimoto = 0.2289`), **direct systemic repurposing is blocked by its potent, polymodal, CNS-penetrant TRPV1 antagonism** (`hTRPV1 IC50 = 3.0–9.24 nM`; heat `50 °C IC50 = 6 nM`; proton/pH-gating blockade; rat brain:plasma ratio `BPR = 0.5`). First-generation polymodal TRPV1 antagonists—explicitly including SB-705498—were **halted in clinical development** due to **on-target hyperthermia and impaired noxious-heat detection (thermal burn risk)** (`PMID:41722000`, `PMID:43193828`). In humans, single oral `400 mg` already elevated non-sensitized heat pain threshold by **`+1.3 °C`** (`P = 0.019`, `PMID:17659837`), and `NCT00281684` showed dose-ordered **pyrexia** (`0/37` placebo vs. `1/36` at `400 mg` vs. `2/34` [`5.9%`] at `1000 mg`). Even if the unvalidated ROCK2 docking pose (`Kd,calc = 60.8 nM` at `298 K` / `115.6 nM` at `310 K`) were experimentally confirmed, **selectivity would be inverted ~6–39× in favor of TRPV1**, leaving zero therapeutic window for systemic ROCK2 engagement. Additional flags include **gut-wall CYP3A4 DDI risk** (`[I]gut/IC50 ≈ 98`), missing human oral PK (`Cmax`, `%F`, `t1/2`, `fu,p`), missing experimental `hERG IC50`, and lack of chronic (>14 d) systemic human safety data.

---

## 2. Compound Identity, Regulatory & Commercial Access

> **Stereochemistry Hygiene Flag:** `BROAD_03933` matches **`CHEMBL207433`**, the active **`(3R)`-enantiomer** (`SB-705498`). Do **not** conflate with the `(3S)`-enantiomer **`CHEMBL2380430`** (`InChIKey: JYILLRHXRVTRSH-LBPRGKRZSA-N`), which is `~13–40×` weaker on human TRPV1 (`IC50 = 120 nM`, `CHEMBL2380273`).

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| **Name / Synonym** | SB-705498 / GSK705498 | ChEMBL `CHEMBL207433` |
| **IUPAC Name** | 1-(2-bromophenyl)-3-[(3R)-1-[5-(trifluoromethyl)-2-pyridinyl]pyrrolidin-3-yl]urea | PubChem CID `9910486` |
| **Canonical SMILES** | `O=C(Nc1ccccc1Br)N[C@@H]1CCN(c2ccc(C(F)(F)F)cn2)C1` | Task / `CHEMBL207433` |
| **InChIKey** | `JYILLRHXRVTRSH-GFCCVEGCSA-N` | PubChem / ChEMBL |
| **CAS RN** | **`501951-42-4`** | PubChem CID `9910486` |
| **FDA GSRS UNII / DTXSID** | `T74V9O0Y2W` / `DTXSID20198236` | PubChem synonyms |
| **Formula / MW** | `C17H16BrF3N4O` / **`429.24 Da`** (`1 ng/mL = 2.330 nM`) | ChEMBL `CHEMBL207433` |
| **Physchem (Lipinski)** | `ALogP = 4.26`; `XLogP = 3.8`; `LogP(pH 6.5) = 3.98`; `TPSA = 57.26 Å²`; `HBD = 2`; `HBA = 3` (ChEMBL) / `6` (PubChem w/ 3×F); `RotB = 3`; `HA = 26`; `Ro5 = 0`; `QED = 0.77` | ChEMBL / `CHEMBL5385859` |
| **Aqueous Solubility** | `400 µg/mL` (`931.9 µM`) in simulated gastric fluid (SGF) | `CHEMBL1147814` (`PMID:16580202`) |
| **Clinical / Regulatory** | **Max Phase 2** (GlaxoSmithKline); **Not FDA-approved** (exact Drugs@FDA `"SB-705498"` = 404); `black_box_warning = 0`; `withdrawn_flag = False` | ChEMBL / CT.gov / OpenFDA |
| **Lab / OTC / Generic** | **Research chemical only** (no OTC, no generic Rx). Readily sold by chemical vendors (`133` PubChem xref sources; e.g., MedChemExpress `HY-10633`, `CS-0757`, `MFCD13152399`, `AC-32677`, MolPort, AK Scientific) | PubChem CID `9910486` |

*Note on OpenFDA:* An unquoted Drugs@FDA query returns a false-positive token match (`NDA217347`, sofpironium bromide); exact phrase query confirms SB-705498 has zero FDA approvals.

---

## 3. PubMed/EuropePMC Novelty & Docking/SAR Assessment (ROCK2, `CHEMBL2973`)

### Literature & Database Novelty
- **PubMed Exact Counts:** `"SB-705498"[All Fields]` = `40` papers; combined with `(ROCK2 OR "ROCK-2" OR ROCK1 OR "Rho kinase" OR "Rho-associated")` = **`0`**; with `(aging OR senescence OR longevity OR lifespan)` = **`0`**; with `fibrosis` = **`0`**.
- **ChEMBL & PubChem:** `0` experimental records for `CHEMBL207433` on **ROCK2 (`CHEMBL2973`)** or **ROCK1 (`CHEMBL3231`)**. Across `229` ChEMBL structural neighbors (`Tanimoto ≥ 0.40`), **`0`** have measured ROCK2 activity. Mentions in `PMC10949864` and `PMC7999963` are unrelated review listings of TRPV1 ligands.
- **Conclusion:** High target-level **novelty** — no prior publication or bioassay links SB-705498 or its `(3R)`-pyrrolidinyl urea series to ROCK2.

### Structural & Docking Audit (`UniProt O75116`, human ROCK2, 1,388 aa)
- **Binding-Site Verification:** All 10 reported contact residues map cleanly to `O75116` kinase domain (`92–354`): **P-loop / ATP-binding segment** (`ILE98`, `GLY99`, `ARG100`, `GLY101`, `ALA102`; UniProt `98–106`), **catalytic-cleft/β3** (`ALA119`, **`LYS121`** [UniProt ATP-binding `121`]), **hinge-proximal region** (`GLU170`), **hydrophobic floor** (`LEU221`), and **DFG-motif aspartate** (`ASP232`).
- **Energetics (`ΔG = RT ln Kd`):**
  - `consensus = -9.845 kcal/mol` → `Kd = 60.8 nM` (`298.15 K`) / `115.6 nM` (`310.15 K`)
  - `conf1 = -10.023 kcal/mol` → `Kd = 45.0 nM` (`298 K`) / `86.6 nM` (`310 K`)
  - `conf2 = -9.666 kcal/mol` → `Kd = 82.2 nM` (`298 K`) / `154.5 nM` (`310 K`)
  - Ligand Efficiency: `LE = 0.379 kcal/mol/HA` (`HA = 26`); implied `LLE = 2.96` (`pKd,calc 7.22 - ALogP 4.26`).
- **Medicinal Chemistry Skepticism (High False-Positive Risk):**
  - **Only 2 polar contacts** among 15 total contacts, with **no MD validation (`md_verdict: null`)**.
  - **Atypical kinase hinge motif:** The `2-(pyrrolidin-1-yl)-5-(trifluoromethyl)pyridine` moiety carries a tertiary aniline-like nitrogen (no hinge-binding NH donor), leaving the diaryl/alkyl urea (`2-bromophenyl-NH-CO-NH-`) as the sole H-bond donor pair. Achieving ~60 nM ROCK2 affinity with only 2 polar contacts and a neutral lipophilic urea (`ALogP = 4.26`) warrants experimental skepticism pending direct enzymatic testing.
- **Benchmark Approved/Clinical ROCK2 Inhibitors (ChEMBL `CHEMBL2973`):** `Fasudil` (`CHEMBL541388`, Ph2, `IC50 = 508.8 nM`), `Ripasudil` (`CHEMBL3426621`, Ph3, `IC50 = 3.8–197 nM`), `Netarsudil` (`CHEMBL4594250`, Ph4, `Ki = 1.0–4.2 nM`, `IC50 = 11.2 nM`), `Belumosudil` (`CHEMBL4802130`, Ph4). SB-705498 (`max_tanimoto = 0.2289`) is structurally orthogonal to all classic isoquinoline/indazole/aminopyrimidine ROCK2 scaffolds.

---

## 4. Primary & Off-Target Pharmacology Matrix

| Target / Assay | Species | Potency / Readout | Selectivity vs. TRPV1 (`3–9.24 nM`) | Source |
| :--- | :--- | :--- | :--- | :--- |
| **TRPV1** (`CHEMBL4794`) — capsaicin patch clamp | Human | **`IC50 = 3.0 nM`** (`pChEMBL 8.52`); `102%` inh. at `1 µM` | `1×` (primary) | `PMID:17392405`, `CHEMBL5518160` |
| **TRPV1** — noxious heat (`50 °C`) patch clamp | Human | **`IC50 = 6.0 nM`**; `97%` block at `1 µM` | **`2×` (polymodal!)** | `PMID:17392405`, `CHEMBL1147814` |
| **TRPV1** — acid (`pH 5.3`) | Human | `104%` block at `1 µM`; `98%` at `10 µM` (CHO) | **Polymodal** | `CHEMBL1147814`, `CHEMBL5154788` |
| **TRPV1** — capsaicin FLIPR (`pKi` / `IC50`) | Human | **`pKi = 7.6`** (`Ki = 25.1 nM`); CHO **`IC50 = 9.24 nM`** | `1–8×` | `PMID:17392405`, `PMID:35263708` |
| **TRPV1** — `[³H]RTX` radioligand displacement | Human | `IC50 = 100 nM` (`pChEMBL 7.00`) | `~11–33×` | `PMID:29887511` (`CHEMBL4118266`) |
| **TRPV1** (`CHEMBL5102` / `CHEMBL5132`) | Rat / GP | Rat `pKb = 7.5` (`31.6 nM`), pH `IC50 = 6 nM`; GP `pKb = 7.3` (`50.1 nM`) | `~2–17×` | `CHEMBL1147814`, `CHEMBL5518160` |
| **ROCK2** (`CHEMBL2973`) / **ROCK1** (`CHEMBL3231`) | Human | **Not tested** (docking-implied `Kd = 60.8–115.6 nM`) | *Inverted `~6–39×` vs TRPV1* | ChEMBL / Task |
| **TRPM8** (`CHEMBL1075319`) | Human | `IC50 = 1,600 nM` (`pChEMBL 5.80`) | `173–533×` | `PMID:35263708` (`AID 1904734`) |
| **CYP3A4** (luciferase qHTS) | Human | **`IC50 = 9.52 µM`** (Active) | `~1,030–3,170×` | PubChem `AID 1645841` |
| **CYP3A7** (luciferase qHTS) | Human | **`IC50 = 11.99 µM`** (Active) | `~1,300–4,000×` | PubChem `AID 1963596` |
| **CYP2D6** (luciferase qHTS) | Human | **`IC50 = 15.09 µM`** (Active) | `~1,630–5,030×` | PubChem `AID 1645840` |
| **CYP2C9** (luciferase qHTS) | Human | **`IC50 = 23.92 µM`** (Active) | `~2,590–7,970×` | PubChem `AID 1645842` |
| **ITPK1** (kinase ADP-Glo) | Human | Inactive | — | PubChem `AID 2202727` |
| **HDAC6** / **SARS-CoV-2 3CLpro** | Hu / Viral | `-7.8%` to `-5.9%` / `2.6%` at `20 µM` (inactive) | — | `CHEMBL4808148`, `CHEMBL4495564` |
| **DNA Glycosylases** (10-enzyme EUbOPEN panel) | Human | Single-conc: MBD4 `41.7%`, MPG `35.3%`, TDG `27.5%`, MUTYH `26.9%`, others `<15%` | Weak/unconfirmed | `CHEMBL5665443` |
| **P-gp** (KB-3-1 / KB-8-5-11 qHTS) | Human | Inconclusive (`33.2 µM` in KB-8-5-11) | — | PubChem `AID 1346986/1346987` |
| **Multiple Myeloma / MV4-11 viability qHTS** | Human | Active **`IC50 = 14.8–23.5 µM`** (9 myeloma lines; MV4-11 `14.8 / 23.5 µM`) | `~1,600–7,800×` | `AID 1918962–1919874`, `1963823/4` |
| **General Cytotoxicity** (`qHTS`, SARS-CoV-2, GF-AFC) | Human | Inactive (`EUbOPEN` HEK293T/U2OS/fibroblast multiplex `99.8–100%` normal in key readouts) | — | `AID 1296008`, `1645845`, `1671193`; `CHEMBL5303304` |

*(No verified experimental **hERG/Kv11.1 `IC50`** or kinome selectivity panel exists in ChEMBL, PubChem, or open literature.)*

---

## 5. Oral Bioavailability, PK Profile & Free-Concentration (`Cmax,u`) Math

### Preclinical PK & Human PK Data Gaps
| Species / Route | Dose | `%F` | `CL` (`mL/min/kg`) | `Vdss` (`L/kg`) | `t1/2` (h) | Microsomal `CLint` (`mL/min/g`) | Source |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Rat** (PO/IV) | `3 mg/kg PO` | **`86%`** | `4.0` | `0.9` | `3.1` | `<0.5` (RLM) | `CHEMBL1147814` |
| **Dog** (PO/IV) | `3 mg/kg PO` | **`42%`** | `11.0` | `1.9` | `3.4` | `0.9` (DLM) | `CHEMBL1147814` |
| **Guinea Pig** (PO/IV) | `1 mg/kg PO` | **`39%`** | `34.0` | `3.6` | `2.6` | `4.2` (GPLM) | `CHEMBL1147814` |
| **Rat CNS Penetration** | `10 mg/kg IV` | — | — | — | — | **`BPR = 0.5`** (0.5 h post-dose) | `CHEMBL5154788` (`PMID:35263708`) |
| **Human (Intranasal)** | `0.5–12 mg` SD; `6/12 mg` BID × 14 d | N/R | N/R | N/R | Accumulates | Less-than-dose-proportional AUC/`Cmax`; `>80%` nasal RO | `PMID:23909699` (`PMC4004398`) |
| **Human (Topical 3%)** | Cream | — | — | — | — | Plasma `<0.5 ng/mL` LLOQ (`<1.16 nM`) | `PMID:25047038` (`PMC4105653`) |
| **Human (Oral)** | `400, 600, 1000 mg` | **Not disclosed** | **Not disclosed** | **Not disclosed** | **Not disclosed** | **First-pass UGT/SULT & `fu,p` not disclosed** | Chizh `PMID:17659837`; CT.gov |

- **Oral Absorption Assessment:** Good-to-high oral absorption in preclinical species (`39–86% F`), high SGF solubility (`400 µg/mL`), `TPSA = 57.3 Å²`, `0` Ro5 violations, and robust human PD target engagement at `400–600 mg PO` (`PMID:17659837`, `PMID:24666696`). **Special delivery (phytosome/liposomal/sublingual) is unnecessary for oral exposure**—the barrier is **safety/selectivity**, not bioavailability.
- **Unbound Plasma Exposure (`Cmax,u`) Sensitivity Bounds (Model-Based; *Human Values Undisclosed*):**
  Because human oral `Cmax`, `AUC`, and `fu,p` are not published, we bound `Cmax,u` assuming lipophilicity-consistent high plasma protein binding (`ALogP = 4.26` → illustrative `fu,p = 0.01–0.05`) across plausible single-dose `400 mg` (`5.71 mg/kg`, `932 µmol`) total `Cmax` values (`100–2,000 ng/mL` = `233–4,659 nM`):

| Assumed `Cmax,total` | `fu,p = 0.01` → `Cmax,u` | `fu,p = 0.05` → `Cmax,u` | `Cmax,u / TRPV1 IC50 (3 nM)` | `Cmax,u / TRPV1 Ki (25.1 nM)` | `Cmax,u / ROCK2 Kd,calc (60.8 nM)` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `100 ng/mL` (`233 nM`) | `2.3 nM` | `11.6 nM` | `0.8–3.9×` | `0.09–0.46×` | `0.04–0.19×` |
| `500 ng/mL` (`1,165 nM`) | `11.6 nM` | `58.2 nM` | `3.9–19.4×` | `0.46–2.32×` | `0.19–0.96×` |
| `1,000 ng/mL` (`2,330 nM`) | `23.3 nM` | `116.5 nM` | `7.8–38.8×` | `0.93–4.64×` | `0.39–1.93×` |
| `2,000 ng/mL` (`4,659 nM`) | `46.6 nM` | `233.0 nM` | `15.5–77.7×` | `1.85–9.27×` | `0.77–3.85×` |

  *Key Takeaway:* Notice that **at every single scenario where `Cmax,u / ROCK2 Kd,calc ≥ 1.0`, human TRPV1 is saturated (`Cmax,u / IC50 ≈ 20–78×`)**, explaining why clinical pharmacodynamic blockade (`+1.3 °C` heat pain threshold shift, capsaicin flare & cough-reflex shift) occurs readily at `400–600 mg PO` without any safe margin to pursue higher ROCK2 exposures.
- **Intestinal CYP3A4 DDI Calculation (`[I]gut / IC50`):**
  For `400–1,000 mg PO` (`932–2,330 µmol`), nominal `[I]gut = Dose / 250 mL` is `3,728–9,319 µM`, capped by SGF solubility (`400 µg/mL = 931.9 µM`). Thus **`[I]gut,eff / IC50(CYP3A4, 9.52 µM) = 97.9`** (FDA concern threshold `≥ 10`; CYP2D6 = `61.7`, CYP2C9 = `39.0`). Systemic unbound DDI ratio is small (`≤ 0.025`), but **enterocyte CYP3A4 inhibition during oral absorption is a real DDI flag** for polypharmacy older adults.

---

## 6. Clinical Trial Portfolio (All 10 GSK Studies, ClinicalTrials.gov)

| NCT ID | Phase | Route / Dose | `n` | Status | Key Efficacy / Safety Findings |
| :--- | :---: | :--- | :---: | :--- | :--- |
| **`NCT00281684`** | Ph2 | Oral `400` / `1000 mg` SD (dental pain) | `145` | COMPLETED | **Failed primary VAS**: `34.95` (`400 mg`), `38.84` (`1000 mg`) vs placebo `37.45` vs co-codamol `17.15`. **0 SAEs.** Pyrexia: `0/37` (PBO), `1/36` (`400 mg`), **`2/34` (`1000 mg`, `5.9%`)**, `0/38` (co-codamol). Feeling hot `2/34` (`1000 mg`) vs `2/37` (PBO); body temp change sensation `1/34` (`1000 mg`); **2nd-deg AV block `1/34`** (`1000 mg`) vs `1/38` (co-codamol) vs `0/37` (PBO). |
| **`NCT01476098`** | Ph2 | Oral `400` / `600 mg` SD (chronic cough*) | `21` | COMPLETED | `PMID:24666696`: capsaicin cough reflex improved `+1.3` doubling doses at 2 h (`P=0.0049`), **no reduction in 24-h spontaneous cough**. |
| **`NCT00731250`** | Ph1 | Oral `400 mg` SD (nasal capsaicin) | `45` | COMPLETED | No results posted. |
| **`NCT00269022`** | Ph2 | Oral (acute migraine) | `70` | COMPLETED | No results posted. |
| **`NCT00461682`** | Ph2 | Oral (rectal pain / IBS) | `1` | **TERMINATED** | Early termination (`whyStopped` blank). **1 SAE on placebo** (`iliac fossa pain`), `0/1` on SB-705498. |
| **`NCT00907933`** | Ph1 | IN `0.5–12 mg` SD; `6/12 mg` BID × 14 d | `44` | COMPLETED | `PMID:23909699`: well tolerated; PK accumulation at Day 14; `>80%` nasal RO. |
| **`NCT01439308`** | Ph2 | IN `12 mg` (NAR capsaicin) | `40` | COMPLETED | `PMID:23909699`: blunted capsaicin-induced nasal symptoms (2–4× potency shift). |
| **`NCT01424397`** | Ph2 | IN `12 mg` × 8 d (seasonal AR) | `70` | COMPLETED | `PMID:23735181`: **Failed primary TNSS** (`6.57` vs `6.53` PBO vs `3.65` FP). `0` SAEs; pyrexia `1/23` SB vs `0/68` PBO vs `1/69` FP. |
| **`NCT01424514`** | Ph2 | IN `12 mg` × 14 d (NAR CDA chamber) | `40` | COMPLETED | `PMID:24472402`: **Failed primary TSS** (diff `-0.12`, 95% CI `-0.60, 0.36`). `0` SAEs; AE rate `9/39` vs `8/38` PBO. |
| **`NCT01673529`** | Ph1 | Topical `1/3/5%` cream (pruritus) | `16` | COMPLETED | `PMID:25047038`: plasma `<0.5 ng/mL`; reduced capsaicin flare, **no clinical itch benefit**. |

*\*`NCT01476098` carries the metadata condition tag "Rhinitis" in CT.gov despite investigating refractory chronic cough.*

---

## 7. Translational Safety & Regimen Fit Table

| Safety Domain | Status / Evidence | Risk Level |
| :--- | :--- | :---: |
| **Thermoregulation / Hyperthermia** | Polymodal TRPV1 block (heat `6 nM`, pH `5.3`); class-effect hyperthermia halted SB-705498 & peers (`PMID:41722000`, `PMID:43193828`); rat `30 mg/kg PO` body-temp assay (`CHEMBL5154788`); human oral `NCT00281684` pyrexia `0%` → `2.8%` → **`5.9%`** (`0/400/1000 mg`). | **HIGH (Deal-breaker)** |
| **Noxious-Heat Sensation / Burn Risk** | Single oral `400 mg` elevated normal-skin heat pain threshold by **`+1.3 °C`** (`P=0.019`, `PMID:17659837`); chronic dosing creates accidental burn/scald hazard, especially in frail older adults. | **HIGH (Deal-breaker)** |
| **BBB / CNS Exposure** | Rat `BPR = 0.5` (`CHEMBL5154788`), giving direct access to central/hypothalamic thermoregulatory circuits. | **HIGH** |
| **Cardiac / hERG / QTc** | **No experimental `hERG IC50`**. Single `2nd-degree AV block` in `1000 mg` arm (`1/34`) matched active comparator co-codamol (`1/38`). | **UNKNOWN (Data gap)** |
| **DILI / Hepatotoxicity** | `0` SAEs / no transaminase signal in short-term trials (`1` bilirubin elevation was on co-codamol in `NCT00281684`); no >14 d systemic human exposure. | **LOW–UNKNOWN** |
| **CYP Inhibition / DDI** | Active `CYP3A4` (`9.52 µM`), `CYP3A7` (`11.99 µM`), `CYP2D6` (`15.09 µM`), `CYP2C9` (`23.92 µM`); gut-wall `[I]gut,eff/IC50(3A4) = 97.9`. | **MODERATE–HIGH (Oral)** |
| **Carcinogenicity / Genotox** | Skin tumor-promotion concern *not reproduced* for SB-705498 in HEKn/HaCaT or mice (`PMID:28815372`); no public Ames/micronucleus/2-yr bioassay. | **LOW–UNKNOWN** |
| **Cytotoxicity** | Inactive in general counterscreens (`AID 1296008`, `1645845`, `1671193`); hematologic cancer panel `IC50 = 14.8–23.5 µM` (likely lipophilic stress at high conc.). | **LOW** |
| **Reproductive / Chronic Tox** | No public reproductive/teratology or >14 d systemic human dataset. | **UNKNOWN** |
| **Regimen Verdict** | **`REJECTED_CLINICAL_SAFETY`** for direct systemic repurposing (chronic daily OR intermittent pulse). | **REJECT** |

**MedChem Salvage Note (Non-Repurposing):** SB-705498 itself must **not** be advanced for human ROCK2/aging repurposing. Strictly as a *target-discovery check* on an orthogonal scaffold (`Tanimoto = 0.229`), a single low-cost biochemical `ROCK2`/`ROCK1` enzyme assay (`1–10 µM`) could test whether docking reflects true binding; only a **subsequent TRPV1-sparing, peripherally restricted/non-polymodal analog** would warrant optimization (low prior probability given the weak hinge-binding motif).

---

## 8. Verified Reference Identifiers

- **PubMed:** `PMID:16580202`, `PMID:17392405`, `PMID:17659837`, `PMID:19150372`, `PMID:19481638`, `PMID:23735181`, `PMID:23909699` (`PMC4004398`), `PMID:24472402`, `PMID:24666696`, `PMID:25047038` (`PMC4105653`), `PMID:28650204`, `PMID:28815372`, `PMID:29887511`, `PMID:34526696`, `PMID:35263708`, `PMID:37713804`, `PMID:41722000` (`PMC12989024`), `PMID:43193828`
- **ChEMBL / UniProt:** `CHEMBL207433`, `CHEMBL2380430`, `CHEMBL2973` (ROCK2 / `O75116`), `CHEMBL3231` (ROCK1), `CHEMBL4794` (hTRPV1), `CHEMBL1075319` (hTRPM8), `CHEMBL1147814`, `CHEMBL5154788`, `CHEMBL5385859`, `CHEMBL5518160`, `CHEMBL5665443`
- **PubChem:** CID `9910486`, CAS `501951-42-4`, UNII `T74V9O0Y2W`, `AID 1645840`, `AID 1645841`, `AID 1645842`, `AID 1963596`, `AID 1904734`, `AID 1918962`–`1919874`, `AID 1963823`, `AID 1963824`, `AID 1296008`, `AID 2202727`
- **ClinicalTrials.gov:** `NCT00269022`, `NCT00281684`, `NCT00461682`, `NCT00731250`, `NCT00907933`, `NCT01424397`, `NCT01424514`, `NCT01439308`, `NCT01476098`, `NCT01673529`