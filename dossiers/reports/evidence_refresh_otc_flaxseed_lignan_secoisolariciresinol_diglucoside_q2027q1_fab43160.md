<!-- task_key=evidence_refresh:otc:flaxseed_lignan_secoisolariciresinol_diglucoside:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Review (90-Day Watch): Flaxseed Lignan SDG (`otc`)

**Verdict: CONFIRMED — Tier 3 remains accurate.**

#### 1. Baseline Coverage Check
All six existing citations were verified live via NCBI PubMed `esummary.fcgi`: `32312713` (2020 Phase IIB breast cancer risk biomarker RCT), `28922068` (2017 older-adult inflammation trial), `38799144` (2024 May *J Clin Biochem Nutr* double-blind parallel RCT of 60 mg/day SDG for 12 weeks, n=36/group, UMIN000046202, lowering LDL-C p=0.049 and total cholesterol p=0.020 in men—not women—with borderline LDL-C 120–139 mg/dL), `23094144` (2012 T2DM lignan complex trial), `31175806` (2019 colonic transcriptomics/microbiome trial), and `32575611` (2020 bile-acid crossover RCT). The primary recent isolated-SDG human trial (`38799144`) is already indexed.

#### 2. Pre-Fetched 2024–2026 PubMed Evidence
None of the three pre-fetched records represent new human clinical trials altering efficacy or safety conclusions:
- **`41750824` (2026 Feb 10, *Foods*):** Kimchi fermentation-driven detoxification and antioxidant quality study of flaxseed; food-chemistry/processing scope only.
- **`40597493` (2025 Oct, *Food Res Int*):** Preclinical mouse hyperuricemia model; oral SDG (300 mg/kg) lowered uric acid by 75.37 ± 4.05%, suppressed hepatic XOD expression, modulated renal/intestinal urate transporters (ABCG2, OAT1, GLUT9, URAT1), inhibited TLR4/NF-κB, and altered gut microbiota. Mechanistic interest only; no human translation yet.
- **`38407005` (2024 Aug 15, *J Sci Food Agric*):** In vitro flaxseed lignan biotransformation via *Lactiplantibacillus plantarum* β-glucosidase catalysis and fermentation; non-clinical.

#### 3. Additional Live-Verified PubMed Literature (2024–2026)
Targeted NCBI PubMed searches (`esearch`/`esummary`/`efetch`) surfaced several relevant records outside `current_pmids`:
- **`39572875` (2024 Jan 1, *Endocr Regul*, Randomized Controlled Trial):** Double-blind, randomized, placebo-controlled crossover study (n=16 older adults with well-controlled T2DM) evaluating apolipoprotein E (APOE) genotype responsiveness to flaxseed lignan complex (FLC). Genotype 3/4 showed a significant diastolic blood pressure drop versus 2/4 and 3/3 and a downward systolic BP trend, but an unfavorable downward HDL-C trend; genotype 3/3 showed an upward trend in LDL apolipoprotein B oxidation (LDL-Box); 2/4 showed no benefit. Exploratory and underpowered (n=16), so it adds nuance on inter-individual variability rather than justifying a tier change.
- **`41377590` (2025, *Front Aging*, Review):** Mini-review of 48 publications (2015–2025) on natural estrogen-optimization strategies in aging women; notes flaxseed lignans reduce perimenopausal symptoms and reiterates dosing and genetic-variability evidence gaps.
- **`38992480` (2024 Sep, *Complement Ther Med*):** Updated systematic review and meta-analysis of flaxseed supplementation (whole seed, oil, and lignans) on anthropometric indices; pooled across non-SDG-specific formulations and therefore insufficient to promote isolated SDG above Tier 3.
- **`39364521` (2024 Sep, *Cureus*):** Single-blind placebo-controlled RCT of whole flaxseed powder (10 g/day, 3 months) in perimenopausal women; not isolated SDG.
- **Additional preclinical signals (non-tier-moving):** `38257189` (2024 Jan 18, *Nutrients*, mouse paracetamol-induced hepatotoxicity protection at 800 mg/kg/d), `42581697` (2026, *Am J Chin Med*, cell/ovariectomized rat model of SDGP plus linusorb on menopausal endpoints), and `41429619` (2025 Dec 20, *Nan Fang Yi Ke Da Xue Xue Bao*, offspring rat CKD model).

#### 4. Safety & Regulatory Watch
Web review found no active FDA safety alerts, hepatotoxicity warnings, or EFSA bans/restrictions targeting SDG or flaxseed lignan extracts in 2024–2026. Existing phytoestrogen precautions (pregnancy/lactation, hormone-sensitive contexts) and observation of exploratory lipid heterogeneity by APOE genotype (`39572875`) remain prudent.

#### 5. Rationale for Adding `new_pmids`
Four verified, non-duplicate PMIDs are recommended for linkage: `39572875` (human FLC crossover RCT, APOE stratification), `41377590` (2025 aging-women review), `38992480` (2024 flaxseed meta-analysis), and `40597493` (2025 isolated-SDG preclinical uric-acid/microbiome paper). No isolated-SDG Phase III trial, standalone meta-analysis, or regulatory alert warrants changing Tier 3.

```json
{
  "new_pmids": [
    "39572875",
    "41377590",
    "38992480",
    "40597493"
  ]
}
```