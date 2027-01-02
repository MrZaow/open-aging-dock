<!-- task_key=supplement_evidence_audit:scutellaria_lateriflora_extract | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: *Scutellaria lateriflora* Extract (American Skullcap)

**Verdict: `TIER_3` (Limited / Preliminary Human Evidence)** | **Category:** `brain`

## 1. Executive Appraisal
*Scutellaria lateriflora* L. (American skullcap; aerial parts) differs from *S. baicalensis* (Chinese skullcap; root). Despite traditional nervine use, **no human aging, longevity-biomarker trials, or meta-analyses exist**. Human RCT evidence consists of one unreplicated 2025 sleep trial, one 2014 mood trial null on its primary anxiety endpoint, one small 2003 acute anxiety study, and one confounded gingivitis combination trial.

## 2. Human Clinical Trials (Verified PubMed)
- **Primary insomnia — PMID `40362800` (Di Minno et al., *Nutrients* 2025, `ISRCTN12126820`):** Single-center, DB-PC **crossover** RCT (**n = 66** Caucasian adults, 18–70 y, mean ~44±15 y), **400 mg/day** dried hydroethanolic aerial-part extract (**10% baicalin**, BlueCALM®, 40 mg baicalin/day) vs placebo, 56 days/period (28-day washout). **PSQI** fell 13.0±2.9 → 9.5±3.5 (Δ −3.5) vs placebo worsening 11.5±3.0 → 13.3±3.0 (Δ +1.8; LMM p<0.001). Total sleep time rose (5.0→6.2 h), sleep efficiency improved (71.3%→80.3%), SOL score fell (2.3→1.5), and VAS improved (2.8→1.7); zero adverse events. **Limits:** single-center, Caucasian-only, subjective scales only (no PSG/actigraphy), baseline imbalance with `measure×treatment×order` carryover (p<0.001), unusual placebo deterioration, one author employed by CEINGE-Biotecnologie Avanzate, and **no independent replication**.
- **Mood & anxiety — PMID `23878109` (Brock et al., *Phytother Res* 2014):** DB-PC crossover RCT (**n = 43** healthy adults; 81% BAI≤15), **350 mg × 3/day (1,050 mg/day)** × 2 wk/arm. Primary anxiety (BAI) was **null vs placebo (p=0.191)** with carryover (p=0.049) and baseline imbalance (p=0.022). POMS Total Mood Disturbance fell from baseline on skullcap (p<0.001) vs placebo (p=0.072).
- **Acute anxiety — PMID `12652886` (Wolfson & Hoffmann, *Altern Ther Health Med* 2003):** Small DB-PC study reporting acute anxiolytic effects (abstract lacks exact n, dose, and p-values).
- **Gingivitis combo — PMID `38542772` (Di Minno et al., *Nutrients* 2024):** RCT (**n = 60**, 3 mo) of gum combining *S. lateriflora* + *Cistus × incanus* improved QGBI, MGI, OH-15, VAS, and CGI-S (p<0.001 to 0.038); confounded by co-ingredient (same group as `40362800`).
- **Reviews & preclinical context:** Reviews (`17562566`, `23653088`, `32739568`) deem anxiety evidence preliminary. In *Drosophila* (`41516334`, 2026), extracts improved mobility (baicalin) and sleep fragmentation (wogonin) without extending lifespan.

## 3. Oral Bioavailability & First-Pass Metabolism
**No dedicated human PK trial** exists for standardized *S. lateriflora* extract. In vitro gastroduodenal digestion caused significant losses (p<0.0001) of major polyphenols (`38338331`); simulated oral digestion preserved them better (`37174364`). In Caco-2 and PAMPA assays, **only oroxylin A glucuronide and oroxylin A** crossed efficiently, showing poor passive permeability of polar glycosides (e.g., baicalin). Human plasma method work on skullcap flavones (`27022718`) notes low free baicalein exposure due to **extensive first-pass glucuronidation** into baicalin.

