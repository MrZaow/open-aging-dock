<!-- task_key=supplement_evidence_audit:heat_killed_lactococcus_lactis_plasma_lc_plasma | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER_3 (Emerging Immune Postbiotic; Unproven for Human Aging)

Heat-killed *Lactococcus lactis* subsp. *lactis* JCM 5805 (**LC-Plasma** / **IMMUSE**) is a non-viable bacterial postbiotic developed by Kirin Holdings. Rather than colonizing the gut, inactivated cells are sampled across the intestinal epithelium to stimulate plasmacytoid dendritic cells (pDCs) and type I interferon immunity. Short-term immune data are promising, yet **no human RCTs test aging, lifespan, healthspan, or older-adult immunosenescence**, and **every key human trial and the 2025 meta-analysis carry Kirin Holdings funding or employee authorship**.

### 1. Human RCTs & Meta-Analysis

- **2025 IPD Meta-Analysis — PMID 41280892** (*Front Immunol* 16:1696989; UMIN000054706): 8 eligible RCTs in healthy adults (IPD from 7, report data from 1). Across `n = 619`, LC-Plasma preserved pDC markers vs placebo (**CD86 SMD = 0.37**, 95% CI 0.17–0.57; **HLA-DR SMD = 0.47**, 95% CI 0.21–0.73). Across `n = 555`, days/28 d fell modestly for **cough (MD = −0.69 d**, 95% CI −1.24 to −0.14) and **feverishness (MD = −0.26 d**, 95% CI −0.52 to −0.0038). *COI: 3 Kirin employees.*
- **Mild COVID-19 DB-RCT (PLATEAU) — PMID 41138036** (*Infect Dis Ther* 2025; jRCTs071210097; `n = 100`, 14 d, Omicron BA.1): **Primary endpoint missed** (change in total 8-symptom score NS vs placebo). Secondary outcomes favored LC-Plasma for earlier viral-load drop at day 4 (*p* < 0.001), higher pDCs at day 8 (*p* = 0.0498), and smell/taste recovery at day 13 (*p* = 0.030). Mild AEs in 3/51 (5.9%): diarrhea, cough-variant asthma, urticaria. *COI: Kirin funded & co-authored.*
- **Athletes, Schoolchildren & High-Exposure Cohorts**:
  - **PMID 30071871** (*J Int Soc Sports Nutr* 2018; `n = 51` male athletes, 13 d, 1×10¹¹ cells/d): Higher CD86 MFI (*p* = 0.013); fewer URTI days (39/338 vs 56/312, *p* = 0.028) and sneeze/runny nose days (*p* = 0.032).
  - **PMID 37049594** (*Nutrients* 2023; `n = 37`, 14 d, 1×10¹¹ cells/d): Higher CD86, fewer fatigue days, lower post-exercise LF/HF autonomic ratio.
  - **PMID 35276914** (*Nutrients* 2022; Vietnamese schoolchildren, 1×10¹¹ cells/d): Lower URID/GID absenteeism (OR = 0.57, *p* = 0.004) and fever days (OR = 0.58, *p* = 0.001); funder drafted manuscript.
  - **PMID 42188850** (*Trop Med Infect Dis* 2026; Vietnamese HCWs, 4 wk): Fewer fever and fatigue days; higher PBMC MxA (ISG) expression.
  - **PMID 34960061** (*Nutrients* 2021; `n = 320` Malaysians, 8 wk): No drop in DENV exposure or symptomatic ratio; fewer self-reported fever/myalgia/arthralgia days.
- **Skin & Preclinical Aging**: Two DB-RCTs (`n = 70` each, 8 wk) reported skin microbiome stability with CLDN1/CLDN12/BD3 upregulation (**PMID 34683350**), and antimicrobial-peptide/skin-score gains without tight-junction changes (**PMID 33803200**). **Aging/lifespan data are preclinical only**: SAMP6 mice (**PMID 29605632**) had improved 82-week survival and fewer altered hepatocellular foci; SAMP1/SAMP10 (**PMID 29964182**) showed lower senescence scores.

### 2. Oral Bioavailability, Uptake & First-Pass Metabolism

Standard plasma PK (Cmax, AUC, CYP450 first-pass) **does not apply** to intact heat-killed bacteria. Non-viable LC-Plasma cells undergo localized sampling via Peyer's patch microfold (M) cells into gut-associated lymphoid tissue (GALT). Mechanistic work (**PMID 42964843**, *iScience* 2026) shows strain-specific **BDCA2-dependent phagocytosis** by human pDCs leading to endosomal **TLR9** activation and IFN-α induction, with minimal portal translocation across an intact barrier.

### 3. Regulatory Limits, LiverTox & Interactions

