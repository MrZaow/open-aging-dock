<!-- task_key=generics_evidence_audit:meclofenoxate_age_related_memory_loss | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Meclofenoxate (Age-Related Memory Loss) — TIER_3

> **Doctor-Discussion Summary Only (`rx: true`)**: Review of published human data for an off-patent, historically Rx-only agent. **Not** personal dosing advice or self-medication guidance.

## 1. Regulatory & Off-Label Status
- **US (FDA)**: Not approved (`0` DailyMed SPLs; absent from openFDA `drugsfda`).
- **EU / France**: Formerly registered Rx drug (Lucidril / Helfergin); absent from current French BDPM search listings. Classified as an **unauthorized food/dietary supplement ingredient** in the EU (PMID 37357012).
- **Select Jurisdictions**: Approved as Rx generic in China for acute indications (traumatic stupor/cataphora, alcohol poisoning, neonatal anoxia, pediatric enuresis; PMID 18840370), **not** cognitive aging.
- **Anti-Doping (WADA)**: **Prohibited in-competition** as a stimulant; screened via urinary 4-chlorophenoxyacetic acid (4-CPA), which overlaps with chlorphenesin preservative and herbicide exposure (PMID 39708528).

## 2. Landmark Human Clinical Evidence
Evidence for cognitive aging rests on **small, dated, pre-CONSORT trials** with **no modern confirmatory RCT in >30 years**:
- **Marcer & Hopkins (1977, *Age Ageing*, PMID 329662)**: Double-blind study in fit elderly subjects; reported improved long-term memory consolidation and subjective alertness without affecting other memory domains (abstract omits `n` and dose).
- **Pék et al. (1989, *Arch Gerontol Geriatr*, PMID 2506844)**: Double-blind RCT (`n = 50`, mean age 77 y, moderate dementia, DSM-III Cat. 1 / ICD 299). After a 2-week placebo run-in, oral centrophenoxine **2 g/day** (`2 × 2` Helfergin 500 mg) vs placebo × 8 weeks (4 dropouts). Semi-quantitative NAI scores improved in **48% vs 28%** (no modern CI/p-value in abstract).
- **Fülöp et al. (1990, *Arch Gerontol Geriatr*, PMID 15374499)**: Companion report (`n = 50` RCT) showing **+2.2–2.5% intracellular water** (radioisotope) alongside lipids/hormones.
- **Popa et al. (1994, *Arch Gerontol Geriatr*, PMID 18649860)**: Parallel double-blind trial (`n = 63`, mild-to-moderate SDAT, 3 months, **no placebo arm**): Antagonic-Stress (containing meclofenoxate) outperformed meclofenoxate alone on SCAG/SASG/WMS/WAIS (ANCOVA).
- **Cochrane Review (Tammenmaa-Aho et al., 2018, PMID 29553158)**: 14 small RCTs (5–60 patients, 1976–2014) of cholinergic drugs (incl. meclofenoxate) for tardive dyskinesia showed **very low-quality** evidence (`RR 0.89`, 95% CI `0.65–1.23`; 4 RCTs, 27 patients); no routine clinical role.
- **Pipeline**: Only `NCT03961087` on ClinicalTrials.gov (meclofenoxate + CoQ10, hepatic encephalopathy, status `UNKNOWN`).

## 3. Observed Trial Regimens (Informational Only — NOT Dosing Advice)
- **Dementia RCTs (1989–1990)**: Oral centrophenoxine HCl `2 g/day` (`500 mg × 4`) × 8 weeks (PMID 2506844, 15374499).
- **PK RCT (2008)**: Single fasted oral `200 mg` capsule vs tablet (PMID 18840370).
- **Anti-doping test (2023)**: Single oral `250 mg` (PMID 37735938).
- **Review summary**: Malík & Tlustoš (2022, PMC9415189) cite `500–2,000 mg/day` historically.

