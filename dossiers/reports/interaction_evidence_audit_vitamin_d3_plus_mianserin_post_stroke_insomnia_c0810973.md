<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_mianserin_post_stroke_insomnia | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Verdict
**Classification:** `CAUTION` | **Severity:** `2 / 4` (low-to-moderate monitoring precaution; **not** a contraindication)

No major drug-supplement interaction is confirmed between **vitamin D3 (cholecalciferol)** and **mianserin** at standard nutritional intakes, and no human trial has evaluated their combined use for **post-stroke insomnia**. A low-grade `CAUTION` rating (rather than `NEUTRAL` or `SYNERGY`) reflects four evidence-grounded factors:
1. An isolated, unreplicated 1984 *Lancet* report noting an aberration in vitamin D metabolism during mianserin treatment (`PMID 6143887`).
2. A biologically plausible—though minor/theoretical for mianserin—nuclear-receptor pathway whereby active calcitriol (`1,25(OH)₂D₃`) activates VDR to induce `CYP3A4` (and modestly `CYP2B6`/`CYP2C9`) in human hepatocytes (`PMID 11991950`).
3. Unproven additive sleep efficacy: RCT data for vitamin D3 alone on insomnia symptoms are conflicting (`PMID 35268051` vs `PMID 34881361`).
4. High clinical vulnerability of post-stroke patients taking prescription mianserin alongside cardiovascular co-medications.

### Pharmacokinetic Assessment (CYP / Transport / Absorption)
- **Mianserin disposition:** Cleared mainly via **CYP2D6** (stereoselective 8-hydroxylation of `S(+)`-mianserin) and **CYP1A2** (N-demethylation, `S(+)`-N-oxidation), with secondary **CYP3A4** and minor `CYP2B6`/`CYP2C19` roles in vitro (`PMID 8764331`; stereoselective CYP2D6 link in `PMID 8062494`). A 2025 TDM cohort (n=474) confirmed strong CYP2D6 sensitivity: **+80%** higher C/D ratio in poor metabolizers and **+45%** in intermediate metabolizers vs normal metabolizers (p<0.001, `PMID 40010695`).
- **Vitamin D3 & VDR-CYP interplay:** Active `1,25(OH)₂D₃` transactivates ER6/DR3/DR4 motifs on `CYP3A4` (and less so `CYP2B6`/`CYP2C9`) in primary human hepatocytes (`PMID 11991950`). Because cholecalciferol is **not** a potent CYP2D6 or CYP1A2 inhibitor/inducer, routine intakes are unlikely to cause major shifts in mianserin exposure.
- **Absorption:** No intestinal chelation occurs; fat-soluble vitamin D3 absorption depends on dietary lipids rather than dose spacing from mianserin.

### Clinical Evidence Audit
- **Direct pair evidence:** One historical correspondence (`PMID 6143887`, Lo Cascio et al., *Lancet* 1984; no PubMed abstract, cited in a 2014 *Drugs Aging* review on drug-vitamin D evidence gaps, `PMID 24385337`). No modern DDI study or RCT replicates it. The pre-fetched hit (`PMID 16003943`, Csaba & Inczefi-Gonda 2005) is a rat-weaning liver glucocorticoid receptor study and was **excluded** from human evidence weighting.
- **Mianserin in post-stroke insomnia:** In a double-blind RCT of 100 acute ischemic stroke patients (60 mg/day mianserin vs placebo, 1 year + 6-month follow-up), insomnia affected 68% at admission and 49% at 18 months; mianserin accelerated HAMD insomnia recovery (2-month score: 1.3 vs 0.8, p=0.02, `PMID 12499712`). Its companion report showed no prevention of post-stroke depression or functional outcome gain (`PMID 10201422`).
- **Vitamin D3 & sleep:** In 301 acute ischemic stroke patients, lowest-quartile admission `25(OH)D` predicted poor 1-month PSQI sleep quality (adjusted OR 6.199, 95% CI 2.066–18.600, `PMID 35938109`). A meta-analysis pooling 3 RCTs reported improved PSQI scores (MD −2.33, 95% CI −3.09 to −1.57, p<0.001, `I²=0%`, moderate certainty, `PMID 35268051`), whereas a 4-month RCT in 189 vitamin D-insufficient adults (100,000 IU bolus + 20,000 IU/week vs placebo) found **no** significant improvement in insomnia symptoms, sleep duration, or daytime sleepiness (`PMID 34881361`).

