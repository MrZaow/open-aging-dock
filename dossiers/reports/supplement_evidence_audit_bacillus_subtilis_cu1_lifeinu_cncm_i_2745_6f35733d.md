<!-- task_key=supplement_evidence_audit:bacillus_subtilis_cu1_lifeinu_cncm_i_2745 | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER_3 (Preliminary Human Evidence — Inflammation / Immunity)

*Bacillus subtilis* CU1 (`CNCM I-2745`, *B. subtilis* subsp. *spizizenii*, LifeinU™ BSCU1, Lesaffre) is a spore-forming probiotic with reassuring safety data in healthy adults and exploratory innate-immune signals in seniors. However, **neither adult trial met its primary endpoint**, no placebo-controlled replication exists, and zero trials evaluate lifespan, frailty, or validated aging biomarkers—supporting **TIER_3**.

## 1. Human Clinical Evidence

| Study (PMID) | Design & Sponsor | Population & Dose | Primary Outcome | Key Secondary / Caveats |
| :--- | :--- | :--- | :--- | :--- |
| Lefevre et al., 2015 (`26640504`) | DB, placebo-controlled RCT (4 mo) | n=100 seniors (60–74 y); 2×10⁹ spores/d (4×10 d, 18 d washouts) | **NULL**: CID days 5.1±7.0 vs 6.6±7.3 (`p = 0.2015`) | Subset n=44: ↑fecal & salivary sIgA; post-hoc fewer respiratory infections |
| Mourey et al., 2024 (`39151920`, NCT05403398) | **Single-group, open-label, no placebo** (4 wk); Lesaffre | n=89 enrolled / 88 analyzed (3–6, 30–49, 65–79 y); 2×10⁹ CFU/d | **NULL**: No significant Δ fecal sIgA at 4 wk | ↑myeloid cells, monocyte CD69, type I IFN/phagocytosis genes, LPS cytokines; seniors: ↓basal IL-10, TNF-α, MIP-1α, IL-8 |
| Strauss et al., 2021 (`34200435`) | Systematic review (8 RCTs, 6 strains) | Older adults (≥60 y), acute URTI prevention | Strain-specific qualitative signal | Inconsistent significance; larger controlled RCTs needed |
| Ghosh et al., 2021 (`34557395`) | DB-PC RCT (acute diarrhea + 3-mo follow-up) | n=180 children (6 mo–5 y); *S. boulardii* CNCM I-3799 + *B. subtilis* CU-1 (+ORS/zinc) | Duration 54.16 vs 59.48 h; ≤48 h subgroup −13.84 h (`p < 0.05`) | 3-mo recurrence 15% vs 18.5% (31.02 vs 48 h, `p = 0.017`); confounded combo, pediatric |

### Critical Appraisal
- **Unreplicated sIgA**: The 2015 n=44 subset elevated fecal/salivary sIgA (`26640504`), but `NCT05403398` (`39151920`) **failed to replicate fecal sIgA** as its registered primary endpoint.
- **NCT05403398 risk of bias**: Registry metadata confirm `SINGLE_GROUP` design, `NONE` masking, and Lesaffre sponsorship. Pre–post cytokine changes lack placebo control, and reduced anti-inflammatory **IL-10** alongside TNF-α/MIP-1α/IL-8 complicates pure anti-inflammaging claims.
- **No hard aging endpoints**: No mortality, frailty, vaccine-titer, or replicated clinical infection-rate RCTs exist.

## 2. Oral Bioavailability, Gut Transit & First-Pass

Classical plasma PK (AUC, CYP450/hepatic first-pass metabolism) does not apply to live bacterial probiotics. *B. subtilis* spores resist heat, gastric acid, and bile, reaching the lower GI tract for transient mucosal/GALT interaction before fecal clearance (`21315976`). No CU1-specific human quantitative germination or fecal-recovery PK trial was found on PubMed. In healthy hosts, translocation and hepatic biotransformation do not occur.

## 3. Regulatory Limits, LiverTox & Safety

