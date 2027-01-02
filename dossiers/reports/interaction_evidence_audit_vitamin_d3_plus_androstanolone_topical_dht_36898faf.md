<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_androstanolone_topical_dht | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Androstanolone (Topical DHT)

### Verdict & Classification
- **Classification**: `CAUTION` (severity **2/4** — mild-to-moderate monitoring caution; **not** a contraindication).
- **Direct pair evidence**: **0 PubMed records** directly evaluating co-administration of cholecalciferol (vitamin D3) with transdermal androstanolone / dihydrotestosterone (DHT) gel.
- **Clinical framing**: Androstanolone is a prescription-only, non-aromatizable, non-5α-reducible androgen. Any decision to combine or adjust OTC vitamin D3 alongside prescription DHT must be made exclusively in discussion with the prescribing physician (endocrinologist or urologist) or pharmacist.

### Pharmacokinetic Assessment (PK)
- **Transdermal DHT pathway**: Percutaneous DHT gel bypasses gastrointestinal absorption and first-pass hepatic metabolism. In healthy older men (n=25; 16, 32, or 64 mg/day of 0.7% hydroalcoholic gel; PMID 9709942), serum DHT reached steady state by day 2–3, raising 24-hour day-14 AUC 6.0-, 6.9-, and 16.1-fold above baseline while suppressing endogenous testosterone AUC to 75%, 56%, and 36% of baseline, respectively (with parallel declines in estradiol). DHT is inactivated predominantly via 3α-hydroxysteroid dehydrogenases (yielding 5α-androstane-3α,17β-diol and 3β-diol; PMID 21079217) followed by UGT-mediated glucuronidation rather than primary CYP3A4 oxidation.
- **Vitamin D3 pathway**: Cholecalciferol undergoes hepatic 25-hydroxylation and renal 1α-hydroxylation, with inactivation primarily via CYP24A1 and a clinically confirmed secondary CYP3A4 contribution (gain-of-function *CYP3A4* p.I301T accelerates 1,25-dihydroxyvitamin D oxidation and causes vitamin D-dependent rickets type 3; PMID 29461981).
- **PK interaction conclusion**: Because transdermal DHT bypasses intestinal CYP3A4/P-gp first-pass extraction and does not rely on CYP3A4 as its dominant systemic clearance pathway, **no clinically significant direct PK interaction** is expected with standard nutritional vitamin D3 intake.

### Pharmacodynamic Assessment (PD) & Clinical Evidence
- **No proven androgenic synergy**: A 2026 PRISMA systematic review and meta-analysis of RCTs (PROSPERO CRD420261365005; PMID 42451097) found no clear effect of vitamin D supplementation on total testosterone (11 comparisons; MD 0.47 nmol/L, 95% CI −0.50 to 1.44; I² = 24.1%), SHBG (MD 0.27 nmol/L), free androgen index (MD −0.37), or calculated free testosterone (MD −0.0096 nmol/L), with low to very low GRADE certainty. Thus, adding vitamin D3 should not be expected to meaningfully augment endogenous androgen status.
- **Bone-axis mismatch (key caution)**: Two reports from the same 24-month RCT cohort in healthy men >50 years (n=114; 70 mg/day transdermal DHT gel vs placebo; PMID 21079217 and PMID 24751323) showed persistent suppression of LH, FSH, testosterone, and **estradiol**, leading to a **−1.4% reduction in spinal bone mineral density (95% CI 0.6%–2.3%, P < 0.001)** without hip BMD loss. While vitamin D3 supports calcium homeostasis, it **cannot replace estradiol signaling** or be assumed to prevent selective-estrogen-deficiency spinal bone loss.
- **Prostate & hematologic RCT signals**: Transdermal DHT did not increase total or central prostate volume or PSA relative to placebo across 3-month (PMID 11549629), 6-month (PMID 11932266), and 24-month (PMID 21079217) RCTs. However, DHT consistently increased hemoglobin and hematocrit (43.5% to 45.8% over 6 months, P < 0.001, PMID 11932266; +7% hemoglobin and 8 discontinuations for asymptomatic elevated hematocrit in PMID 21079217) and raised serum creatinine (+9%, PMID 21079217). Separately, a 6-month RCT in men >50 years with mild/asymptomatic BPH **without exogenous DHT** (n=108; 50,000 IU vitamin D3 every 2 weeks vs placebo; PMID 33213976) reported lower mean prostate volume and PSA and greater IPSS reduction in the vitamin D3 arm (P < 0.001); relevance during exogenous DHT therapy remains untested.

