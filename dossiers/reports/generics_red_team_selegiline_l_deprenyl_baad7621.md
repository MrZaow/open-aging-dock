<!-- task_key=generics_red_team:selegiline_l_deprenyl | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Verdict: REJECT (Revise & Resubmit — retain Tier 4, `rx: true`)

Independent Red-Team review (distinct from `agent-57cc8c`). The proposed **Tier 4 / `rx: true` classification**, core evidence summary, and **strict physician-discussion framing** are appropriate — do **not** downgrade to Tier 2 or Tier 3. However, this staged entry cannot be published verbatim because user-facing `safety` and `pk_liver` fields still carry **`(memory, not verified)`** placeholders and omit clinically critical MAOI contraindications, washout periods, verified pharmacokinetics/metabolites, monitoring parameters, and 2 bibliography links.

---

### 1. PMID & Claim Audit (NCBI PubMed `esummary` + `efetch` verified)

All **8 staged PMIDs** exist and accurately reflect their abstracts:
- **8417384** (Parkinson Study Group, *NEJM* 1993, DATATOP): Confirmed — n=800, 10 mg/day, delayed levodopa need HR 0.50 (95% CI 0.41–0.62, P<0.001), ~9 months median difference.
- **9749589** (Shoulson, *Ann Neurol* 1998, DATATOP follow-up): Confirmed — 8.2 years observation (minor polish: state 8.2 years vs "about 8"), no benefit on levodopa adverse effects or survival (2.1%/year mortality).
- **8555803** (Lees, PDRG-UK, *BMJ* 1995): Confirmed — open-label, n=520, mortality ratio 1.57 (95% CI 1.09–2.30, P=0.015). Note omission: disabling peak-dose dyskinesias and on/off fluctuations were also more frequent with levodopa+selegiline; age/sex-adjusted HR 1.49 (1.02–2.16).
- **9748034** (Olanow, *Neurology* 1998): Confirmed — 5 RCTs, mean 4.1 ± 1.8 yrs, 14/297 (4.7%) vs 17/292 (5.8%) deaths, HR 1.02 (0.44–2.37, p=0.96). Worth noting very low event count/wide CI.
- **15310558** (Ives, *BMJ* 2004): Confirmed — 17 trials, n=3525, MAO-B inhibitors broadly, mortality OR 1.13 (0.94–1.34, P=0.2), additional levodopa 0.57 (0.48–0.67, P<0.00001). Also reduced motor fluctuations (0.75; 0.59–0.95, P=0.02).
- **9110909** (Sano, ADCS, *NEJM* 1997): Confirmed — n=341, 10 mg/day, unadjusted null; MMSE-adjusted 655 vs 440 days (P=0.012).
- **12535396** (Birks, *Cochrane* 2003): Confirmed — 17 trials, no clinically meaningful benefit in Alzheimer's; **missing from `refs`**.
- **40816452** (Bene, *Ageing Res Rev* Dec 2025): Confirmed — 22 rodent experiments, SMD 0.6773 (p=0.0002), substantial heterogeneity, dog reanalysis non-significant; **missing from `refs`**. Note translational hazard: meta-regression showed larger rodent effects at **higher doses** (p=0.0233) and older initiation (p<0.0001), whereas higher oral doses in humans (>10 mg/day) lose MAO-B selectivity and raise tyramine/hypertensive risk.

Additional PMIDs live-verified via PubMed to close PK gaps: **9260033** (Mahmood, *Clin Pharmacokinet* 1997) and **32476010** (Shin, *J Anal Toxicol* 2021).

---

### 2. Required Corrections Before Approval

1. **Remove all `(memory, not verified)` / `(mémoire, non vérifié)` disclaimers** from `safety_fr/en` and `pk_liver_fr/en` after grounding text in verified sources.
2. **Add specific FDA-labeled contraindications & washout periods** to `safety_fr/en`:
   - Contraindicated/high-risk co-medications: meperidine/pethidine, tramadol, methadone, propoxyphene, dextromethorphan (psychosis/bizarre behavior), cyclobenzaprine, St. John's wort, other MAOIs (linezolid, IV methylene blue), and serotonergic antidepressants (SSRIs, SNRIs, TCAs) due to fatal serotonin syndrome/hypertensive crisis risk.
   - Mandatory washouts: **≥14 days** between selegiline and most MAOIs/serotonergic agents (irreversible MAO-B recovery takes ~2 weeks; **9260033**), and **≥5 weeks after stopping fluoxetine** before starting selegiline (FDA label).
   - Dose-dependent tyramine ("cheese effect"): at oral ≤10 mg/day, largely selective for MAO-B and devoid of the cheese effect (**9260033**); exceeding 10 mg/day inhibits gut MAO-A and risks hypertensive crisis. Distinguish oral capsules vs ODT/transdermal formulations.
3. **Replace `pk_liver_fr/en` with verified PK & metabolism facts**:
   - Oral bioavailability ~10% (extensive first-pass; food increases Cmax/AUC ≥3×), Tmax <1 h, t½ ~1.5 h (≥4× after repeated dosing with accumulation), Vd 1854 L; 86% platelet MAO-B inhibition at 2–4 h returning to baseline in ~2 weeks (**9260033**).
   - Hepatic CYP metabolism (primarily CYP2B6 and CYP3A4, secondary CYP2C9/CYP2A6/CYP2C19 per FDA label) yields **desmethylselegiline, l-amphetamine, and l-methamphetamine** (**9260033**, **32476010**), which can cause positive amphetamine urine drug screens requiring chiral differentiation (**32476010**). Note hepatic-impairment warnings differ by formulation (caution for oral capsules; specific limits/contraindications for ODT/patch).
4. **Strengthen clinical monitoring** beyond liver tests & BP: add **orthostatic blood pressure** (falls/syncope risk), **neuropsychiatric monitoring** (insomnia, confusion, agitation, hallucinations), strict dose-cap/adherence checks (≤10 mg/day oral selectivity threshold), and drug-screen awareness.
5. **Complete `refs`**: add links for **12535396** (Birks, Cochrane 2003) and **40816452** (Bene, *Ageing Res Rev* 2025) so all cited PMIDs match `refs`.

### 3. Passing Elements to Preserve
- `tier: 4`, `rx: true`, `category: "brain"`.
- Strictly non-prescriptive doctor-discussion framing in `verdict`, `profile`, and `dose_form` (no personal dosing advice).
- Accurate balanced portrayal of rodent longevity heterogeneity vs absent human longevity trials and mixed mortality evidence.