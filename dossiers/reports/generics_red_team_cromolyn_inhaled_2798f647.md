<!-- task_key=generics_red_team:cromolyn_inhaled | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: `REJECT` (Copy Revision Required — Keep Tier 4)

Scientific accuracy, Tier 4 placement, and non-prescriptive framing pass review. However, this staged entry **cannot be approved verbatim** because `safety_fr`/`safety_en` contain literal `"(mémoire, non vérifié)"` / `"(memory, not verified)"` tags and omit verified cromolyn contraindications, inhaled adverse events, excretion PK, and monitoring criteria.

### 1. PubMed & ClinicalTrials.gov Verification (PASS)
- **PMID 42920249** (`J Alzheimers Dis` 2026 Dec; epub 2026 Oct 23; 114:1833–1846; **NCT02547818**): Valid. Phase III Cognite, 619 reported (NCT02547818: 620 enrolled; primary completion 2020-11-13; `hasResults: False`), mITT `n = 594`, 1:1:1:1 factorial, 72 weeks, inhaled cromolyn 17.1 mg + oral ibuprofen 10 mg. Primary endpoint (CDR-SB at Week 72, combination vs each monotherapy) **not met**: vs cromolyn `0.16` (95% CI `-0.58` to `0.90`; `p = 0.675`); vs ibuprofen `0.40` (95% CI `-0.32` to `1.13`; `p = 0.276`). Exploratory APOE4 non-carriers vs placebo: `-0.96` (95% CI `-2.00` to `0.08`; `p = 0.069`). **Exact match.**
  - *Additions needed:* `mITT n = 594`; primary comparison vs monotherapy (not placebo); no quantitative AE/SAE data in abstract or NCT02547818; 6-year publication lag; fuller COI (Elmaleh, Brazier, Garofano formerly AZTherapies; Conti director/SAB; Elmaleh holds cromolyn-AD patents and PhenoNet equity; Gupta/Brazier paid PhenoNet consultants). `human_evidence_en` understates sponsor role vs FR.
- **PMID 28856569** (`Clin Drug Investig` 2017 Nov; 37:1025–1034): Valid. Open-label, `n = 26`, aged 55–75 y. Single dose (17.1 mg / 10 mg): cromolyn plasma `Cmax 46.69 ± 32.97 ng/mL`, `tmax ~22 min`, `t½ ~1.8 h`; CSF `Cmax 0.24 ± 0.08 ng/mL` (`3.72 ± 0.70 h`). Double dose: plasma `96.75 ± 46.22 ng/mL`, CSF `0.34 ± 0.17 ng/mL`. AEs: `3 (12%)` mild/moderate, unlikely related. **Exact match.**
  - *Additions needed:* CSF collected in only `3–4` subjects/cohort; funded by AZ Therapies, Inc. (4/5 authors employees).
- **PMID 35758153** (`Expert Opin Investig Drugs` 2022 Aug; 31:759–771): Valid. Pre-readout review warning of "substantial risk of failure." Add journal/year to `refs`.

### 2. Clinical Framing & Tier Check (PASS)
- `tier: 4` and `rx: true` are appropriate (missed Phase III RCT, off-label Rx).
- `verdict` and `dose_form` strictly avoid personal dosing advice and mandate physician discussion.
- Minor clarity note: title names inhaled cromolyn alone, whereas all human AD trial efficacy data test **ALZT-OP1 (cromolyn + ibuprofen)**, and dosing frequency is not stated in the PMID 42920249 abstract or NCT02547818 summary.

### 3. Critical Defects Triggering `REJECT` (FAIL)
1. **Unverified placeholders**: `safety_fr`/`safety_en` retain `"(mémoire, non vérifié)"` / `"(memory, not verified)"`.
2. **Missing inhaled cromolyn contraindications & AEs** (DailyMed SPL `0209cd6c-5c43-0b93-e063-6294a90ac964`):
   - Contraindication: cromolyn sodium hypersensitivity.
   - Warnings: no role in status asthmaticus/acute bronchospasm; rare anaphylaxis.
   - Inhaled AEs (capsules): transient cough (~1/5), mild wheezing (~1/25), bronchospasm (rarely severe); rare (<1/10,000): angioedema, laryngeal edema, dysuria; unclear causality (<1/100,000): pulmonary infiltrates with eosinophilia, nephrosis.
3. **Missing NSAID & NCT02547818 exclusions** (DailyMed SPL `44fb0842-c34e-477e-96df-350cd5d6800e`; NCT02547818):
   - Ibuprofen boxed warnings: CV thrombotic events (contraindicated in CABG), serious GI bleeding/ulceration, and renal risk (elderly, CKD, HF, liver dysfunction, diuretics/ACEi). Clarify ALZT-OP1 used ultra-low-dose ibuprofen 10 mg, though class cautions remain relevant.
   - NCT02547818 excluded severe renal/hepatic impairment, uncontrolled asthma or obstructive PFTs (`FEV1/FVC < predicted` and `FEV1 < 70%`), CYP2C9 inducers (carbamazepine, rifampicin), chronic high-dose NSAIDs/aspirin, pregnancy/lactation, and cromolyn/NSAID/aspirin allergy.
4. **Incomplete `pk_liver` & lab monitoring**:
   - Inhaled cromolyn: ~8% absorbed, excreted unchanged ~equally in urine and bile (SPL `0209cd6c-...`); oral Gastrocrom (`00623958-...`) advises considering dose reduction in renal/hepatic impairment due to dual excretion.
   - **Monitoring to discuss with physician:** no cromolyn-specific blood assay exists; discuss renal function (**creatinine/eGFR**), **LFTs** (NSAID borderline elevations up to 15%), **GI bleeding signs/occult blood** if co-administered long term with an NSAID, and **respiratory status/PFTs** for inhalation in airway disease.

### 4. Required Fix Before Resubmission
Remove both `"(memory, not verified)"` tags; integrate the verified DailyMed contraindications/AEs, renal/biliary PK, NCT02547818 exclusions/COI, and lab/PFT monitoring above; add `NCT02547818` and DailyMed labels to `refs`. Resubmit as **Tier 4 (`rx: true`)**.