## 4. Pharmacokinetics & Metabolism
Rapidly hydrolyzed oral prodrug yielding **4-CPA** and **deanol** (→ deanol-N-oxide); parent drug is **undetectable in plasma and urine** (PMID 18840370, 39708528). In `n = 24` healthy Chinese males (200 mg), capsule and tablet met FDA bioequivalence on plasma 4-CPA (90% CI: `Cmax` `95.7–122.9%`, `AUC0–∞` `97.8–111.7%`). Urinary 4-CPA peaked at `36,287–39,769 ng/mL` at `3–10 h` (PMID 39708528); deanol-N-oxide peaked at `115 µg/mL` post-250 mg (PMID 37735938). Modern FDA/EMA-grade terminal half-life, hepatic clearance, and renal adjustment thresholds are **unestablished**.

## 5. Safety, Contraindications & Lab Monitoring
- **Adverse Effects**: Generally mild short-term (dizziness, restlessness, insomnia, nausea, headache, often at high doses; `0` AEs after single 200 mg, PMID 18840370). Chronic geriatric safety (>3 months) is unproven.
- **Precautions**: Caution with seizure disorders, CNS hyperexcitability, pregnancy/lactation, and frail polymedicated older adults (limited modern DDI data).
- **Monitoring (physician-supervised contexts)**: CBC, **eGFR/creatinine**, **electrolytes (K+)**, **AST/ALT**, **fasting lipids**, and **HbA1c** (aligned with PK tolerability panels in PMID 18840370 plus routine geriatric surveillance).

## 6. Verdict: `TIER_3`
Faint legacy RCT signals without modern replication, validated effect sizes, or FDA/EU cognitive approval—plus EU supplement bans and WADA in-competition prohibition—support `TIER_3` (not recommended for routine off-label prevention).