### Safety & Clinical Framing (Physician/Pharmacist Discussion Only)
Adding OTC vitamin D3 to prescribed mianserin requires **physician or pharmacist review**—never self-initiated high-dose use or individualized dosing changes. Key checks: baseline `25(OH)D`, calcium, and renal function; post-stroke co-medications (thiazide diuretics and hypercalcemia risk, CYP3A4-metabolized statins, corticosteroids); the **EFSA 2023 adult UL** of **100 µg VDE/day (4,000 IU/day)** from all sources (persistent hypercalciuria endpoint, `PMID 37560437`); and intrinsic mianserin monitoring (rare reversible agranulocytosis/neutropenia presenting as fever, sore throat, or mouth ulcers, plus sedation, orthostatic hypotension, and falls).

```json
{
  "id": "vitamin_d3_plus_mianserin_post_stroke_insomnia",
  "pair_a": "Vitamin D3",
  "pair_b": "Mianserin (Post-Stroke Insomnia)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Miansérine (insomnie post-AVC)",
  "name_en": "Vitamin D3 + Mianserin (Post-Stroke Insomnia)",
  "subtitle_fr": "Aucune interaction majeure confirmée, mais données combinées absentes, signal métabolique ancien (1984) et contexte post-AVC fragile.",
  "subtitle_en": "No confirmed major interaction, but no combined trials, an unreplicated 1984 metabolic report, and high-risk post-stroke context.",
  "verdict_fr": "Prudence modérée (niveau 2/4), sans contre-indication. Aucune interaction pharmacocinétique majeure n'est démontrée entre cholécalciférol et miansérine aux apports usuels, mais aucun essai clinique humain n'a évalué l'association dans l'insomnie post-AVC. La prudence repose sur un signal historique isolé d'anomalie du métabolisme de la vitamine D sous miansérine (Lancet 1984, non répliqué), une régulation théorique de CYP3A4/CYP2B6 par le récepteur VDR et le profil de risque élevé de la miansérine chez le patient post-AVC. Toute supplémentation relève d'une discussion médecin/pharmacien.",
  "verdict_en": "Low-to-moderate caution (severity 2/4), not a contraindication. No major pharmacokinetic interaction is confirmed between cholecalciferol and mianserin at standard intakes, yet no human trial has tested the combination for post-stroke insomnia. Precaution stems from an isolated, unreplicated 1984 Lancet report of altered vitamin D metabolism during mianserin therapy, theoretical VDR-mediated CYP3A4/CYP2B6 induction, and mianserin's intrinsic safety risks in post-stroke patients. Discuss any co-use with a physician or pharmacist.",
  "mechanism_fr": "La miansérine est éliminée surtout par le CYP2D6 (8-hydroxylation stéréosélective de l'énantiomère S(+) ; ratio C/D accru de +80 % chez les métaboliseurs lents et +45 % chez les intermédiaires) et par le CYP1A2 (N-déméthylation, N-oxydation). Le CYP3A4 et le CYP2B6 y contribuent de façon secondaire. Le cholécalciférol (vitamine D3) est activé en calcitriol (1,25(OH)₂D₃), ligand du récepteur VDR capable d'induire in vitro CYP3A4 (et faiblement CYP2B6/CYP2C9) dans les hépatocytes humains primaires. Toutefois, la vitamine D3 n'inhibe ni n'induit fortement le CYP2D6 ou le CYP1A2 : aux doses nutritionnelles, l'impact clinique sur l'exposition à la miansérine reste donc faible et théorique. Aucun antagonisme direct d'absorption ni chélation n'est attendu.",
  "mechanism_en": "Mianserin is cleared predominantly via CYP2D6 (stereoselective 8-hydroxylation of S(+)-mianserin; C/D ratio 80% higher in CYP2D6 poor metabolizers and 45% higher in intermediate metabolizers) and CYP1A2 (N-demethylation and N-oxidation), with secondary contributions from CYP3A4 and minor CYP2B6/CYP2C19 pathways. Cholecalciferol (vitamin D3) is converted to active calcitriol (1,25(OH)₂D₃), which activates VDR and can transcriptionally induce CYP3A4 (and modestly CYP2B6/CYP2C9) in primary human hepatocytes. Because vitamin D3 does not strongly inhibit or induce CYP2D6 or CYP1A2, standard replacement intakes are unlikely to cause major mianserin PK shifts; any VDR-CYP3A4 effect remains theoretical. No chelation or absorption conflict is expected.",
  "clinical_evidence_fr": "Aucune étude clinique interventionnelle n'a testé l'association vitamine D3 + miansérine dans l'insomnie post-AVC. Le seul signal direct est une correspondance du Lancet (1984, sans résumé PubMed ni réplication moderne) décrivant une aberration du métabolisme de la vitamine D sous miansérine. Séparément, un essai randomisé en double aveugle post-AVC ischémique (n=100, miansérine 60 mg/j) a montré une récupération plus rapide des scores d'insomnie à 2 mois (p=0,02), mais sans effet démontré sur la récupération fonctionnelle globale. Pour la vitamine D, une faible 25(OH)D à l'admission s'associe à un mauvais sommeil à 1 mois (n=301 ; OR 6,20) et une méta-analyse de 3 ECR note une baisse du score PSQI (DM −2,33 ; p<0,001), mais un autre ECR (n=189) ne retrouve aucune amélioration de l'insomnie.",
  "clinical_evidence_en": "No human interventional trial has evaluated combined vitamin D3 plus mianserin in post-stroke insomnia. The sole direct publication is an unreplicated 1984 Lancet correspondence (no PubMed abstract) reporting an aberration in vitamin D metabolism during mianserin treatment. Separately, a double-blind RCT in acute ischemic stroke (n=100, mianserin 60 mg/day) showed faster improvement in Hamilton insomnia scores at 2 months (1.3 vs 0.8, p=0.02), though without overall stroke functional benefit. For vitamin D, low admission 25(OH)D correlated with poor 1-month post-stroke sleep quality (n=301; adjusted OR 6.20), and a 3-RCT meta-analysis showed reduced PSQI scores (MD −2.33, p<0.001), yet a 4-month RCT (n=189) found no improvement in insomnia symptoms.",
  "guidance_fr": "Décision réservée au médecin ou au pharmacien uniquement (aucune auto-médication ni conseil posologique individuel). Avant d'associer une vitamine D3 en vente libre à la miansérine post-AVC, faire vérifier le bilan biologique (25(OH)D, calcémie, fonction rénale) et les co-médications fréquentes après AVC (diurétiques thiazidiques : risque d'hypercalcémie ; statines métabolisées par CYP3A4 ; corticoïdes). Respecter le plafond de sécurité EFSA 2023 pour l'adulte (limite supérieure tolérable : 100 µg/j, soit 4 000 UI/j toutes sources confondues) sauf suivi médical spécifique. Sous miansérine, maintenir la vigilance prescrite : risque de neutropénie/agranulocytose (fièvre, angine, ulcérations buccales), sédation diurne, hypotension orthostatique et chutes.",
  "guidance_en": "Physician or pharmacist discussion only (no self-initiation or individualized dosing advice). Before adding OTC vitamin D3 to prescribed mianserin after stroke, review serum 25(OH)D, calcium, kidney function, and concurrent post-stroke therapies (e.g., thiazide diuretics with hypercalcemia risk, CYP3A4-metabolized statins, or corticosteroids). Avoid exceeding the EFSA 2023 adult tolerable upper intake level (100 µg/day or 4,000 IU/day from all sources) unless medically supervised. Because mianserin carries intrinsic risks—particularly in older or post-stroke adults—follow clinician monitoring for bone marrow suppression/agranulocytosis warning signs (fever, sore throat, mouth ulcers), residual sedation, orthostatic hypotension, and falls.",
  "pmids": [
    "6143887",
    "12499712",
    "40010695",
    "8764331",
    "11991950",
    "35938109",
    "35268051",
    "34881361"
  ],
  "refs": [
    {
      "label": "Lo Cascio et al. (1984) Lancet — Vitamin D metabolism during mianserin",
      "url": "https://pubmed.ncbi.nlm.nih.gov/6143887/"
    },
    {
      "label": "Palomäki et al. (2003) Cerebrovasc Dis — Mianserin in post-stroke insomnia RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12499712/"
    },
    {
      "label": "Hole & Molden (2025) Basic Clin Pharmacol Toxicol — CYP2D6 & mianserin TDM",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40010695/"
    },
    {
      "label": "Drocourt et al. (2002) J Biol Chem — VDR regulates CYP3A4/2B6/2C9",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11991950/"
    },
    {
      "label": "Abboud (2022) Nutrients — Vitamin D supplementation & sleep meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35268051/"
    },
    {
      "label": "EFSA NDA Panel (2023) EFSA J — Vitamin D adult UL (100 µg / 4,000 IU/day)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```