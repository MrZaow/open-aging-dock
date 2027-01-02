<!-- task_key=generics_red_team:metyrapone | type=generics_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Red-Team Verdict: REJECT (Revise Draft; Retain Tier 4, `rx: true`)

Metyrapone is **correctly classified as Tier 4 (`rx: true`)** with appropriate doctor-only framing (no self-dosing advice, clear endocrinologist gatekeeping, explicit lack of longevity evidence). However, the staged draft is **not ready for publication** due to unresolved `"(memory, not verified)"` placeholders, omitted core contraindications, an empty PK/hepatic/interaction section, missing severe-AE reporting from PROMPT, an unindexed inline erratum PMID, and omitted 2026 clinical evidence.

### 1. PMID & Accuracy Audit (NCBI PubMed `esummary`/`efetch` verified)
- **PMID 40966724** (Nieman et al., *Eur J Endocrinol* 2025; PROMPT): Valid. Core figures match (50 enrolled, 49 evaluable; mUFC normalized 46.9% at W12, 48.6% at W36; nausea 38%, fatigue 26%, headache 22%; 6 reversible adrenal insufficiency events during titration). **Gap:** omits that 47/50 (94%) had mild-to-moderate AEs and **8 participants experienced severe AEs**.
- **PMID 42748285** (*Eur J Endocrinol* 2026 Aug 28; Published Erratum for PROMPT, `doi:10.1093/ejendo/lvag175`): Live-verified valid on PubMed, **but missing from `pmids` and `refs` arrays**. PubMed carries no abstract; publisher text (Oxford Academic, via web search) indicates it corrects Table 3 week-12 clinical-sign improvement from `36.0` to `66.0` (does not alter mUFC endpoints).
- **PMID 26353009** (Daniel et al., *JCEM* 2015; n=195): Valid. 9 am cortisol (n=123: 882.9→491.1 nmol/L), control 43% UFC (n=37) to 55% CDC (n=91), median final dose 750–1,500 mg by etiology, 25% AEs (GI upset/dizziness). **Minor gaps:** omits denominator subsets (164/195 monotherapy) and explicit `/day` unit wording in `dose_form` (abstract itself omits frequency, so clarify dosing frequency is physician-titrated split daily dosing rather than leaving bare mg values ambiguous).
- **PMID 30014438** (Ceccato et al., *Endocrine* 2018; n=31): Valid. Median dose 1,000 mg (9 mo), 70% UFC normalization, ~half of women reported hirsutism. **Minor gap:** omits that only 37% normalized late-night salivary cortisol (circadian rhythm recovery).
- **PMID 26727041** (McAllister-Williams et al., *Lancet Psychiatry* 2016; ADD study): Valid. 165 randomized (500 mg BID × 21 d), W5 MADRS adjusted difference −0.51 (95% CI −3.48 to 2.46; p=0.74), AEs 70% (58/83) vs 55% (45/82). **Minor gap:** omits 143/165 (87%) mITT completion and SAE line (4/83 [5%] vs 6/82 [7%], none deemed treatment-related).
- **PMID 15583115** (Jahn et al., *Arch Gen Psychiatry* 2004; n=63): Valid. 1 g/d × 3 weeks; ITT responders 23/33 vs 13/30 at day 21 (p=.031) and 19/33 vs 10/30 at day 35 (p=.047).

### 2. Required Blocking Fixes Before Approval
1. **Remove all 4 raw `"(mémoire, non vérifié)"` / `"(memory, not verified)"` tags** in `profile_fr/en` and `safety_fr/en`. Replace with verified label/literature statements:
   - Mineralocorticoid-precursor shift (11-deoxycorticosterone) can cause sodium retention, **hypertension, hypokalemia, and edema** — documented on FDA/SmPC labels and illustrated by progressive hypokalemia leading to unilateral adrenalectomy in **PMID 42553126** (*Front Endocrinol* 2026). Monitor **blood pressure and serum potassium** alongside cortisol (UFC/salivary/serum) and correct pre-existing electrolyte abnormalities.
   - Verify product availability/generic status per region before stating it (or state plainly that commercial status varies by country without internal draft tags).
2. **Populate `pk_liver_fr/en` from official Metopirone FDA/EMA SmPC data** instead of leaving it blank:
   - Rapid oral absorption; hepatic/renal metabolism to active metabolite **metyrapol**; short parent plasma half-life (~20–26 min).
   - **Hepatic impairment / cirrhosis** delays metabolism of both metyrapone and cortisol, prolonging elimination half-life and altering responses.
   - **Key interactions:** avoid concomitant **acetaminophen (paracetamol)** (potentiated toxicity); HPA-axis-altering drugs (anticonvulsants e.g. phenytoin/barbiturates, psychotropics, corticosteroids, thyroid hormones) interfere with endocrine testing/control.
3. **List explicit regulatory contraindications in `safety_fr/en`:**
   - **Manifest primary adrenocortical insufficiency** (acute adrenal-crisis risk).
   - **Hypersensitivity** to metyrapone or excipients.
   - **Pregnancy:** contraindicated or avoid unless clearly necessary across labels (especially European SmPCs; US FDA advises caution).
4. **Update `safety_fr/en` & `pmids`/`refs`:**
   - Add PROMPT's **8 severe AEs** (PMID 40966724) and add **PMID 42748285** to `pmids`/`refs`.
   - Integrate **PMID 43060900** (*Front Endocrinol* 2026; PROMPT prospective hirsutism analysis: baseline hirsutism 21/32 [65.6%], mean mFG unchanged 9.41→9.63 at W36, worsening in 4/32 [12.5%], de novo in 1) to balance Ceccato 2018.
5. **Update `human_evidence_fr/en` with 2026 MACS evidence** (still disease-specific, not healthy-aging longevity):
   - **PMID 41705018** (*EClinicalMedicine* Feb 2026; n=15 analyzed, evening dosing × 12 wk, open-label) lowered intrahepatic lipid content (3.85%→1.92%, p=0.010) and fasting insulin/NLR.
   - **PMID 42272038** (*JCEM* Oct 2026; secondary analysis) reported lower supine BP and epicardial fat.
   - **PMID 42238255** (*J Endocr Soc* Jun 2026; systematic review) notes age-increasing MACS prevalence and major evidence gaps (no licensed MACS drugs).

### 3. Minor Taxonomy Note
Consider clarifying `category` (currently `"brain"`) — metyrapone is primarily an endocrine/HPA-axis specialist drug, though `"brain"` is acceptable if tied to stress/depression literature. No change to **Tier 4 (`rx: true`)**.