- **EFSA / FDA & ULs**: No official **EFSA or NIH UL** exists for heat-killed *L. lactis* postbiotics. *Lactococcus lactis* holds species-level **EFSA QPS** status (2026 update, EFSA J 24(1):9823; DOI `10.2903/j.efsa.2026.9823`), separate from EU Novel Food review for heat-killed strains; US status is **self-affirmed GRAS** (no FDA-notified GRN UL).
- **High-Dose Safety**: Kato et al. 2018 (DOI `10.4236/fns.2018.94032`, *non-PubMed-indexed*) tested **250 mg/day** (≈5× standard 50 mg / 1×10¹¹ cells/d) for 4 weeks in a DB-RCT with no clinically meaningful adverse changes in physical, hematologic, renal, urinary, or liver markers.
- **LiverTox & Interactions**: Not listed as a DILI agent in NIH LiverTox; no hepatotoxicity signal. Because it activates pDC/type I IFN pathways, **theoretical pharmacodynamic caution** applies in **IFN-driven autoimmune disease** (e.g., SLE, autoimmune hepatitis) and with **immunosuppressants**. No CYP450 interactions are documented.

### 4. Bottom Line

Single-sponsor dominance, lack of independent replication, null PLATEAU primary endpoint, modest effect sizes (<1 d/month), short durations (≤8 wk), and **zero human aging trials** warrant **TIER_3**.

