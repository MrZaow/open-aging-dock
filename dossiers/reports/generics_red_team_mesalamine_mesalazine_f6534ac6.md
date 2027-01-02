<!-- task_key=generics_red_team:mesalamine_mesalazine | type=generics_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

## Independent Red-Team Audit — `mesalamine_mesalazine` (Tier 4 Rx)

**Verdict:** `APPROVE` *(Tier 4 Rx classification and clinical framing pass; recommended pre-publication edits below to resolve unverified placeholders and minor omissions.)*

### 1. Live PubMed Verification (6/6 Staged PMIDs Valid)
Every staged PMID was checked live via NCBI PubMed `esummary.fcgi` and `efetch.fcgi` abstracts. Zero fabricated or invalid PMIDs were found, and all quoted figures match source abstracts verbatim:

| PMID | Verified Citation | Check vs. Staged Entry |
| :--- | :--- | :--- |
| `27906680` | *Oncotarget* 2017 Jan 3; 8:1031-1045 | **Pass.** 26 observational studies, 15,460 subjects; CRC/Dys OR 0.58 (95% CI 0.45–0.75); population-based NS (OR 0.71; 0.46–1.09); clinical-based OR 0.51 (0.39–0.65); ≥1.2 g/day greater apparent protection than <1.2 g/day. *Minor nuance:* significant in UC (OR 0.46; 0.34–0.61), not CD (OR 0.66; 0.42–1.03), and for CRC (OR 0.54; 0.39–0.74), not Dys (OR 0.47; 0.20–1.10). |
| `26296062` | *Inflamm Bowel Dis* 2015 Nov; 21:2562-9 | **Pass.** Mesalamine CRN OR 0.6 (95% CI 0.4–0.9, P=0.04); hospital-based studies only; >1.2 g/day OR 0.5 (0.3–0.9, P=0.02); no benefit in population-based studies or sulfasalazine (OR 0.8; 0.5–1.2). |
| `15188168` | *Gastroenterology* 2004 Jun; 126:1733-9 | **Pass with omission.** 19,025 UK GPRD 5-ASA IBD users; incidence 0.17/100 PY; current users adj OR 0.86 (0.53–1.41). **Omitted:** *recent* users had adj OR **2.48 (95% CI 1.33–4.61)** (crude 4.18), and non-5-ASA IBD incidence was 0.25/100 PY vs 0.08 non-IBD. |
| `31298421` | *Aliment Pharmacol Ther* 2019 Aug; 50:416-424 | **Pass with typo.** 35,601 UC/CD patients; no current 5-ASA association with nephrotoxicity (active disease, duration, CVD/diabetes, and nephrotoxic drugs were independent risk factors). **Fix label typo:** `"TTHIN cohort"` → **`"THIN cohort"`** (The Health Improvement Network). |
| `39863289` | *BMJ Open Gastroenterol* 2025 Jan 25; 12 | **Valid, uncited in prose.** CPRD Aurum/Gold prognostic model (n=13,728 / 7,318; 170 [1.2%] / 98 [1.3%] renal-decline discontinuation events); CKD stage 3 & hazardous alcohol use are strong predictors. Link explicitly in `safety_fr/en`. |
| `22546896` | *Eur J Clin Pharmacol* 2012 Nov; 68:1549-55 | **Pass with omission.** Japanese retrospective cohort (n=303 mesalazine vs n=67 sulfasalazine); WBC and platelets significantly lower vs baseline under mesalazine. **Omitted:** mean serum **urea nitrogen** was also significantly higher than baseline. |

### 2. Clinical Framing & Non-IBD Evidence Check
- **Doctor-discussion framing:** Passes strictly. `rx: true`, explicit off-label statement for people without IBD, `"À discuter avec un médecin uniquement"` / `"Doctor discussion only"`, and ≥1.2 g/day explicitly framed as an observed regimen, not a recommendation.
- **Longevity/non-IBD trials:** Confirming Tier 4 status is warranted. PubMed check identified no completed longevity RCT. Note ongoing phase II non-IBD chemoprevention protocol **MesaCAPP** in Lynch syndrome (`PMID 41213710`, *BMJ Open* 2025 Nov 9; randomized double-blind mesalamine vs placebo, 24-month colonoscopy endpoint; no efficacy results published yet).

### 3. Safety, Monitoring, Contraindications & PK (FDA / UK-EU SmPC)
Because upstream PK/label queries hit HTTP 429, the draft honestly tagged contraindications and PK as `(mémoire, non vérifié)` / `(memory, not verified)`. Before live publication, replace those placeholders with verified label facts:
- **Contraindications:** Hypersensitivity to salicylates/aminosalicylates/excipients. EU/UK SmPCs also contraindicate severe renal impairment (GFR < 30 mL/min/1.73 m²) and severe hepatic impairment (US FDA labels place renal/hepatic impairment under Warnings & Precautions rather than absolute contraindications).
- **Monitoring:** Specify baseline and periodic schedule (e.g., SmPC: creatinine/urinalysis pre-treatment, ~14 days, every 3 months; FDA: prior to initiation and periodically) and add **liver function tests (ALT/AST/bilirubin)** alongside eGFR/creatinine and CBC.
- **Key omitted warnings & interactions:**
  - Concomitant **nephrotoxic agents (incl. NSAIDs)** → higher renal injury risk (consistent with `PMID 31298421`).
  - Concomitant **azathioprine / 6-mercaptopurine** → increased myelosuppression risk (potential TPMT inhibition); monitor CBC/platelets.
  - Rare severe adverse reactions: **myocarditis/pericarditis**, **acute pancreatitis**, **acute intolerance syndrome**, **SCARs (SJS/TEN/DRESS)**, **hepatotoxicity**, and **nephrolithiasis** (advise adequate hydration).
- **PK/liver:** Oral modified-release systemic absorption ~20–30% (formulation-dependent), rapid mucosal/hepatic NAT1/NAT2 acetylation to inactive *N*-Ac-5-ASA, absorbed fraction excreted renally.

### 4. Verdict Rationale
**`APPROVE`** as Tier 4 Rx: zero hallucinated PMIDs, faithful reporting of observational effect sizes and null population-based findings, strict no-dosing doctor-discussion framing, and appropriate honesty about missing label checks. Apply the editorial patches in Sections 1–3 when promoting to live atlas copy.