- **EFSA / NIH ULs**: No numeric UL exists for *B. subtilis* CU1 or probiotics. The species *B. subtilis* holds **EFSA QPS** status (`41583337`, *EFSA J* 2026) subject to strain-level non-toxigenicity and AMR qualifications. No dedicated FDA GRAS Notice (GRN) exists for CU1 / CNCM I-2745.
- **Strain safety (`27825987`)**: Non-hemolytic, no surfactant or in vitro toxigenic activity, antibiotic susceptibility within cutoffs. Over 40 dosing days in seniors (2×10⁹ spores/d), **no adverse changes** occurred in liver/kidney panels, CBC, hemodynamics, or vital signs.
- **LiverTox**: No monograph covers *B. subtilis* or probiotics; no intrinsic DILI signal is documented.
- **Class warning & interactions**: Rare probiotic *B. subtilis* septicemia occurred in severely immunocompromised patients (`9431982`)—**not** reported with CU1, but avoid live spores in profound immunosuppression, central-line/ICU care, or major gut-barrier injury without medical supervision. Oral broad-spectrum antibiotics reduce viability.

## 4. Evidence Needed to Upgrade

An independent, adequately powered, double-blind, placebo-controlled RCT in adults ≥60 y with a prespecified clinical primary endpoint (e.g., PCR-confirmed respiratory infection incidence, vaccine response, or validated systemic inflammation score) is needed to consider TIER_2.

