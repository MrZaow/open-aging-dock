<!-- task_key=atlas_expansion:otc:microbiome_postbiotics:w4 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Atlas expansion (OTC) - Postbiotics, prebiotic fibers, SCFA esters, specific probiotic strains and fermented foods (wave 4)

## Method
Each candidate was checked against atlas.json (147 entries), backlog.json (35 entries) and the 40-name existing_sample of the task file, including name variants (e.g. tributyrin and 2'-FL/GOS/XOS/Akkermansia/Plasma are already in the backlog, so they were excluded; sodium butyrate is a different compound from tributyrin, and generic "Probiotics" and "Inulin" entries do not cover strain-specific products). The task file only lists a sample of the 313 existing slugs, so a duplicate with an unlisted entry cannot be fully excluded. Every PMID below was retrieved with esearch, listed with esummary (human randomized trial publication type) and its abstract read through efetch.

## Candidates
1. **Saccharomyces boulardii CNCM I-745** (PMID 36630947): Randomized open-label pilot in 48 evaluated adults with diarrhea-predominant IBS and bacterial overgrowth: 15 days of S. boulardii CNCM I-745 plus dietary advice versus dietary advice alone; hydrogen excretion fell 41% vs 29% and the authors report an excellent safety profile.
2. **Lacticaseibacillus rhamnosus GG (LGG)** (PMID 36228569): Double-blind randomized trial in 169 middle-aged and older adults given LGG for three months; in the mild cognitive impairment subgroup, lower Prevotella and Dehalobacterium abundance correlated with improved cognitive score.
3. **Lacticaseibacillus casei strain Shirota (fermented milk)** (PMID 27208120): Double-blind placebo-controlled trial in 47 medical students under exam stress (8 weeks): the Shirota group had fewer stress-associated abdominal symptoms and higher gut-microbiota species richness than placebo.
4. **Bifidobacterium infantis 35624 (Bifidobacterium longum subsp. infantis)** (PMID 16863564): Multicenter randomized trial in 362 women with IBS: 1x10^8 cfu/day for 4 weeks beat placebo on abdominal pain and composite symptom score, while 1x10^6 and 1x10^10 cfu doses did not; no significant adverse events were recorded.
5. **Lactiplantibacillus plantarum 299v** (PMID 30388595): Double-blind randomized trial in 60 analyzed adults with major depression on an SSRI: 8 weeks of LP299v lowered plasma kynurenine and improved attention and verbal-learning scores versus placebo, with no change in TNF-alpha, IL-6, IL-1b or cortisol.
6. **Bacillus subtilis DE111** (PMID 33161737): Randomized double-blind 4-week trial in adults aged 18-65: B. subtilis DE111 was associated with lower total cholesterol (-8 mg/dl, P=0.04) and non-HDL cholesterol (-11 mg/dl, P=0.01) versus baseline; LDL and endothelial function showed only non-significant trends.
7. **Oat beta-glucan (high-molecular-weight)** (PMID 34236436): Double-blind randomized trial in 191 analyzed adults with borderline-high LDL: 3 g/day of oat beta-glucan in a beverage for 4 weeks lowered LDL cholesterol by about 6% versus control; both arms had transient GI symptoms.
8. **Konjac glucomannan** (PMID 41117955): Double-blind randomized trial of 8 weeks in elite male athletes with functional constipation: glucomannan improved PAC-SYM, PAC-QoL, bowel-movement frequency and bowel function index versus placebo and shifted gut-microbiota composition.
9. **Corn bran arabinoxylan** (PMID 38860973): Analysis of a 6-week randomized trial in adults with excess weight (25-35 g/day arabinoxylan vs cellulose): GI symptoms rose in the first three weeks then returned toward baseline, and adaptation correlated with baseline Bifidobacterium longum and acetate shifts.
10. **Kefir (fermented milk)** (PMID 30662004): Open-label randomized trial in 45 patients with inflammatory bowel disease: 400 mL/day of kefir for 4 weeks raised fecal Lactobacillus counts and, in Crohn's disease, lowered ESR and CRP and reduced bloating scores later in the trial.
11. **Microencapsulated sodium butyrate (colonic-release)** (PMID 32476236): Double-blind placebo-controlled pilot in 49 IBD patients: 2 months of microencapsulated sodium butyrate increased SCFA-producing taxa (Lachnospiraceae in UC, Butyricicoccus in CD) and improved quality of life in UC; clinical impact is stated as needing further study.

## Notes and limits
- Several trials are small, short, open-label or pilots (S. boulardii, kefir, butyrate); several come from industry-affiliated groups. These are discovery candidates, not evidence of benefit.
- Bifidobacterium breve A1 (PMID 32623402) was read but dropped because its abstract carries a 2026 erratum whose content was not read.
- Fibers (glucomannan, arabinoxylan, oat beta-glucan) caused transient GI symptoms in the abstracts read; tolerance is dose-dependent.
- Probiotics in immunocompromised or critically ill people were not assessed here.

## Submission block
```json
{
 "target": "otc",
 "candidates": [
  {
   "name": "Saccharomyces boulardii CNCM I-745",
   "pmid": "36630947",
   "rationale": "Randomized open-label pilot in 48 evaluated adults with diarrhea-predominant IBS and bacterial overgrowth: 15 days of S. boulardii CNCM I-745 plus dietary advice versus dietary advice alone; hydrogen excretion fell 41% vs 29% and the authors report an excellent safety profile."
  },
  {
   "name": "Lacticaseibacillus rhamnosus GG (LGG)",
   "pmid": "36228569",
   "rationale": "Double-blind randomized trial in 169 middle-aged and older adults given LGG for three months; in the mild cognitive impairment subgroup, lower Prevotella and Dehalobacterium abundance correlated with improved cognitive score."
  },
  {
   "name": "Lacticaseibacillus casei strain Shirota (fermented milk)",
   "pmid": "27208120",
   "rationale": "Double-blind placebo-controlled trial in 47 medical students under exam stress (8 weeks): the Shirota group had fewer stress-associated abdominal symptoms and higher gut-microbiota species richness than placebo."
  },
  {
   "name": "Bifidobacterium infantis 35624 (Bifidobacterium longum subsp. infantis)",
   "pmid": "16863564",
   "rationale": "Multicenter randomized trial in 362 women with IBS: 1x10^8 cfu/day for 4 weeks beat placebo on abdominal pain and composite symptom score, while 1x10^6 and 1x10^10 cfu doses did not; no significant adverse events were recorded."
  },
  {
   "name": "Lactiplantibacillus plantarum 299v",
   "pmid": "30388595",
   "rationale": "Double-blind randomized trial in 60 analyzed adults with major depression on an SSRI: 8 weeks of LP299v lowered plasma kynurenine and improved attention and verbal-learning scores versus placebo, with no change in TNF-alpha, IL-6, IL-1b or cortisol."
  },
  {
   "name": "Bacillus subtilis DE111",
   "pmid": "33161737",
   "rationale": "Randomized double-blind 4-week trial in adults aged 18-65: B. subtilis DE111 was associated with lower total cholesterol (-8 mg/dl, P=0.04) and non-HDL cholesterol (-11 mg/dl, P=0.01) versus baseline; LDL and endothelial function showed only non-significant trends."
  },
  {
   "name": "Oat beta-glucan (high-molecular-weight)",
   "pmid": "34236436",
   "rationale": "Double-blind randomized trial in 191 analyzed adults with borderline-high LDL: 3 g/day of oat beta-glucan in a beverage for 4 weeks lowered LDL cholesterol by about 6% versus control; both arms had transient GI symptoms."
  },
  {
   "name": "Konjac glucomannan",
   "pmid": "41117955",
   "rationale": "Double-blind randomized trial of 8 weeks in elite male athletes with functional constipation: glucomannan improved PAC-SYM, PAC-QoL, bowel-movement frequency and bowel function index versus placebo and shifted gut-microbiota composition."
  },
  {
   "name": "Corn bran arabinoxylan",
   "pmid": "38860973",
   "rationale": "Analysis of a 6-week randomized trial in adults with excess weight (25-35 g/day arabinoxylan vs cellulose): GI symptoms rose in the first three weeks then returned toward baseline, and adaptation correlated with baseline Bifidobacterium longum and acetate shifts."
  },
  {
   "name": "Kefir (fermented milk)",
   "pmid": "30662004",
   "rationale": "Open-label randomized trial in 45 patients with inflammatory bowel disease: 400 mL/day of kefir for 4 weeks raised fecal Lactobacillus counts and, in Crohn's disease, lowered ESR and CRP and reduced bloating scores later in the trial."
  },
  {
   "name": "Microencapsulated sodium butyrate (colonic-release)",
   "pmid": "32476236",
   "rationale": "Double-blind placebo-controlled pilot in 49 IBD patients: 2 months of microencapsulated sodium butyrate increased SCFA-producing taxa (Lachnospiraceae in UC, Butyricicoccus in CD) and improved quality of life in UC; clinical impact is stated as needing further study."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.