### Physician/Pharmacist Discussion Points
- Confirm whether vitamin D3 supplementation is indicated based on measured serum **25(OH)D** and **calcium**, avoiding unmonitored high-dose intake (hypercalcemia risk).
- Maintain routine prescription androgen surveillance under medical care: **hemoglobin/hematocrit**, **estradiol**, **serum creatinine**, **PSA/prostate evaluation**, and **spinal DXA bone mineral density** during prolonged therapy.
- Do not rely on OTC vitamin D3 as a substitute for bone-density evaluation or estradiol-mediated skeletal protection during non-aromatizable DHT therapy.

### Evidence Limitations
All conclusions derive from separate trials of transdermal DHT and oral vitamin D3 plus human CYP3A4 genetics. No human pharmacokinetic or randomized safety study has directly evaluated concurrent administration.

```json
{
  "id": "vitamin_d3_plus_androstanolone_topical_dht",
  "pair_a": "Vitamin D3",
  "pair_b": "Androstanolone (Topical DHT)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Androstanolone (DHT topique)",
  "name_en": "Vitamin D3 + Androstanolone (Topical DHT)",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe prouvée ; vigilance osseuse, biologique et absence d'essai combiné",
  "subtitle_en": "No proven direct pharmacokinetic interaction; bone-density, lab-monitoring, and evidence-gap caution",
  "verdict_fr": "Prudence modérée (niveau 2/4), sans contre-indication documentée. Aucune étude clinique n'évalue l'association directe vitamine D3 + gel de DHT. Aucune interaction pharmacocinétique directe majeure n'est attendue, mais l'androstanolone (non aromatisable) supprime l'estradiol et réduit la densité minérale osseuse rachidienne, un effet que la vitamine D3 seule ne compense pas. L'utilisation conjointe relève exclusivement d'un suivi médical (prescripteur ou pharmacien).",
  "verdict_en": "Moderate caution (severity 2/4), with no documented contraindication. No human clinical trial has evaluated co-administered vitamin D3 and topical DHT gel. No major direct pharmacokinetic clash is expected, but non-aromatizable DHT suppresses estradiol and reduces spinal bone mineral density—an effect vitamin D3 alone does not offset. Combined use warrants physician or pharmacist oversight only.",
  "mechanism_fr": "Voies métaboliques majoritairement distinctes : la DHT transdermique contourne l'absorption digestive et le premier passage hépatique (état d'équilibre atteint en 2 à 3 jours). Elle est surtout inactivée par les 3α-hydroxystéroïde déshydrogénases (en 5α-androstane-3α,17β-diol et 3β-diol) puis conjuguée par glucuronidation (UGT), sans dépendance majeure au CYP3A4 intestinal. La vitamine D3 est activée via 25-hydroxylation hépatique et 1α-hydroxylation rénale, et inactivée par CYP24A1 avec contribution du CYP3A4. Sur le plan pharmacodynamique, aucun essai ne montre de synergie directe. En revanche, la DHT exogène freine l'axe gonadotrope (LH, FSH, testostérone) et l'estradiol, favorisant une perte osseuse rachidienne que l'axe calcium-vitamine D ne remplace pas.",
  "mechanism_en": "Metabolic pathways are largely distinct: transdermal DHT bypasses gastrointestinal absorption and first-pass hepatic extraction (reaching steady state in 2–3 days). It is primarily inactivated by 3α-hydroxysteroid dehydrogenases (to 5α-androstane-3α,17β-diol and 3β-diol) followed by UGT-mediated glucuronidation, rather than major CYP3A4 clearance. Vitamin D3 undergoes hepatic 25-hydroxylation and renal 1α-hydroxylation, with catabolism via CYP24A1 and a verified human CYP3A4 contribution. Pharmacodynamically, no trial proves additive synergy. Conversely, exogenous DHT suppresses LH, FSH, testosterone, and estradiol, driving selective estrogen deficiency and spinal bone loss that calcium/vitamin D signaling alone cannot substitute for.",
  "clinical_evidence_fr": "PubMed recense 0 essai direct vitamine D3 + DHT topique. Pour le gel de DHT seul, la PK (n=25, PMID 9709942) montre une ASC DHT ×6,0 à ×16,1 à J14 (16–64 mg/j), avec testostérone endogène abaissée à 36–75 %. Trois ECR (3, 6 et 24 mois : PMID 11549629, 11932266, 21079217) rapportent une hausse de l'hémoglobine/hématocrite (43,5 % à 45,8 % à 6 mois ; 8 arrêts à 24 mois), créatinine +9 %, sans hausse prostatique ni PSA face au placebo. À 24 mois (n=114, même cohorte dans PMID 21079217 et 24751323), la DMO rachidienne baisse de 1,4 % (p<0,001). Pour la vitamine D3 seule, une méta-analyse 2026 (PMID 42451097) ne trouve aucun effet net sur la testostérone totale (DM 0,47 nmol/L ; certitude faible), et un ECR HBP sans DHT (n=108, PMID 33213976) montre volume prostatique, PSA et IPSS moindres.",
  "clinical_evidence_en": "PubMed lists 0 direct trials of vitamin D3 plus topical DHT. For DHT gel alone, PK data (n=25, PMID 9709942) show 6.0- to 16.1-fold day-14 DHT AUC increases (16–64 mg/day) with endogenous testosterone AUC falling to 36–75%. Three RCTs (3, 6, and 24 mo: PMID 11549629, 11932266, 21079217) show higher hemoglobin/hematocrit (43.5% to 45.8% at 6 mo; 8 discontinuations at 24 mo), creatinine +9%, and no excess prostate-volume or PSA growth vs placebo. Over 24 mo (n=114, same cohort in PMID 21079217 and 24751323), spinal BMD fell 1.4% (p<0.001). For vitamin D3 alone, a 2026 meta-analysis (PMID 42451097) showed no clear effect on total testosterone (MD 0.47 nmol/L; low certainty), and a 6-mo mild-BPH RCT without DHT (n=108, PMID 33213976) showed lower prostate volume, PSA, and IPSS vs placebo.",
  "guidance_fr": "Ne jamais initier, ajuster ni arrêter la vitamine D3 ou un gel d'androstanolone sans en discuter avec le médecin prescripteur (endocrinologue ou urologue) ou le pharmacien. L'androstanolone est un médicament de prescription nécessitant un suivi médical dédié : hémoglobine/hématocrite, estradiol, créatinine, PSA et surveillance prostatique, ainsi qu'une ostéodensitométrie (DXA) rachidienne lors d'un usage prolongé. Ne pas compter sur la vitamine D3 pour corriger la baisse d'estradiol ni pour amplifier l'effet androgénique. Éviter les mégadoses non surveillées (risque d'hypercalcémie) et faire évaluer le statut 25(OH)D et la calcémie avant toute supplémentation.",
  "guidance_en": "Do not start, adjust, or stop vitamin D3 or prescription androstanolone gel without discussing it with your prescribing physician (endocrinologist or urologist) or pharmacist. Androstanolone is a prescription-only androgen requiring physician-led monitoring: hemoglobin/hematocrit, estradiol, serum creatinine, PSA/prostate assessment, and spinal bone mineral density (DXA) during long-term exposure. Do not rely on vitamin D3 to prevent estradiol-deficiency bone loss or to boost androgen effects. Avoid unmonitored high-dose vitamin D3 due to hypercalcemia risk, and discuss baseline 25(OH)D and serum calcium testing with your clinician.",
  "pmids": [
    "21079217",
    "24751323",
    "11549629",
    "11932266",
    "9709942",
    "42451097",
    "33213976",
    "29461981"
  ],
  "refs": [
    {
      "label": "Idan et al. (2010) Ann Intern Med — 24-mo topical DHT RCT (prostate, spinal BMD, hematocrit)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21079217/"
    },
    {
      "label": "Wang et al. (1998) JCEM — Pharmacokinetics of percutaneous DHT gel (16-64 mg/d)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9709942/"
    },
    {
      "label": "Kunelius et al. (2002) JCEM — 6-mo transdermal DHT RCT in aging men",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11932266/"
    },
    {
      "label": "Paez-Allendes et al. (2026) Nutrients — Vitamin D & androgens meta-analysis of RCTs",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42451097/"
    },
    {
      "label": "Zendehdel et al. (2021) Clin Nutr — Vitamin D3 RCT in mild BPH (no exogenous DHT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33213976/"
    },
    {
      "label": "Roizen et al. (2018) J Clin Invest — CYP3A4-mediated vitamin D metabolite inactivation",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29461981/"
    }
  ]
}
```