```json
{
  "id": "heat_killed_lactococcus_lactis_plasma_lc_plasma",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Lactococcus lactis Plasma inactivé (LC-Plasma)",
  "name_en": "Heat-Killed Lactococcus lactis Plasma (LC-Plasma)",
  "subtitle_fr": "Postbiotique ciblant les cellules dendritiques plasmacytoïdes (pDC) ; essais courts sponsorisés, aucune preuve clinique sur le vieillissement humain.",
  "subtitle_en": "Postbiotic targeting plasmacytoid dendritic cells (pDCs); short-term industry-funded trials, no clinical evidence for human aging.",
  "verdict_fr": "TIER 3 — Preuves humaines émergentes pour le soutien immunitaire inné à court terme (activation des pDC et légère baisse des jours de toux ou de fébricule), mais insuffisantes pour le vieillissement en bonne santé. L’essai multicentrique COVID-19 léger (PLATEAU) a manqué son critère principal, les effets cliniques restent modestes (<1 jour/mois), l’ensemble des essais clés et la méta-analyse 2025 sont financés par Kirin Holdings sans réplication indépendante, et les données de longévité reposent uniquement sur des souris SAMP.",
  "verdict_en": "TIER 3 — Emerging human evidence for short-term innate immune support (pDC activation and modest reduction in cough/feverishness days), but insufficient for healthy aging. The multicenter mild COVID-19 RCT (PLATEAU) missed its primary endpoint, clinical effect sizes are modest (<1 day/month), all key trials and the 2025 meta-analysis carry Kirin Holdings funding without independent replication, and longevity findings come exclusively from senescence-accelerated mice.",
  "profile_fr": "LC-Plasma (souche Lactococcus lactis subsp. lactis JCM 5805 inactivée par la chaleur, commercialisée sous IMMUSE) est un postbiotique non viable. Contrairement aux probiotiques vivants, il ne colonise pas l’intestin : ses particules sont phagocytées de façon souche-dépendante via BDCA2 par les cellules dendritiques plasmacytoïdes (pDC), déclenchant la voie TLR9 et la production d’interféron de type I (IFN-α). Il est étudié pour les infections respiratoires bénignes, la fatigue post-effort et l’homéostasie cutanée.",
  "profile_en": "LC-Plasma (heat-killed Lactococcus lactis subsp. lactis JCM 5805, marketed as IMMUSE) is a non-viable postbiotic. Unlike live probiotics, it does not colonize the gut; its inactivated cells undergo strain-specific BDCA2-dependent phagocytosis by plasmacytoid dendritic cells (pDCs), activating endosomal TLR9 signaling and type I interferon (IFN-α) responses. It is studied for mild respiratory infections, post-exercise fatigue, and skin barrier homeostasis.",
  "dose_form_fr": "Dose clinique standard : 1 × 10¹¹ cellules inactivées/jour (environ 50 mg/jour de poudre standardisée), en gélules, comprimés ou boisson laitière, généralement pendant 2 à 8 semaines. En l’absence de colonisation intestinale, la continuité quotidienne est utilisée dans les essais pour maintenir l’activation des pDC. Un essai de sécurité à forte dose a testé 250 mg/jour (~5× la dose standard) pendant 4 semaines sans signal toxique.",
  "dose_form_en": "Standard clinical dose: 1 × 10¹¹ heat-killed cells/day (~50 mg/day standardized powder) in capsules, tablets, or fermented beverages, typically studied for 2 to 8 weeks. Because non-viable cells do not colonize the gut, daily intake is required in trials to sustain pDC activation. One excessive-intake safety trial tested 250 mg/day (~5× standard dose) for 4 weeks without toxicity signals.",
  "safety_fr": "Profil de tolérance favorable chez l’adulte sain : aucun effet indésirable grave dans les ECR, seulement des événements légers (5,9 % dans PLATEAU : diarrhée, asthme tussif, urticaire). Aucune limite supérieure (UL) officielle EFSA/NIH. L’espèce L. lactis bénéficie du statut EFSA QPS (mis à jour en 2026), distinct du statut Novel Food UE pour une souche inactivée. GRAS auto-affirmé aux États-Unis. Prudence théorique en cas de maladie auto-immune dépendante de l’IFN (ex. lupus) ou sous immunosuppresseurs (antagonisme pharmacodynamique potentiel).",
  "safety_en": "Well tolerated in healthy adults: no serious adverse events across RCTs, only mild events (5.9% in PLATEAU: diarrhea, cough-variant asthma, urticaria). No official EFSA or NIH Tolerable Upper Intake Level (UL). The L. lactis species holds EFSA QPS status (2026 update), distinct from EU Novel Food review for heat-killed formulations; self-affirmed GRAS in the US. Theoretical caution applies in IFN-driven autoimmune diseases (e.g., SLE) or alongside immunosuppressants due to potential pharmacodynamic antagonism.",
  "human_evidence_fr": "Méta-analyse IPD 2025 (PMID 41280892, 8 ECR) : maintien des marqueurs pDC chez 619 adultes (CD86 SMD 0,37 ; HLA-DR SMD 0,47) et légère baisse des jours par 28 j chez 555 sujets (toux −0,69 j ; fébricule −0,26 j, IC 95 % −0,52 à −0,0038). PLATEAU COVID-19 léger (PMID 41138036, n=100) : critère principal manqué, mais baisse virale plus précoce à J4 et amélioration odorat/goût à J13 (secondaires). Effets positifs sur les jours d’infection/fatigue chez sportifs (PMID 30071871, 37049594), écoliers (PMID 35276914) et soignants (PMID 42188850) ; peau (PMID 34683350, n=70). Zéro ECR sur le vieillissement humain (souris SAMP6 uniquement, PMID 29605632). Tous les essais clés sont liés à Kirin.",
  "human_evidence_en": "2025 IPD meta-analysis (PMID 41280892, 8 RCTs): preserved pDC activation in n=619 adults (CD86 SMD 0.37; HLA-DR SMD 0.47) and small reductions per 28 days in n=555 (cough −0.69 d; feverishness −0.26 d, 95% CI −0.52 to −0.0038). PLATEAU mild COVID-19 RCT (PMID 41138036, n=100): primary endpoint missed; secondary viral load drop (day 4) and smell/taste recovery (day 13) improved. Lower infection/fatigue days in athletes (PMID 30071871, 37049594), schoolchildren (PMID 35276914), and HCWs (PMID 42188850); skin gene/microbiome stability (PMID 34683350, n=70). Zero human aging RCTs (SAMP6 mice only, PMID 29605632). All key studies are Kirin-affiliated.",
  "pk_liver_fr": "La pharmacocinétique plasmatique classique (Cmax, AUC, premier passage CYP450) ne s’applique pas aux particules bactériennes inactivées. L’action passe localement par la captation intestinale (cellules M des plaques de Peyer) vers le tissu lymphoïde intestinal (GALT), puis l’activation pDC/TLR9 dépendante de BDCA2, sans translocation portale significative chez l’hôte sain. Aucune monographie LiverTox ni signal d’hépatotoxicité (ASAT, ALAT, γ-GTP inchangés même à 250 mg/j durant 4 semaines). Aucune interaction CYP450 connue.",
  "pk_liver_en": "Classic systemic pharmacokinetics (Cmax, AUC, CYP450 first-pass) do not apply to intact heat-killed bacteria. Oral action relies on local intestinal sampling (Peyer’s patch M cells) into gut-associated lymphoid tissue (GALT) and subsequent BDCA2-dependent pDC/TLR9 signaling, with minimal portal translocation across an intact barrier. Not listed in NIH LiverTox as a hepatotoxin; liver enzymes (AST, ALT, γ-GTP) showed no adverse shifts even at 250 mg/day for 4 weeks. No documented CYP450 drug interactions.",
  "pmids": [
    "41280892",
    "41138036",
    "42188850",
    "37049594",
    "34683350",
    "30071871",
    "35276914",
    "29605632"
  ],
  "refs": [
    {
      "label": "Kato et al. (2025) Front Immunol — IPD Meta-Analysis (PMID 41280892)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41280892/"
    },
    {
      "label": "Yamamoto et al. (2025) Infect Dis Ther — PLATEAU RCT (PMID 41138036)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41138036/"
    },
    {
      "label": "Komano et al. (2023) Nutrients — High Training Load RCT (PMID 37049594)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37049594/"
    },
    {
      "label": "Kato et al. (2018) Food Nutr Sci — 250 mg Excessive-Intake Safety Trial",
      "url": "https://doi.org/10.4236/fns.2018.94032"
    },
    {
      "label": "EFSA BIOHAZ Panel (2026) — QPS List Update (EFSA J 24(1):9823)",
      "url": "https://doi.org/10.2903/j.efsa.2026.9823"
    },
    {
      "label": "Sugimura et al. (2018) Int Immunopharmacol — SAMP6 Mice (PMID 29605632)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29605632/"
    }
  ]
}
```