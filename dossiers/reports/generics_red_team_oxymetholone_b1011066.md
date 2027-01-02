<!-- task_key=generics_red_team:oxymetholone | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

### Independent Red-Team Review — Oxymetholone (`generics_red_team:oxymetholone`)

**Verdict:** `REJECT` (revise and re-stage before publication)  
**Tier assessment:** Keep **Tier 4 (`rx: true`)** — do **not** downgrade to Tier 2 or Tier 3. No human longevity evidence exists, and oxymetholone carries severe hepatotoxic and atherogenic warnings.

---

#### 1. Staged PMID Verification (5/5 valid on live NCBI PubMed `efetch.fcgi`)

- **PMID 12646793** (2003, *AIDS*): **Verified.** Double-blind RCT (n=89 HIV-positive men/women with wasting, 50 mg BID or TID vs placebo, 16 wk). Weight gain: 3.0 ± 0.5 kg (TID) and 3.5 ± 0.7 kg (BID) vs 1.0 ± 0.7 kg (placebo, p<0.05). ALT >5× baseline: 35% (TID), 27% (BID), 0% (placebo). Companion report **PMID 12815555** (2003, *HIV Clin Trials*, same n=89 cohort) also notes >5× baseline ALT/AST/γ-GT in 43% (TID), 25% (BID), and 8% (placebo).
- **PMID 19356374** (2009, *Clin Nephrol*): **Verified.** Double-blind RCT (n=44 maintenance hemodialysis; 21 oxymetholone 50 mg BID, 23 placebo, 24 wk). FFM change: +3.24 ± 1.74 vs +0.65 ± 1.21 kg (p<0.05); HOMA index decreased significantly (10.8 ± 16.4 vs 3.1 ± 4.5, p<0.05). *Minor omission:* 2/21 (9.52%) active-arm patients had elevated liver enzymes.
- **PMID 21084036** (2010, *Int J Clin Pharmacol Ther*): **Verified.** Double-blind RCT (n=24 CAPD on rHuEPO; 11 oxymetholone 50 mg BID, 13 placebo, 6 mo). Hemoglobin: 12.9 ± 0.3 vs 11.0 ± 0.3 g/dL (p=0.001); hematocrit: 38.1 ± 1.0% vs 32.8 ± 0.9% (p=0.001). Liver enzyme rise was the main adverse effect.
- **PMID 36514313** (2022, *J Blood Med*): **Verified.** Retrospective 1:1 propensity-score matched acquired aplastic anemia study (n=74 matched). 1-yr overall response: 54.1% (nSAA) vs 13.5% (SAA/vSAA) (p<0.001). Authors emphasize switching therapy if no remission occurs by 6 months.
- **PMID 11440282** (2001, *Clin Ther*): **Verified.** Review confirming 17α-alkylated AAS structure, FDA approval for anemias from deficient RBC production, sparse pre-1960s PK/tolerability studies, cholestatic jaundice, peliosis hepatis, hepatic tumors, and androgenic adverse effects.

---

#### 2. Blocking Deficiencies Requiring Revision

1. **Unverified placeholder & missing contraindications (`pk_liver_fr`/`pk_liver_en`):** Draft ships raw text `"(mémoire, non vérifié)"` / `"(memory, not verified)"` with **zero** named contraindications. Replace with verified FDA Anadrol-50 label contraindications: pregnancy / women who may become pregnant (fetal virilization), male prostate or breast carcinoma, female breast cancer with hypercalcemia, severe hepatic dysfunction, nephrosis / nephrotic phase of nephritis, and hypersensitivity.
2. **Incomplete Boxed Warning & regulatory status:** Explicitly label the **FDA Boxed Warning**: (a) **peliosis hepatis** (can remain silent until life-threatening liver failure or intra-abdominal hemorrhage), (b) **benign and fatal malignant liver cell tumors** (vascular rupture/bleeding risk), and (c) **blood lipid changes** (severe HDL drop and possible LDL rise, increasing atherosclerosis/CAD risk). Add **US Schedule III controlled substance** status.
3. **Monitoring gaps & ambiguous off-label sentence:** Keep liver panel, CBC/hemoglobin/hematocrit, lipids, glucose/HbA1c; add **serum calcium** (hypercalcemia risk in immobilized patients/breast cancer), clinical virilization monitoring, and bone-age X-rays if pediatric. Tighten `"Hors indication, usage déconseillé sans suivi médical"` / `"Off-label use is discouraged without medical supervision"` so it unambiguously discourages non-indicated or longevity use, matching `verdict`.

---

#### 3. Relevant Verified Evidence to Add on Re-Stage

- **PMID 12388137** (2003, *Am J Physiol Endocrinol Metab*): 12-wk RCT in **31 older community-dwelling men (65–80 yr)** (placebo, 50 mg/day, or 100 mg/day). LBM +3.3 ± 1.2 / +4.2 ± 2.4 vs 0.0 ± 0.6 kg placebo (p<0.001), **but ALT +72 ± 67 U/L at 100 mg (p<0.001) and HDL −19 ± 9 mg/dL (50 mg, p=0.04) and −23 ± 18 mg/dL (100 mg, p=0.008)**. Crucial aging-atlas context (short surrogate trial, no longevity outcome, sharp hepatic/lipid harm).
- **PMID 23124786** (2013, *Clin J Am Soc Nephrol*): 24-wk HD RCT (n=43) showing FFM/handgrip gain alongside liver injury.
- **PMID 40515826** (2025, *Ann Hematol*): n=110 adult AA cohort; 17 patients (17.9% reported) stopped for adverse effects (hepatitis 15/17); 55.5% androgenic effects.
- **PMID 42729935** (2026, *Case Reports Hepatol*): Case report (self-administered 50 mg/day + testosterone enanthate 250 mg/wk) with cholestatic DILI (peak total bilirubin 24.6 mg/dL, ALT 5.6× ULN, ALP 2.9× ULN, R=1.91); confounding noted.

---

#### 4. Clinical Framing Check

- **Doctor-discussion framing:** **Pass.** FR and EN frame trial doses strictly as study regimens, not personal recommendations, and require physician decision-making. Remove the single off-label ambiguity above when re-staging.