```json
{
  "id": "bacillus_subtilis_cu1_lifeinu_cncm_i_2745",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Bacillus subtilis CU1 (LifeinU, CNCM I-2745)",
  "name_en": "Bacillus subtilis CU1 (LifeinU, CNCM I-2745)",
  "subtitle_fr": "Probiotique sporulé immunomodulateur ; signaux immunitaires préliminaires chez les seniors mais critères principaux non atteints",
  "subtitle_en": "Spore-forming immunomodulatory probiotic with preliminary immune signals in older adults but null primary clinical endpoints",
  "verdict_fr": "Tier 3 — Preuve clinique préliminaire : profil de tolérance favorable mais critères principaux non significatifs, sans essai répliqué.",
  "verdict_en": "Tier 3 — Preliminary clinical evidence: favorable tolerability in healthy adults, but null primary endpoints and no replicated RCT.",
  "profile_fr": "Bacillus subtilis CU1 (déposé sous CNCM I-2745, commercialisé LifeinU™ BSCU1 par Lesaffre) appartient au sous-groupe B. subtilis subsp. spizizenii (identifié par ADNr 16S, gyrB, RAPD PCR et PFGE ; PMID 27825987). C'est une bactérie Gram-positive sporulée étudiée principalement pour la modulation de l'immunité innée et muqueuse face au vieillissement immunitaire (immunosénescence) et à l'inflammation chronique de bas grade. Contrairement aux molécules pharmacologiques classiques, il agit comme agent microbien luminal transitoire plutôt que comme composé systémique. À ce jour, aucune étude humaine ne démontre d'effet sur la longévité, la fragilité, la mortalité ou des critères durs du vieillissement.",
  "profile_en": "Bacillus subtilis CU1 (deposited as CNCM I-2745; marketed as LifeinU™ BSCU1 by Lesaffre) is a characterized member of the B. subtilis complex (B. subtilis subsp. spizizenii, confirmed via 16S rDNA, gyrB, RAPD PCR, and PFGE; PMID 27825987). As a Gram-positive spore-forming bacterium, it is studied mainly for modulating innate and mucosal immunity in the context of immunosenescence and age-associated low-grade inflammation. Rather than acting as an absorbed small molecule, it functions as a transient luminal microbe interacting with gut-associated immune tissue. No human trial has evaluated lifespan, frailty, mortality, or validated hard aging endpoints.",
  "dose_form_fr": "Forme étudiée chez l'humain : spores orales vivantes de B. subtilis CU1 en gélule ou sachet, stables à la chaleur et à l'acidité gastrique (PMID 21315976). Posologie utilisée dans les deux essais adultes/seniors : 2 × 10⁹ spores (UFC)/jour, soit en cures intermittentes (4 cycles de 10 jours espacés de 18 jours de pause sur 4 mois chez les 60–74 ans ; PMID 26640504), soit en continu pendant 4 semaines (NCT05403398 ; PMID 39151920). Aucune relation dose-réponse ni aucune posologie optimale à long terme n'a été établie. Aucune limite supérieure (UL) officielle n'est fixée par l'EFSA ni par le NIH pour ce probiotique.",
  "dose_form_en": "Human studies administer oral live B. subtilis CU1 spores, which resist heat and gastric acid (PMID 21315976). Both adult/older-adult trials used 2 × 10⁹ spores (CFU)/day: either intermittently (four 10-day courses separated by 18-day washouts over 4 months in ages 60–74; PMID 26640504) or continuously for 4 weeks (NCT05403398; PMID 39151920). No human dose-response curve, optimal duration, or long-term maintenance regimen has been established. Neither EFSA nor the NIH defines a formal Tolerable Upper Intake Level (UL) for B. subtilis CU1 or probiotics in general.",
  "safety_fr": "Chez l'adulte sain et le senior immunocompétent, CU1 présente un profil de tolérance favorable : absence de résistance antibiotique dépassant les seuils réglementaires, absence d'hémolyse, de facteurs surfactants et d'activité toxigène in vitro, et aucun effet indésirable sur les bilans hépatique/rénal, l'hémogramme ou les signes vitaux après 40 jours cumulés à 2 × 10⁹ spores/jour (PMID 27825987). B. subtilis figure sur la liste QPS de l'EFSA à l'échelle de l'espèce sous réserve d'absence de toxines et de résistances acquises (PMID 41583337), sans avis GRAS (GRN) dédié à CU1 dans l'inventaire FDA. Aucune monographie LiverTox ni signal d'hépatotoxicité (DILI). Précaution de classe (hors CU1) : rares septicémies rapportées avec des probiotiques B. subtilis chez des patients sévèrement immunodéprimés (PMID 9431982). Interactions : antibiotiques oraux (baisse de viabilité) et immunosuppresseurs lourds.",
  "safety_en": "In healthy immunocompetent adults and seniors, CU1 is well tolerated: no antibiotic resistance above regulatory cutoffs, no hemolysis, surfactant production, or in vitro toxigenic activity, and no adverse shifts in liver/kidney markers, CBC, hemodynamics, or vital signs over 40 cumulative dosing days at 2 × 10⁹ spores/day (PMID 27825987). B. subtilis holds species-level EFSA QPS status subject to strain-level non-toxigenicity and AMR checks (PMID 41583337), though CU1 has no dedicated FDA GRAS Notice (GRN). No LiverTox monograph or known intrinsic DILI exists. Class-level caveat (not CU1-specific): rare probiotic B. subtilis septicemia has occurred in severely immunocompromised hosts (PMID 9431982). Interactions: broad-spectrum oral antibiotics reduce viability; avoid live microbes during severe immunosuppression without medical advice.",
  "human_evidence_fr": "Un seul essai randomisé en double aveugle contre placebo en monothérapie existe chez les 60–74 ans (n = 100, 4 mois ; PMID 26640504). Le critère principal (jours moyens d'infection courante) est non significatif : 5,1 ± 7,0 vs 6,6 ± 7,3 j (p = 0,2015). Dans le sous-groupe biologique (n = 44), CU1 augmente les IgA sécrétoires fécales et salivaires ; une analyse post-hoc y suggère moins d'infections respiratoires. L'étude NCT05403398 (n = 88 analysés, 3–6, 30–49 et 65–79 ans, 4 semaines ; PMID 39151920) est en ouvert, monobras, sans placebo (Lesaffre) : son critère principal (IgA fécales) est nul, malgré des signaux exploratoires innés (CD69, phagocytose, cytokines ex vivo) et une baisse basale d'IL-10, TNF-α, MIP-1α et IL-8 chez les seniors. Un RCT pédiatrique (n = 180 ; PMID 34557395) associe CU-1 à S. boulardii (effet non isolable).",
  "human_evidence_en": "A single standalone double-blind, placebo-controlled RCT tested CU1 in seniors aged 60–74 (n = 100, 4 mo; PMID 26640504). Its primary endpoint (mean days of common infectious disease symptoms) was null: 5.1 ± 7.0 vs 6.6 ± 7.3 days (p = 0.2015). In a predefined subset (n = 44), CU1 raised fecal and salivary sIgA, with a post-hoc drop in respiratory infection frequency. Study NCT05403398 (n = 88 analyzed, ages 3–6, 30–49, 65–79; 4 wk; PMID 39151920) was single-group, open-label, unblinded, no-placebo, and Lesaffre-sponsored: primary endpoint (fecal sIgA) was null, though exploratory assays showed innate priming (CD69, phagocytosis, LPS cytokines) and lower basal IL-10, TNF-α, MIP-1α, and IL-8 in seniors. A pediatric RCT (n = 180; PMID 34557395) combined CU-1 with S. boulardii, confounding CU1 attribution.",
  "pk_liver_fr": "Les concepts pharmacocinétiques classiques (biodisponibilité plasmatique, AUC, effet de premier passage hépatique via CYP450) ne s'appliquent pas directement à un probiotique vivant. Les spores de B. subtilis résistent au pH gastrique et aux sels biliaires, permettant un transit viable vers l'intestin grêle et le côlon où elles interagissent localement avec la muqueuse et le tissu lymphoïde associé à l'intestin (GALT) avant d'être éliminées dans les selles (PMID 21315976). Aucune étude pharmacocinétique humaine spécifique à la souche CU1 quantifiant précisément le taux de germination intestinale ou la persistance fécale n'est indexée sur PubMed. Chez le sujet sain, la souche ne franchit pas la barrière intestinale et ne subit pas de métabolisme hépatique ; dans l'essai clinique de tolérance chez les seniors (PMID 27825987), aucune altération des enzymes hépatiques ni des marqueurs rénaux n'a été observée.",
  "pk_liver_en": "Classical small-molecule pharmacokinetics (plasma bioavailability, AUC, and CYP450 hepatic first-pass metabolism) do not directly apply to live bacterial probiotics. B. subtilis spores survive gastric acid and bile, enabling viable transit into the small intestine and colon, where transient local interaction with the mucosa and gut-associated lymphoid tissue (GALT) precedes fecal clearance (PMID 21315976). No CU1-specific human quantitative spore-germination or fecal-persistence PK trial was identified in PubMed. In healthy immunocompetent hosts, the organism remains luminal without systemic absorption or hepatic biotransformation. Consistent with the absence of hepatotoxic burden, clinical safety monitoring in older adults (2 × 10⁹ spores/day for 40 cumulative days; PMID 27825987) showed no undesirable changes in liver or kidney function markers.",
  "pmids": [
    "39151920",
    "26640504",
    "27825987",
    "34200435",
    "34557395",
    "21315976",
    "9431982",
    "41583337"
  ],
  "refs": [
    {
      "label": "PubMed — Lefevre et al., 2015 (Elderly RCT, PMID 26640504)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26640504/"
    },
    {
      "label": "PubMed — Mourey et al., 2024 (NCT05403398, PMID 39151920)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39151920/"
    },
    {
      "label": "PubMed — Lefevre et al., 2017 (Safety, PMID 27825987)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27825987/"
    },
    {
      "label": "ClinicalTrials.gov — NCT05403398 (Single-Group Study)",
      "url": "https://clinicaltrials.gov/study/NCT05403398"
    },
    {
      "label": "EFSA Journal — QPS List Update 2026 (e9823)",
      "url": "https://doi.org/10.2903/j.efsa.2026.9823"
    },
    {
      "label": "NCBI LiverTox — Drug-Induced Liver Injury Database",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
    }
  ]
}
```