```json
{
  "id": "meclofenoxate_age_related_memory_loss",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Méclofénoxate (centrophénoxine)",
  "name_en": "Meclofenoxate (centrophenoxine)",
  "subtitle_fr": "Ancien nootrope cholinergique — mémoire liée à l'âge (données datées)",
  "subtitle_en": "Legacy cholinergic nootropic — age-related memory loss (dated trials)",
  "verdict_fr": "Preuves faibles et anciennes (Niveau 3) — Essais randomisés petits et datés (1977–1994), aucune réplication moderne, non approuvé FDA / interdit en compétition (AMA).",
  "verdict_en": "Weak, legacy evidence (Tier 3) — Small, dated RCTs (1977–1994), no modern replication, not FDA-approved, WADA-prohibited in-competition.",
  "profile_fr": "Le méclofénoxate (chlorhydrate de centrophénoxine, ANP 235) est une prodrogue ester associant l'acide 4-chlorophénoxyacétique (4-CPA, auxine synthétique) et le diméthylaminoéthanol (déanol/DMAE). Étudié depuis les années 1960 comme nootrope cholinergique et piégeur supposé de radicaux libres membranaires (hypothèse membranaire du vieillissement), il cible théoriquement la consolidation mnésique et la lipofuscine neuronale. Historiquement commercialisé sur ordonnance en Europe (ex. Lucidril, Helfergin), il n'est pas approuvé par la FDA, est absent des recherches actuelles dans la BDPM française et figure parmi les médicaments anciennement enregistrés et non autorisés comme complément alimentaire dans l'UE (PMID 37357012). Il reste autorisé sur ordonnance dans certains pays (ex. Chine pour indications aiguës), hors usage longévité.",
  "profile_en": "Meclofenoxate (centrophenoxine hydrochloride, ANP 235) is an ester prodrug combining 4-chlorophenoxyacetic acid (4-CPA, a synthetic auxin) and dimethylaminoethanol (deanol/DMAE). Investigated since the 1960s as a cholinergic nootropic and putative membrane free-radical scavenger under the membrane hypothesis of aging, it was historically marketed by prescription in Europe (e.g., Lucidril, Helfergin). It has no FDA drug approval (0 DailyMed entries), is absent from current French BDPM search listings, and is classified as a previously registered drug and unauthorized food/dietary supplement ingredient in the EU (PMID 37357012). It remains approved as a prescription generic in select jurisdictions (e.g., China for acute indications such as traumatic stupor, alcohol poisoning, neonatal anoxia, and pediatric enuresis), not for healthy brain aging.",
  "dose_form_fr": "Synthèse strictement informative (aucune posologie personnelle) : dans les essais historiques publiés, les schémas oraux observés utilisaient des comprimés de chlorhydrate de centrophénoxine jusqu'à 2 g/jour (2 × 2 comprimés de 500 mg d'Helfergin 500) pendant 8 semaines chez des résidents âgés déments (PMID 2506844, 15374499). Une étude pharmacocinétique/bioéquivalence moderne chez l'adulte sain a évalué une dose orale unique de 200 mg (gélule vs comprimé, PMID 18840370) ; une étude exploratoire antidopage a testé 250 mg (PMID 37735938). La revue de Malík & Tlustoš (2022) rapporte une plage historique de 500 à 2 000 mg/jour. Aucune formulation ni dose de prévention cognitive n'est validée par la FDA ou l'EMA.",
  "dose_form_en": "Informational summary only (NOT personal dosing advice): historical clinical trials evaluated oral centrophenoxine hydrochloride tablets at 2 g/day (2 x 2 tablets of Helfergin 500 mg) for 8 weeks in institutionalized older adults with moderate dementia (PMID 2506844, 15374499). A modern single-dose PK/bioequivalence crossover RCT in healthy adults tested 200 mg orally (capsule vs tablet, PMID 18840370); an exploratory anti-doping study evaluated 250 mg (PMID 37735938). Malík & Tlustoš (2022) cite a historical daily range of 500–2,000 mg/day. No standardized formulation or regimen is approved by the FDA or EMA for age-related memory loss or longevity.",
  "safety_fr": "Discussion médicale uniquement (aucune automédication). Effets indésirables décrits dans les revues (souvent à forte dose) : agitation, insomnie, vertiges, nausées, céphalées (Nutrients 2022 ; 0 événement indésirable après 200 mg unique, PMID 18840370). Les essais anciens étaient trop courts et petits (n≤63, ≤3 mois) pour établir la tolérance chronique. Précautions : prudence devant un stimulant nootrope en cas de risque épileptique, d'hyperexcitabilité du SNC, de grossesse/allaitement ou de polymédication gériatrique (faute de RCP FDA/EMA récent). Statut antidopage : stimulant interdit en compétition par l'AMA/WADA (PMID 39708528). Suivi biologique discuté avec un médecin : NFS, DFGe/créatinine, ionogramme (dont K+), transaminases (ASAT/ALAT), lipides et HbA1c.",
  "safety_en": "Physician-supervised discussion only (never self-medicate). Adverse effects reported in reviews (often dose-related) include restlessness, insomnia, dizziness, nausea, and headache (Nutrients 2022; 0 AEs after single 200 mg dose, PMID 18840370). Historical trials were too small and short (n≤63, ≤3 months) to establish chronic safety. Precautions: given CNS-stimulant classification and lack of modern FDA/EMA labeling, use caution with seizure disorders, CNS hyperexcitability, pregnancy/lactation, and polypharmacy in frail older adults. Critical sport warning: prohibited in-competition as a stimulant by WADA (PMID 39708528). Baseline/follow-up monitoring discussed with a clinician: CBC, eGFR/creatinine, electrolytes (incl. K+), AST/ALT, fasting lipids, and HbA1c.",
  "human_evidence_fr": "Preuves humaines presque exclusivement issues d'essais petits et pré-CONSORT. Marcer & Hopkins (1977, Age Ageing, PMID 329662) ont mené une étude en double aveugle chez des seniors en bonne santé suggérant une meilleure consolidation mnésique à long terme et plus de vigilance subjective. Pék et al. (1989, n=50, 4 sorties, âge moyen 77 ans, démence modérée, PMID 2506844) : 2 g/j × 8 sem. vs placebo → amélioration mnésique (NAI) chez 48 % vs 28 % (mesure semi-quantitative, sans IC ni p-value publiés dans le résumé) ; Fülöp et al. (1990, PMID 15374499) : +2,2–2,5 % d'eau intracellulaire. Popa et al. (1994, n=63, 3 mois, sans placebo, PMID 18649860) : complexe Antagonic-Stress supérieur au méclofénoxate seul. Aucun ECR cognitif confirmatoire depuis plus de 30 ans.",
  "human_evidence_en": "Human evidence rests almost entirely on small, pre-CONSORT trials. Marcer & Hopkins (1977, PMID 329662) reported better long-term memory consolidation and subjective alertness in fit elderly subjects under double-blind conditions. Pék et al. (1989, n=50, 4 dropouts, mean age 77 y, moderate dementia, PMID 2506844) tested 2 g/day vs placebo for 8 weeks: 48% vs 28% improved on NAI memory scoring (semi-quantitative, no CI/p-value in abstract); Fülöp et al. (1990, PMID 15374499) noted +2.2–2.5% intracellular water. Popa et al. (1994, n=63, 3 mo, no placebo arm, PMID 18649860) found a multi-ingredient formula outperformed meclofenoxate alone. Cochrane 2018 (PMID 29553158) judged cholinergic drugs very low-quality for tardive dyskinesia. No modern confirmatory cognitive RCT exists (>30 y gap).",
  "pk_liver_fr": "Le méclofénoxate agit comme prodrogue rapidement hydrolysée après ingestion orale en deux métabolites principaux : l'acide 4-chlorophénoxyacétique (4-CPA) et le déanol (DMAE, oxydé en déanol-N-oxyde). La molécule mère est indétectable dans le plasma humain et l'urine (PMID 18840370, 39708528). Une étude croisée chez 24 hommes chinois sains (200 mg unique à jeun, PMID 18840370) a démontré la bioéquivalence gélule/comprimé via le dosage plasmatique du 4-CPA (IC 90 % des ratios log-transformés Cmax 95,7–122,9 %, ASC0-∞ 97,8–111,7 %). En antidopage, le 4-CPA urinaire culmine à 36 287–39 769 ng/mL entre 3 et 10 h (PMID 39708528 ; déanol-N-oxyde Cmax 115 µg/mL après 250 mg, PMID 37735938). Les paramètres modernes complets (demi-vie exacte, adaptation hépatique ou rénale) et les données d'hépatotoxicité chronique ne sont pas établis par un RCP FDA/EMA actuel.",
  "pk_liver_en": "Meclofenoxate is a prodrug rapidly hydrolyzed after oral dosing into 4-chlorophenoxyacetic acid (4-CPA) and deanol (DMAE, further oxidized to deanol-N-oxide). Intact parent drug is undetectable in human plasma and urine (PMID 18840370, 39708528). In a 2-period randomized crossover study of 24 healthy Chinese adult males (single fasted 200 mg dose, PMID 18840370), capsule and tablet formulations met FDA bioequivalence criteria based on plasma 4-CPA (90% CIs: Cmax 95.7–122.9%, AUC0-infinity 97.8–111.7%). Urinary 4-CPA peaks at 36,287–39,769 ng/mL at 3–10 h post-dosing (PMID 39708528); urinary deanol-N-oxide peaked at 115 µg/mL after 250 mg in an exploratory volunteer (PMID 37735938). Comprehensive modern PK metrics (exact terminal half-life, hepatic/renal dose-adjustment thresholds) and chronic hepatotoxicity profiles are not established by any current FDA/EMA label.",
  "pmids": [
    "329662",
    "2506844",
    "15374499",
    "18649860",
    "18840370",
    "29553158",
    "37357012",
    "39708528"
  ],
  "refs": [
    {
      "label": "PubMed — Pék et al. (1989) Dementia RCT (n=50)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2506844/"
    },
    {
      "label": "PubMed — Marcer & Hopkins (1977) Elderly Memory Trial",
      "url": "https://pubmed.ncbi.nlm.nih.gov/329662/"
    },
    {
      "label": "PubMed — Zou et al. (2008) Human PK Bioequivalence RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18840370/"
    },
    {
      "label": "PMC — Malík & Tlustoš (2022) Nootropics Review",
      "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9415189/"
    },
    {
      "label": "PubChem — Meclofenoxate (CID 4039)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Meclofenoxate"
    },
    {
      "label": "ClinicalTrials.gov — NCT03961087 (Meclofenoxate + CoQ10)",
      "url": "https://clinicaltrials.gov/study/NCT03961087"
    }
  ]
}
```