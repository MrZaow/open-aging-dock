<!-- task_key=generics_red_team:deflazacort | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Audit — `deflazacort` (Proposed Tier 4, Rx)

### Verdict: **REJECT** (revise and re-submit as Tier 4 Rx)
The **Tier 4 / `rx: true` classification is appropriate** (prescription glucocorticoid with zero human aging/longevity trials; do **not** downgrade to Tier 2 or Tier 3), and **doctor-discussion framing is respected**. However, the staged entry is **not ready for publication** because three public-facing fields contain explicit `(memory, not verified)` / `(mémoire, non vérifié)` placeholders, pharmacokinetics/CYP3A4/hepatic guidance is missing, and key FDA-labeled contraindications and severe adverse-event warnings are omitted.

---

### 1. PMID Verification (NCBI PubMed `efetch.fcgi`)
All **4/4 staged PMIDs** are valid, accurately attributed, and match the cited findings:
- **PMID 35381069** (Guglieri et al., *JAMA* 2022, FOR-DMD, NCT01603407): 196 boys aged 4–7 y, 3 y follow-up; daily deflazacort 0.90 mg/kg vs daily prednisone 0.75 mg/kg vs intermittent prednisone; daily regimens beat intermittent (`P = .017` deflazacort; `P < .001` prednisone) with no difference between daily arms (`P = .38`). Abnormal behavior: **38%** (25/65) daily deflazacort — *nuance omitted*: prednisone arms were similarly high (34% daily, 36% intermittent).
- **PMID 35500465** (Reddy et al., *Eur J Paediatr Neurol* 2022, DOSE, CTRI/2019/02/017388): 97 enrolled, 85 mITT (40 vs 45), 24 weeks; 0.45 mg/kg/d failed non-inferiority vs 0.9 mg/kg/d (6MWD diff 24.8 m, 95% CI 6.7–43, `P = 0.008`; margin 30 m). Moderate-to-severe treatment-related AEs lower at 0.45 mg/kg/d (`OR 0.36`, 95% CI 0.14–0.89, `P = 0.03`).
- **PMID 35723111** (Biggar et al., *J Neuromuscul Dis* 2022): Confirms bone health, growth, and cataracts appear worse with deflazacort vs prednisone/prednisolone (*balance omitted*: weight gain and behavior appear greater with prednisone/prednisolone).
- **PMID 42380960** (Ompad et al., *BMC Pharmacol Toxicol* 2026): 13 DMD trials, safety meta-analysis; confirms dose-/duration-dependent ADRs (notably higher vs SmPC for erythema +1.5% and pollakiuria +4.8%).

No fabricated PMIDs or hallucinated trial numbers were found.

---

### 2. Required Corrections Before Approval

1. **Remove all `(memory, not verified)` / `(mémoire, non vérifié)` placeholders** across `dose_form`, `safety`, and `pk_liver`, replacing them with verified sources (FDA Emflaza prescribing information and PubMed).
2. **Verify `dose_form` strengths:** Tablets **6, 18, 30, 36 mg** and oral suspension **22.75 mg/mL** (per FDA Emflaza label).
3. **Complete `pk_liver` (critical drug-interaction & hepatic gap):**
   - Inactive ester prodrug rapidly converted to active metabolite **21-desacetyldeflazacort (21-desDFZ)**; in healthy volunteers (30 mg oral), `Cmax` 116 ng/mL, `Tmax` 1.3 h, `t1/2` 1.3 h (**PMID 7494809**). Inactive metabolite `6β-OH-21-desDFZ` moderately inhibits CYP3A4 (`IC50 ~35 µM`) and MDR1 (`19.81 µM`) in vitro (**PMID 33749127**).
   - **CYP3A4 substrate (21-desDFZ):** Reduce dose to **one-third** with moderate/strong CYP3A4 inhibitors (e.g., clarithromycin, ~3× exposure, fluconazole, diltiazem, verapamil, grapefruit juice); **avoid** moderate/strong CYP3A4 inducers (e.g., rifampin, carbamazepine, phenobarbital, St. John's wort) (FDA Emflaza label).
   - **Severe hepatic impairment (Child-Pugh Class C):** Not studied; no dosing recommendation available (FDA Emflaza label).
4. **Add missing contraindications & severe safety warnings:**
   - **Contraindication:** Known hypersensitivity (including anaphylaxis) to deflazacort or inactive ingredients.
   - **Vaccines & infections:** Do not administer live/live-attenuated vaccines; risk of severe/reactivated latent infections.
   - **GI perforation & mood/psychiatric effects** (FDA Emflaza label).
   - **SCARs (SJS/TEN):** FDA label notes TEN; real-world study (**PMID 43162974**, 63 PUMCH patients + 3,351 FAERS reports) documents 10 pooled SCAR cases (typically within the first 8 weeks), plus novel FAERS signals (toe walking, fat embolism, ligament sprain).
   - **Adrenal suppression / crisis:** Replace generic "do not stop alone" with HPA-axis suppression, gradual tapering, and written stress-steroid planning (**PMID 42787106**, 2025 PJ Nicholoff steroid protocol).
5. **Anchor blood-test & clinical monitoring to FDA labeling:** Glucose/HbA1c, blood pressure, serum sodium and potassium, bone mineral density (DEXA), growth/BMI in children, and ophthalmic exam (cataracts/IOP) if therapy exceeds 6 weeks.
6. **Optional context on adult RCTs (confirming no longevity signal):** Two 2026 adult RCTs (**PMID 42971324**, ABPA, n=178: less 8-wk weight gain than prednisolone but lower IgE drop and more 1-yr exacerbations; **PMID 41708008**, 3-wk post-TKA 6 mg/d, n=100: below MCID) show only short-term inflammatory uses. **PMID 42202243** confirms linear growth slowdown vs vamorolone in DMD.

---

### 3. Clinical Framing Check
- Strict doctor-discussion framing: **PASS** (no self-dosing advice, `rx: true`, pediatric regimens clearly caveated).
- Tier 4 rationale: **PASS** (keep Tier 4 on resubmission).
- Publication readiness of current staged text: **FAIL** (due to Sections 2.1–2.5).