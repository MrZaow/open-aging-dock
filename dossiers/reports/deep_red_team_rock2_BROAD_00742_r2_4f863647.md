<!-- task_key=deep_red_team:rock2_BROAD_00742:r2 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 6 Deep Red-Team Review: BMS-626529 (Temsavir) on ROCK2 (`CHEMBL2973`)

**Candidate:** `rock2_BROAD_00742` | **Compound:** BMS-626529 (Temsavir, `CHEMBL3301620`, CID `11317439`) | **Docking / MD:** `-10.004 kcal/mol` (`STABLE_BINDER`)
**Verdict:** `PATENT_BLOCK` (Active composition-of-matter & formulation patents through July 2029; secondary PK/delivery and QTc/elderly safety downgrade risks)

---

## 1. Patent / Freedom-to-Operate (FTO) & PubMed Novelty
- **FTO Status (`PATENT_BLOCK`):** BMS-626529 (temsavir) is the active moiety of **fostemsavir tromethamine** (BMS-663068, brand name **Rukobia**), approved by the US FDA on **July 2, 2020** for multidrug-resistant HIV-1. Core compound and formulation patents—including **US Patent No. 7,745,625** and **US Patent No. 8,168,615**—remain active. Although the 4-year NCE challenge window opened July 2, 2024, patent protection blocks US generic entry until an estimated **July 2029**. Commercial repurposing or formulation of BMS-626529 or fostemsavir lacks FTO without licensing.
- **PubMed Novelty (`ROCK2`):** Pre-fetched PubMed novelty queries returned `0` hits (`[]`), and web literature searches confirm BMS-626529 is exclusively characterized as an **HIV-1 gp120 attachment inhibitor**. There is no published prior art establishing BMS-626529 as an inhibitor or modulator of **ROCK2 (`CHEMBL2973`)**. Computational binding (`-10.004 kcal/mol`) is novel but experimentally unverified.

---

## 2. ChEMBL Close-Analog Selectivity (>= 0.70 Tanimoto) & Counter-Screens
- **ChEMBL Similarity Screen:** Querying `CHEMBL` at >= 70% Tanimoto returned **20 analogs** (`CHEMBL3301620` at 100%, plus `CHEMBL4159942` 84.6%, `CHEMBL3746691` 84.1%, `CHEMBL3353051` 83.6%, `CHEMBL4160380` 80.9%, `CHEMBL4173232` 80.3%, `CHEMBL4170590` 79.7%, `CHEMBL4171053` 79.7%).
- **Target & Potency Profile:** All retrieved bioactivities across temsavir and its >= 0.70 Tanimoto series map to **HIV-1 (`CHEMBL378`)**, with sub-nanomolar to low-nanomolar antiviral potency (`EC50` `0.4–16.2 nM`, pChEMBL `7.79–9.40` for `CHEMBL3301620`; down to `EC50` `0.03–0.13 nM` in analogs) and low MT2 cytotoxicity (`CC50` `150,000–300,000 nM`). No `ROCK2` (`CHEMBL2973`) or human kinome potency data exist in ChEMBL for this scaffold.
- **Mandatory Counter-Screens:**
  1. **Biochemical ROCK2 & ROCK1 IC50 + Kinome Panel:** Confirm whether the azaindole-oxoacetyl-piperazine motif actually inhibits ROCK2 kinase activity in vitro and evaluate ROCK1/kinome selectivity (vasodilatory/hypotensive off-target risk).
  2. **Primary-Target (gp120) Separation:** Because temsavir binds HIV-1 gp120 at ~1–16 nM, clinical repurposing requires establishing whether any ROCK2 engagement occurs below antiviral/plasma-achievable concentrations.

---

## 3. Oral Bioavailability, Delivery & Clinical PK/Dose Realism
- **Prodrug Requirement (Poor Native Oral Delivery):** Free BMS-626529 exhibits dissolution/solubility limitations that precluded direct oral development. Clinical use relies on the **phosphonooxymethyl prodrug fostemsavir (BMS-663068)** in a **600 mg extended-release (ER) tablet** (`NCT02859259`), which is rapidly cleaved in the GI tract by alkaline phosphatases to release temsavir (parent prodrug is generally undetectable in plasma). Unmodified BMS-626529 would require prodrug, lipid/solubilizing, or ER formulation to replicate clinical exposure.
- **Human PK & Unbound Cmax Comparison:**
  - At the standard **600 mg BID** oral dose of fostemsavir, temsavir geometric mean **total Cmax is ~1,770 ng/mL** (`~3.74 uM` at MW `473.5 g/mol`), `Vss ~29.5 L`, and `CL/F` `51–66.5 L/h`. Food does not meaningfully alter Cmax (high-fat meals increase AUC up to 81% and delay Tmax by 2–4.5 h).
  - Plasma protein binding is **~88.4%** (unbound fraction `~11.6%`; `12–18%` in healthy subjects), yielding an **unbound plasma Cmax of ~205 ng/mL (~434 nM)**.
  - While ~434 nM unbound Cmax could theoretically cover a mid-nanomolar target if in vitro ROCK2 IC50 validates near `-10.004 kcal/mol`, this exposure is contingent on **twice-daily 600 mg ER fostemsavir** (not native BMS-626529).

---

## 4. AMES / hERG / DILI / QTc Safety & Regimen Classification
- **hERG / QTc Prolongation Liability:** Thorough QT data on Rukobia show **concentration-dependent QTcF prolongation**. Therapeutic 600 mg BID dosing does not cause clinically meaningful QTc changes, but supratherapeutic **2,400 mg BID** (~4.2x therapeutic Cmax) exceeded the 10 ms regulatory threshold (mean upper 90% CI bound `11.2–13.3 ms`; exposure-response threshold `7,500 ng/mL`). Crucially, the FDA label warns of heightened QTc susceptibility in **elderly patients**, patients with cardiac disease, and with concomitant QT-prolonging drugs—a major barrier for aging indications.
- **DILI & Hepatic / DDI Risks:** Transient ALT/AST elevations occurred in clinical trials (particularly in HBV/HCV co-infected patients), and hepatic impairment increases total/unbound Cmax and AUC `1.2- to 2.2-fold` (`NCT02467335`). Multiple clinical DDI/renal studies (`NCT02674581`, `NCT02277600`, `NCT02138084`) reflect metabolism/transporter liabilities requiring polypharmacy management in older adults. Severe Hy's Law DILI is not prominent, but LFT monitoring is warranted. Standard genetic toxicity (AMES) passed NDA review for HIV approval, though cardiotoxicity (hERG/QTc) narrows the therapeutic window.
- **Regimen & Safety Classification:** **`INTERMITTENT_PULSE_ONLY`** (for exploratory preclinical/translational study only, contingent on validated ROCK2 potency and ECG/LFT monitoring). Unsuitable as an unmonitored `CHRONIC_DAILY_CANDIDATE` geroprotector due to elderly QTc sensitivity, DDI burden, and twice-daily ER prodrug requirement.

---

## 5. Lab & OTC Access
- **CAS Numbers:** `701213-36-7` (temsavir / BMS-626529); `959977-21-0` (fostemsavir).
- **Availability:** Available from commercial research chemical suppliers (e.g., MedChemExpress) for in vitro/in vivo biochemical testing. **Not available OTC and not a cheap generic**—exclusively a high-cost branded prescription antiretroviral (Rukobia) under patent until ~July 2029.