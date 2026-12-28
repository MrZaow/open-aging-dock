<!-- task_key=atlas_expansion:otc:microbiome_postbiotics:w1 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Scope & Deduplication
This wave 1 OTC expansion (`microbiome_postbiotics`) adds 12 genuinely distinct, consumer-available aging and cardiometabolic/immune supplements across all five thematic pillars: SCFA esters (1), postbiotics (3), prebiotic fibers and human milk oligosaccharides (3), named clinical probiotic strains (3), and fermented-food bioactives (2). Candidates were screened against the 40-item `existing_sample` (excluding Nattokinase, L-Glutamine, medicinal mushrooms, algae, and botanicals) and common atlas staples (e.g., inulin, psyllium, generic probiotics, sodium butyrate, urolithin A, spermidine, aged garlic extract, red yeast rice, and beta-glucan). Taxonomy uses current names (*Lactiplantibacillus*, *Limosilactobacillus*), noting legacy *Lactobacillus* labels used in older PubMed titles.

### Evidence Overview (Live-Verified via NCBI PubMed)
- **SCFA Ester (1):** *Tributyrin* (PMID `41271518`, 2026) is a neutral triglyceride prodrug of butyrate that achieved [11C]butyrate PET-confirmed organ-level target engagement and systemic anti-inflammatory effects in a 30-day open-label human study (n=14 Parkinson's disease, n=3 controls); larger placebo-controlled trials remain necessary.
- **Postbiotics (3):** *Pasteurized Akkermansia muciniphila* (PMID `31263284`, 2019, NCT02637115) improved insulin sensitivity (+28.62%), insulinemia (−34.08%), and total cholesterol (−8.68%) over 3 months in insulin-resistant adults (n=32 completers). *Heat-killed Lactococcus lactis strain Plasma* (PMID `41280892`, 2025, IPD meta-analysis, n=619/555) sustained pDC activation (CD86, HLA-DR) and reduced cough and feverishness days. *Heat-killed Lactiplantibacillus plantarum L-137* (PMID `31620886`, 2020, n=100) enhanced PBMC proliferation and reduced AST, ALT, total/LDL cholesterol, and leukocytes over 12 weeks.
- **Prebiotic Fibers & HMOs (3):** *2'-Fucosyllactose* (PMID `40738103`, 2025, NCT03690999, n=89 older adults) missed its primary cytokine endpoint yet raised *Bifidobacterium*, HDL-C, serum insulin, and FGF21, with visual memory gains in responders. *B-GOS* (PMID `26218845`, 2015, n=40 aged 65–80) boosted *Bifidobacterium*, IL-10, IL-8, and NK activity while lowering IL-1β (CRP also increased). *XOS* (PMID `24661576`, 2014, 8 g/d × 21 d) increased bifidobacteria, bowel movements, fasting HDL, and vitality without excess GI distress.
- **Named Probiotic Strains (3):** *Limosilactobacillus reuteri NCIMB 30242* (PMID `22990854`, 2012, n=127) lowered LDL-C (−11.64%), apoB-100 (−8.41%), hs-CRP (−1.05 mg/L), and fibrinogen (−14.25%) via bile salt hydrolase activity. *Bifidobacterium longum 1714* (PMID `30998517`, 2019, n=40) modulated MEG resting and social-stress neural oscillations tied to vitality (no behavioral effect in this small cohort). *Clostridium butyricum MIYAIRI 588* (PMID `41425719`, 2025, n=398) reduced colorectal adenoma recurrence in year-1 per-protocol analysis (ITT trend non-significant; single-blind crossover).
- **Fermented-Food Bioactives (2):** *S-Equol* (PMID `19131846`, 2009, n=134) improved menopausal and mood symptoms at 30 mg/d in equol nonproducers (one systemic rash). *Lactotripeptides IPP/VPP* (PMID `23566677`, 2013, 28 RCTs, n=1,919) lowered SBP by 1.66 mmHg and DBP by 0.76 mmHg (modest effect, heterogeneous across baseline BP and blinding).

### Key Methodological Notes & Prioritization
Highest human translational readiness sits with *Pasteurized Akkermansia muciniphila*, *L. reuteri NCIMB 30242*, *LC-Plasma*, *2'-FL*, and *IPP/VPP*. Early-stage or caveat-bearing entries (*Tributyrin*, *B. longum 1714*, *C. butyricum MIYAIRI 588*, and *2'-FL* primary endpoint) merit conservative grading until replicated in larger double-blind aging cohorts.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Tributyrin (Glyceryl Tributyrate)",
      "pmid": "41271518",
      "rationale": "Neutral short-chain fatty acid triglyceride prodrug of butyrate designed to overcome rapid colonocyte clearance of oral sodium butyrate. In a 30-day open-label human target-engagement study (n=14 Parkinson's disease patients, n=3 controls"
    },
    {
      "name": "Pasteurized Akkermansia muciniphila",
      "pmid": "31263284",
      "rationale": "EFSA-relevant next-generation postbiotic bacterium studied in a 3-month double-blind RCT of overweight/obese insulin-resistant volunteers (n=32 completers, NCT02637115)."
    },
    {
      "name": "Heat-Killed Lactococcus lactis Strain Plasma",
      "pmid": "41280892",
      "rationale": "Inactivated immunopostbiotic activating plasmacytoid dendritic cells (pDCs) for mucosal antiviral defense. A 2025 individual-participant-data meta-analysis of 8 RCTs (n=619 for pDC activation, n=555 for symptoms) showed sustained CD86"
    },
    {
      "name": "Heat-Killed Lactiplantibacillus plantarum L-137",
      "pmid": "31620886",
      "rationale": "Heat-killed postbiotic strain (historically Lactobacillus plantarum L-137) targeting immunometabolic aging and low-grade inflammation. In a 12-week double-blind RCT in 100 overweight healthy adults (10 mg/day), it increased PBMC"
    },
    {
      "name": "2'-Fucosyllactose (2'-FL)",
      "pmid": "40738103",
      "rationale": "Precision-fermented human milk oligosaccharide (HMO) acting as a selective bifidogenic prebiotic. In a 6-week RCT of 89 healthy older adults (mean age 67.3 y, NCT03690999), the primary cytokine-response endpoint was not met, but 2'-FL"
    },
    {
      "name": "Galacto-Oligosaccharides (GOS)",
      "pmid": "26218845",
      "rationale": "Selective prebiotic fiber targeting age-related declines in colonic bifidobacteria. In a 10-week double-blind crossover RCT in 40 elderly adults aged 65–80 y (B-GOS 5.5 g/day), supplementation raised faecal Bifidobacterium, Bacteroides,"
    },
    {
      "name": "Xylo-Oligosaccharides (XOS)",
      "pmid": "24661576",
      "rationale": "Low-dose bifidogenic prebiotic fiber fermented selectively in the colon with high GI tolerability. In a 21-day double-blind factorial crossover RCT in healthy adults (8 g/day), XOS increased daily bowel movements (P=0.009) without"
    },
    {
      "name": "Limosilactobacillus reuteri NCIMB 30242",
      "pmid": "22990854",
      "rationale": "Bile salt hydrolase-active probiotic strain (formerly Lactobacillus reuteri) targeting intestinal sterol absorption and cardiometabolic risk. In a 9-week multicenter double-blind RCT (n=127 hypercholesterolemic adults), capsules lowered"
    },
    {
      "name": "Bifidobacterium longum 1714",
      "pmid": "30998517",
      "rationale": "Targeted psychobiotic strain studied for gut-brain stress regulation and cognitive resilience. In a 4-week double-blind RCT in 40 healthy volunteers using magnetoencephalography, it altered resting-state theta and beta-3 oscillations"
    },
    {
      "name": "Clostridium butyricum MIYAIRI 588",
      "pmid": "41425719",
      "rationale": "Spore-forming, butyrate-producing anaerobic probiotic strain distinct from common lactic acid bacteria. In a 2-year single-blind randomized crossover trial in 398 high-risk patients with prior adenomatous polyps, year-1 ITT differences"
    },
    {
      "name": "S-Equol (Fermented Soy Isoflavone Metabolite)",
      "pmid": "19131846",
      "rationale": "Direct bacterial fermentation metabolite of soy daidzein that bypasses host equol-nonproducer status and exhibits ER-β affinity. In a 12-week double-blind RCT of 134 Japanese women (10 or 30 mg/day), 30 mg/day S-equol improved menopausal"
    },
    {
      "name": "Lactotripeptides (IPP / VPP)",
      "pmid": "23566677",
      "rationale": "ACE-inhibitory bioactive tripeptides (isoleucyl-prolyl-proline and valyl-prolyl-proline) released during lactic fermentation of milk proteins. A meta-analysis of 24 studies (28 RCTs, n=1,919 adults) demonstrated small but statistically"
    }
  ]
}
```