## 4. Regulatory Limits, Liver Safety & Interactions
- **EFSA / NIH ODS:** **No Tolerable Upper Intake Level (UL)** and **no EFSA health claim**. Registered regionally as a traditional relaxing botanical (e.g., Italian Health Ministry notification #164522 cited in `40362800`).
- **Hepatotoxicity (HILI) & Adulteration:** Historical cases often reflected **germander (*Teucrium canadense* / *T. chamaedrys*) adulteration** (`21773734`, `20922946`). Skullcap is listed among frequently reported HILI herbs across 936 pooled cases (`34307603`; 10.4% mortality is pooled across all herbs, not skullcap alone). A **2023 case report (`38223420`)** described biopsy-confirmed **drug-induced autoimmune hepatitis** linked to North American skullcap (no rechallenge; editorial `38495279`). *S. baicalensis* has separate cholestatic DILI reports (`22855699`). A verified LiverTox likelihood score was not retrievable via API (NCBI HTML gated).
- **Interactions:** No human DDI trials. Caution with **CNS depressants** (benzodiazepines, Z-drugs, opioids, alcohol); avoid in **hepatic/autoimmune disease, pregnancy, or lactation**.

## 5. Rationale for `TIER_3`
The 2025 sleep signal (`40362800`) warrants independent multicenter replication using objective sleep endpoints (actigraphy/PSG), human PK profiling, and MS authentication excluding *Teucrium* spp. Until then, *S. lateriflora* remains **`TIER_3`**, not a validated aging intervention.

```json
{
  "id": "scutellaria_lateriflora_extract",
  "tier": 3,
  "category": "brain",
  "name_fr": "Extrait de Scutellaria lateriflora",
  "name_en": "Scutellaria lateriflora Extract",
  "subtitle_fr": "Scutellaire d'Amérique : signal préliminaire sur le sommeil et l'humeur, mais preuves cliniques limitées, biodisponibilité faible et vigilance hépatique (adultération / HILI).",
  "subtitle_en": "American skullcap: preliminary signal for sleep and mood, but limited clinical replication, poor polyphenol stability, and liver safety caveats (adulteration / HILI).",
  "verdict_fr": "Preuves humaines limitées et préliminaires (Tier 3). Aucun essai clinique de longévité ou de biomarqueurs du vieillissement n'est disponible, ni aucune méta-analyse. Un seul essai croisé récent (2025, n=66) rapporte une amélioration du sommeil subjectif (PSQI) sous 400 mg/j d'extrait standardisé à 10 % de baicaline, mais il reste monocentrique, non répliqué et marqué par un effet de rémanence significatif. L'essai croisé de 2014 sur l'humeur (n=43) a échoué sur son critère principal d'anxiété (BAI, p=0,191). Entre stabilité digestive médiocre, risque d'adultération par des germandrées hépatotoxiques (Teucrium) et un cas isolé d'hépatite auto-immune médicamenteuse (2023), la balance bénéfice-risque reste incertaine.",
  "verdict_en": "Limited, preliminary human evidence (Tier 3). No human longevity trials, aging-biomarker studies, or meta-analyses exist. One recent crossover RCT (2025, n=66) reported improved subjective sleep (PSQI) with 400 mg/day of extract standardized to 10% baicalin, but it is single-center, unreplicated, exclusively Caucasian, and affected by a significant carryover/order effect. An earlier crossover trial on mood (2014, n=43) missed its primary anxiety endpoint (BAI, p=0.191). Combined with poor simulated gastrointestinal polyphenol stability, historical hepatotoxic germander (Teucrium) adulteration risk, and a 2023 case report of drug-induced autoimmune hepatitis, clinical utility remains tentative and requires quality-verified extracts.",
  "profile_fr": "Plante herbacée nord-américaine (Lamiaceae), la scutellaire latériflore est traditionnellement utilisée comme calmant nerveux contre l'anxiété légère et l'insomnie. Ses parties aériennes concentrent des flavones (baicaline, baicaléine, wogonine, oroxyline A, scutellarine), des acides phénoliques et de petites quantités de GABA et de glutamine. À ne pas confondre avec Scutellaria baicalensis (scutellaire chinoise, racine), dont le profil phytochimique et le dossier d'hépatotoxicité diffèrent. Les effets biologiques décrits (modulation du sommeil, humeur, inhibition in vitro du cortisol) restent surtout exploratoires : en modèle drosophile (2026), l'extrait éthanolique a réduit la fragmentation du sommeil et amélioré la mobilité sans prolonger la durée de vie.",
  "profile_en": "A North American perennial herb (Lamiaceae), American skullcap is traditionally used as a mild nervine for nervous tension and sleeplessness. Its aerial parts contain flavones (baicalin, baicalein, wogonin, oroxylin A, scutellarin), phenolic acids, and minor amounts of GABA and glutamine. It should not be confused with Scutellaria baicalensis (Chinese skullcap root), which differs in phytochemistry and hepatotoxicity history. Proposed mechanisms include modulation of sleep-wake balance, mood, and in vitro cortisol suppression in H295R cells, though human causal confirmation is lacking. In a 2026 Drosophila model, extracts improved age-related mobility and sleep fragmentation without extending lifespan.",
  "dose_form_fr": "Aucune dose officielle EFSA ou NIH ODS n'est établie. Les essais cliniques humains ont utilisé : 400 mg/j d'extrait hydroéthanolique sec des parties aériennes standardisé à 10 % de baicaline (soit 40 mg/j de baicaline) pendant 56 jours pour l'insomnie primaire légère à modérée (PMID 40362800) ; ou 350 mg × 3/j (1 050 mg/j) pendant 2 semaines sur l'humeur chez des volontaires sains (PMID 23878109). Une étude sur la gingivite a testé 2 gommes à mâcher/j associant S. lateriflora et Cistus × incanus (PMID 38542772). Privilégier uniquement un extrait botanique authentifié (spectrométrie de masse/HPLC excluant Teucrium spp.) et standardisé en baicaline ; les formes gastro-résistantes sont suggérées in vitro pour limiter la dégradation digestive.",
  "dose_form_en": "No official EFSA or NIH ODS dose or upper limit is established. Human RCTs tested: 400 mg/day of dried hydroethanolic aerial-part extract standardized to 10% baicalin (40 mg/day baicalin) for 56 days in mild-to-moderate primary insomnia (PMID 40362800); or 350 mg three times daily (1,050 mg/day) for 2 weeks in healthy volunteers for mood (PMID 23878109). A gingivitis trial used two chewing gums/day combining S. lateriflora with Cistus × incanus (PMID 38542772). Because of Teucrium adulteration history, only third-party chemically authenticated extracts (HPLC/MS) standardized for marker flavones should be considered; gastroresistant formulations are hypothesized in vitro to reduce gastric/duodenal polyphenol loss.",
  "safety_fr": "Aucune limite supérieure (UL) ni allégation de santé EFSA/NIH ODS n'existe. Dans l'essai de 56 jours à 400 mg/j (n=66), aucun effet indésirable n'a été signalé. Toutefois, la vigilance hépatique s'impose : des cas d'hépatotoxicité (HILI) impliquent historiquement une adultération par des germandrées hépatotoxiques (Teucrium canadense / T. chamaedrys, PMID 21773734), et une revue systématique (936 cas HILI toutes plantes confondues, PMID 34307603) cite la scutellaire parmi les herbes les plus fréquemment rapportées. Un cas d'hépatite auto-immune médicamenteuse a été attribué en 2023 à la scutellaire nord-américaine seule (PMID 38223420). Prudence théorique avec les sédatifs (benzodiazépines, alcool, hypnotiques) et absence de données cliniques sur les interactions CYP, la grossesse, l'allaitement ou les maladies hépatiques/auto-immunes.",
  "safety_en": "No EFSA or NIH ODS Tolerable Upper Intake Level (UL) or authorized health claim exists. Zero adverse effects were reported over 56 days at 400 mg/day (n=66). However, liver safety requires caution: historical skullcap HILI cases frequently stemmed from adulteration with hepatotoxic germander (Teucrium canadense/T. chamaedrys; PMID 21773734), and a systematic review of 936 all-herb HILI cases lists skullcap among the most frequently reported implicated botanicals (PMID 34307603). Notably, a 2023 case report documented drug-induced autoimmune hepatitis attributed to North American skullcap supplement use (PMID 38223420). Avoid combining with CNS depressants (benzodiazepines, Z-drugs, alcohol) due to potential additive sedation; dedicated human CYP interaction, pregnancy, lactation, and liver-disease safety trials are absent.",
  "human_evidence_fr": "Trois essais en monothérapie et un combiné sont indexés. En 2025, un essai croisé en double aveugle (n=66, 18–70 ans, insomnie primaire légère à modérée, 400 mg/j × 56 j, washout 28 j, PMID 40362800) a amélioré le PSQI (13,0±2,9 à 9,5±3,5 vs 11,5±3,0 à 13,3±3,0 placebo ; p<0,001), le sommeil total (5,0 à 6,2 h) et l'efficacité (71,3 à 80,3 %). Limites : monocentrique, subjectif, aggravation sous placebo et rémanence significative (p<0,001). En 2014 (n=43, 1 050 mg/j × 2 sem., PMID 23878109), le critère principal BAI était non significatif (p=0,191 ; rémanence p=0,049), malgré une baisse du POMS (p<0,001 vs p=0,072). Un essai de 2003 a rapporté un effet anxiolytique aigu (PMID 12652886), et une gomme combinée avec Cistus × incanus (n=60, 2024, PMID 38542772) a réduit la gingivite sans isoler l'effet propre de la plante.",
  "human_evidence_en": "Three monotherapy trials and one combination trial are indexed. A 2025 double-blind crossover RCT (n=66 Caucasian adults, 18–70 y, mild-to-moderate primary insomnia, 400 mg/day × 56 days, 28-day washout, PMID 40362800) lowered PSQI (13.0±2.9 to 9.5±3.5 vs placebo 11.5±3.0 to 13.3±3.0; p<0.001), raising sleep time (5.0→6.2 h) and efficiency (71.3%→80.3%). Limits: single-center, subjective endpoints, placebo worsening, and carryover bias (p<0.001). In 2014 (n=43, 1,050 mg/day × 2 weeks, PMID 23878109), primary BAI anxiety was null vs placebo (p=0.191; carryover p=0.049), though POMS mood improved from baseline (p<0.001 vs p=0.072). A 2003 study noted acute anxiolytic effects (PMID 12652886); a 2024 gum with Cistus × incanus (n=60, PMID 38542772) improved gingivitis (confounded by co-ingredient).",
  "pk_liver_fr": "Aucun essai pharmacocinétique humain dédié n'existe pour l'extrait standardisé de S. lateriflora. In vitro, la digestion gastro-duodénale simulée d'un extrait hydroéthanolique réduit de façon hautement significative (p<0,0001) ses polyphénols majeurs (PMID 38338331). Sur modèles de perméabilité intestinale, seuls l'oroxyline A glucuronide (cellules Caco-2) et l'oroxyline A (PAMPA) ont franchi la barrière, suggérant une très faible biodisponibilité passive des glycosides polaires comme la baicaline. Dans le plasma humain (études générales sur les flavones de Scutellaria), la baicaléine circule à faible concentration en raison d'un premier passage intestinal et hépatique massif par glucuronoconjugaison vers la baicaline. La toxicité hépatique rapportée reste rare mais documentée : substitution par Teucrium spp. hépatotoxique et cas isolé d'hépatite auto-immune attribué à S. lateriflora (PMID 38223420).",
  "pk_liver_en": "No dedicated human pharmacokinetic trial exists for standardized S. lateriflora extract. In vitro simulated gastric, duodenal, and gastroduodenal digestions significantly degraded (p<0.0001) the extract's main bioactive polyphenols (PMID 38338331). Across permeability assays on duodenal-digested extract, only oroxylin A glucuronide (Caco-2 transwells) and oroxylin A (PAMPA lipid membrane) crossed efficiently, highlighting poor passive absorption of polar glycosides such as baicalin. Broader human plasma work on skullcap flavones indicates extensive first-pass metabolism converting baicalein into its major glucuronide metabolite (baicalin), leaving low free parent concentrations. A verified LiverTox likelihood score could not be retrieved directly via API in this audit; however, peer-reviewed reports document Teucrium adulteration risk and a 2023 autoimmune hepatitis case linked to S. lateriflora (PMID 38223420).",
  "pmids": [
    "40362800",
    "23878109",
    "38542772",
    "12652886",
    "38338331",
    "38223420",
    "34307603",
    "21773734"
  ],
  "refs": [
    {
      "label": "Di Minno et al. (2025) Nutrients — Sleep crossover RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40362800/"
    },
    {
      "label": "Brock et al. (2014) Phytother Res — Mood crossover RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23878109/"
    },
    {
      "label": "Di Minno et al. (2024) Nutrients — Gingivitis combo RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38542772/"
    },
    {
      "label": "Buccato et al. (2024) Molecules — Bioaccessibility & Caco-2",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38338331/"
    },
    {
      "label": "Thakral et al. (2023) World J Hepatol — Autoimmune HILI case",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38223420/"
    },
    {
      "label": "Ballotin et al. (2021) World J Clin Cases — HILI review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34307603/"
    }
  ]
}
```