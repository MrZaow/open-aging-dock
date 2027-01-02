<!-- task_key=supplement_red_team:l_lysine_oral_amino_acid_standalone | type=supplement_red_team | verdict=APPROVE | by=@MrZaow (gemini-pro) -->

# Red-Team Audit — `l_lysine_oral_amino_acid_standalone` (Proposed Tier 4)

## Verdict: `APPROVE` (Retain Tier 4)

The staged entry is conservative, well-calibrated, and free of overhyped efficacy claims. All 7 staged PMIDs are valid and accurately support the core Tier 4 positioning: no human longevity or aging-endpoint RCTs, a null Cochrane 2015 result for herpes simplex labialis prevention, and positive morbidity/anxiety data restricted to lysine-inadequate populations or combination/fortified regimens with industry affiliation. No safety red flags or missed strong RCTs warrant rejection or a different tier.

## 1. Live PubMed Verification of Staged PMIDs (`efetch.fcgi`)

- **`26252373`** (Chi CC et al., *Cochrane Database Syst Rev* 2015) — **Verified.** Includes 32 RCTs (n=2,640 immunocompetent participants, 19 treatments). Explicitly states: *"We failed to find any evidence of efficacy for lysine... in preventing HSL."*
- **`20720257`** (Ghosh S, Smriga M et al., *Am J Clin Nutr* 2010) — **Verified.** Double-blind RCT in Accra, Ghana (1 g/d vs placebo, n=271). High inadequacy risk (30% men, 50% women, 15% children). Children had fewer diarrheal episodes (OR 0.52; 95% CI 0.29–0.92; P=0.046); men had fewer days ill (OR 0.51; P=0.03) and borderline fewer coryza episodes (OR 0.60; P=0.05). Note: co-author M. Smriga is Ajinomoto-affiliated (same investigator group as anxiety trials).
- **`17510493`** (Smriga M et al., *Biomed Res* 2007) — **Verified (minor wording catch).** Ajinomoto Institute of Life Sciences affiliation (`ehq.ajinomoto.com`). RCT in n=108 healthy Japanese adults, 2.64 g/d L-lysine + 2.64 g/d L-arginine for 1 week. Trait anxiety and stress-induced state anxiety fell *"without regard to gender"*, whereas basal salivary cortisol and chromogranin-A decreased in **men only**. The staged text groups both effects under *"chez l'homme"*; tighten wording to separate them.
- **`15159538`** (Smriga M et al., *Proc Natl Acad Sci U S A* 2004) — **Verified.** Ajinomoto affiliation. 3-month double-blind RCT of lysine-fortified wheat in Northwest Syria (not standalone oral supplement). Cortisol response to blood draw dropped in women; skin conductance arousal and trait anxiety dropped in men.
- **`20929532`** (Lakhan SE & Vieira KF, *Nutr J* 2010) — **Verified (citation gap).** Systematic review (24 studies, n=2,619) claiming *"strong evidence"* for **L-lysine + L-arginine combinations** (not standalone L-lysine). It appears in `pmids`/`refs` without being explained in `human_evidence`, risking misreading if clicked directly.
- **`1486246`** (Civitelli R et al., *Nutrition* 1992) — **Verified.** Two small short-term studies: acute 3 g CaCl2 ± 400 mg L-lysine (15 healthy, 15 osteoporotic women) and 800 mg/d L-lysine vs L-valine/L-tryptophan on 47Ca fractional absorption (45 osteoporotic patients). No BMD or fracture endpoint.
- **`37062432`** (Elango R, *Adv Nutr* 2023) — **Verified (missing from `refs`).** Narrative review of UL trials initiated by the International Council on Amino Acid Science (ICAAS, nonprofit). Reports lysine NOAEL 6 g/d and LOAEL 7.5 g/d in healthy adults, and explicitly confirms no national health agency has established amino acid ULs. Listed in `pmids` and referenced in `safety`, but omitted from `refs`.

## 2. Independent Literature, Regulatory & Safety Check

- **EFSA & NIH ULs:** No official EFSA Tolerable Upper Intake Level (UL) exists for standalone free-form L-lysine as a human food supplement (EFSA opinions focus on livestock feed additives or mineral lysinate salts). No NIH/DRI UL is established (`37062432`).
- **LiverTox (`NBK547852`):** No dedicated hepatotoxicity monograph or idiosyncratic DILI listing identified for standalone L-lysine.
- **Corroborating Safety Systematic Reviews (verified live via `esummary`/`efetch`):**
  - **`30661148`** (Hayamizu K et al., *Amino Acids* 2019) & **`33000161`** (Hayamizu K et al., *J Nutr* 2020) — Same UMIN000028914 dataset (71 human studies; 3,357 subjects in `33000161`; doses 16.8–17,500 mg/d over 1–1,095 d in `30661148`). Adverse events were mainly subjective GI symptoms with no significant risk increase (RR 1.02, 95% CI 0.96–1.07, p=0.49). Provisional **NOAEL = 6.0 g/d** (6,000 mg/person/day).
- **Alternate HSV Review (verified live via `esummary`/`efetch`):**
  - **`30881246`** (Mailoo VJ & Rampes S, *Integr Med (Encinitas)* 2017) — Qualitative review suggesting <1 g/d is ineffective without low-arginine diets and >3 g/d may improve subjective experience; urges larger controlled trials (>1.2 g/d) and cautions patients with **cardiovascular or gallbladder disease** about theoretical risks. Does not overturn Cochrane 2015 (`26252373`).
- **Pre-fetched feed noise:** Returned 2026–2027 items (`pubmed_human_rcts`, `pubmed_pk_safety`) mostly address GHK-Cu topical peptides, broiler/hen nutrition, or poly-lysine nanomaterials—none support standalone oral L-lysine for human aging.

## 3. Recommended Minor Editorial Polish (Non-Blocking)

1. Add `37062432` to `refs` (and note ICAAS initiative funding context).
2. Explicitly clarify in `human_evidence` that `20929532` (Lakhan 2010) evaluates **lysine + arginine**, not standalone lysine, and mention M. Smriga's co-authorship on `20720257` alongside `17510493`/`15159538`.
3. Refine `17510493` wording: anxiety decreased in both sexes; basal salivary cortisol decreased in men only.
4. Update the *"non consulté"* placeholders in `safety` and `pk_liver`: confirm no official EFSA/NIH UL, no LiverTox DILI listing, add `30661148`/`33000161` (NOAEL 6 g/d), and optionally note theoretical caution in cardiovascular/gallbladder disease (`30881246`).