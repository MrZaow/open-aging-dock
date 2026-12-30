<!-- task_key=supplement_evidence_audit:heat_killed_lactococcus_lactis_strain_plasma | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence-Based Audit: Heat-Killed *Lactococcus lactis* Strain Plasma (LC-Plasma)

**ID:** `heat_killed_lactococcus_lactis_strain_plasma` | **Verdict:** **TIER_3** (Emerging / Sponsor-Confounded) | **Category:** `inflammation`

## 1. Identity & Mechanism
*Lactococcus lactis* subsp. *lactis* JCM 5805 (**LC-Plasma**, branded **IMMUSE™** by Kirin Holdings / Kyowa Hakko) is a heat-killed, non-viable postbiotic. Its low-G+C genomic DNA (PMID 31060586) engages endosomal **TLR9/MyD88** in intestinal plasmacytoid dendritic cells (**pDCs**), inducing type I/III interferons (IFN-α) and antiviral ISGs such as *MxA* (PMID 29414652, PMID 42188850).

## 2. Human Clinical Evidence
| Study | Design / Cohort | Dose | Outcomes | Limitations / COI |
| :--- | :--- | :--- | :--- | :--- |
| Kato 2025 (PMID 41280892) | IPD MA, 8 RCTs (7 IPD + 1 report); n=619 pDC, n=555 symptoms | Daily vs placebo | CD86 SMD 0.37 (0.17–0.57); HLA-DR SMD 0.47 (0.21–0.73); cough −0.69 d/28 d (−1.24 to −0.14); feverishness −0.26 d/28 d (−0.52 to −0.0038) | Small effects; CI near null; Kirin co-authors |
| Yamamoto 2025 (PMID 41138036) | PLATEAU DB-RCT, mild COVID-19 (n=100, 14 d) | LC-Plasma vs placebo | **Primary 8-symptom score NULL.** Day 4 viral load lower (p<0.001); pDCs day 8 (p=0.0498); smell/taste day 13 (p=0.030) | Missed primary; mild AEs 5.9%; Kirin-funded |
| Low 2026 (PMID 42188850) | DB-RCT, Vietnamese HCWs (4 wks) | Oral vs placebo | Fewer fever & fatigue days; higher PBMC *MxA* | Kirin-funded & co-author |
| Komano 2023 (PMID 37049594) | DB-RCT, athletes (n=37, 14 d) | 100B cells/d | Higher CD86; fewer fatigue days; lower LF/HF | Small n, short; Kirin-funded |
| Komano 2018 (PMID 30071871) | DB-RCT, male athletes (n=51, 13 d) | 100B cells/d | Higher CD86 (p=0.013); fewer URTI (p=0.028) & fatigue (p=0.032) days; null muscle/stress | Short; Kirin-affiliated |
| Thu 2022 (PMID 35276914) | DB-RCT, Vietnamese schoolchildren | 1×10¹¹ cells/d | Lower URID/GID absence (OR=0.57), fever (OR=0.58), diarrhea (OR=0.78) | Pediatric; Kirin-funded |
| Khor 2021 (PMID 34960061) | DB-RCT, Malaysians (n=320, 8 wks) | ~100B cells/d | Null DENV exposure/ratio; fewer dengue-like symptom days | Self-report; Kirin-funded |
| Fujii 2021 (PMID 34683350) | DB-RCT, adults (n=70, 8 wks) | LC-Plasma vs placebo | 10× fewer shifted skin taxa; higher *CLDN1*, *CLDN12*, *BD3* | Surrogate markers; Kirin-authored |

**Aging Gap:** Anti-senescence and lifespan prolongation data come **only from mice** (PMID 29605632, PMID 29964182). No human RCTs evaluate lifespan, healthspan, frailty, mortality, or durable immunosenescence reversal.

## 3. Oral Bioavailability & First-Pass Metabolism
As a large non-viable bacterial particle, LC-Plasma is **not systemically absorbed**; classical PK (Cmax, AUC, t½) and CYP450 hepatic first-pass metabolism do not apply. Cells survive gastric transit and are sampled locally by gut-associated lymphoid tissue (lamina propria pDCs; PMID 29414652). Systemic actions arise from paracrine/endocrine type I/III IFN signaling rather than circulating microbes.

## 4. Safety, Regulatory Limits, LiverTox & Interactions
- **EFSA / NIH ULs:** No Tolerable Upper Intake Level (UL) established. *Lactococcus lactis* holds **EFSA QPS** status (absence of acquired AMR genes required); IMMUSE™ holds **US self-affirmed GRAS** (and Japanese FFC).
- **Dose & Tolerability:** Standard dose is **50 mg/day (~1×10¹¹ heat-killed cells)**. Short-term excessive-intake reports note tolerability at 250 mg/day (5× dose) for 4 weeks. PLATEAU (PMID 41138036) reported mild AEs (diarrhea, cough-variant asthma, urticaria) in 3 patients (5.9%). Long-term (>3 months) human safety data remain sparse.
- **LiverTox:** **No LiverTox entry** or documented hepatotoxicity (NCBI LiverTox NBK547852).
- **Interactions:** Negligible CYP450 risk; unaffected by oral antibiotics (non-viable). **Pharmacodynamic caution:** Use caution with **immunosuppressants** (calcineurin inhibitors, biologics, high-dose steroids) and **type I IFN-driven autoimmune diseases** (e.g., SLE) due to TLR9/pDC/IFN-α activation.

## 5. Verdict Rationale (TIER_3)
LC-Plasma is safe, biologically plausible, and modestly reduces mild cold-like symptom days while sustaining pDC markers. **TIER_3** reflects: (1) universal **Kirin Holdings** funding/co-authorship across cited RCTs and the 2025 IPD meta-analysis, with no independent replication; (2) small symptom reductions (−0.26 to −0.69 d/month) and a null PLATEAU primary endpoint; and (3) **no human aging/longevity trials**.

```json
{
  "id": "heat_killed_lactococcus_lactis_strain_plasma",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Lactococcus lactis souche Plasma (inactivée)",
  "name_en": "Heat-Killed Lactococcus lactis Strain Plasma",
  "subtitle_fr": "Postbiotique ciblant les cellules dendritiques plasmacytoïdes (pDC) : effet modeste sur les symptômes ORL, aucune preuve humaine sur le vieillissement.",
  "subtitle_en": "pDC-activating postbiotic with modest URI symptom reductions, universal sponsor funding, and no human aging trials.",
  "verdict_fr": "Classé Palier 3 (données émergentes / biais de financement). Bien que sûr et biologiquement plausible, LC-Plasma repose presque exclusivement sur des essais financés ou coécrits par son fabricant (Kirin Holdings), sans réplication indépendante. La méta-analyse IPD 2025 confirme une activation pDC et une réduction modeste des jours de toux (−0,69 j/28 j) et de fièvre légère (−0,26 j/28 j), mais le critère principal de l'essai COVID-19 PLATEAU est négatif. Aucun essai humain ne démontre d'effet sur le vieillissement, la longévité ou l'immunosénescence clinique (données murines uniquement).",
  "verdict_en": "Graded Tier 3 (emerging / sponsor-confounded evidence). While safe and mechanistically plausible, LC-Plasma relies almost entirely on trials funded or co-authored by its manufacturer (Kirin Holdings) with no independent replication. The 2025 IPD meta-analysis confirms pDC activation and modest reductions in cough (−0.69 d/28 d) and feverishness (−0.26 d/28 d), yet the multicenter PLATEAU COVID-19 trial missed its primary endpoint. No human RCTs demonstrate effects on aging, longevity, or hard immunosenescence outcomes (mouse data only).",
  "profile_fr": "Lactococcus lactis subsp. lactis JCM 5805 (LC-Plasma, commercialisé sous le nom IMMUSE) est un postbiotique (paraprobiotique) non viable inactivé par la chaleur. Contrairement aux probiotiques vivants visant la colonisation intestinale, son ADN génomique riche en séquences bas G+C active le récepteur endosomal TLR9/MyD88 dans les cellules dendritiques plasmacytoïdes (pDC) intestinales, induisant des interférons de type I/III (IFN-α) et des gènes antiviraux (MxA). L'intérêt porte sur la défense immunitaire innée, les infections respiratoires bénignes et la fatigue post-effort.",
  "profile_en": "Lactococcus lactis subsp. lactis JCM 5805 (LC-Plasma, branded as IMMUSE) is a non-viable, heat-killed postbiotic (paraprobiotic). Rather than colonizing the gut like live probiotics, its low-G+C genomic DNA engages endosomal TLR9/MyD88 in intestinal plasmacytoid dendritic cells (pDCs), inducing type I/III interferons (IFN-α) and antiviral interferon-stimulated genes (e.g., MxA). Research focuses on innate immune support, mild upper respiratory infections, and exercise-induced fatigue.",
  "dose_form_fr": "Dose clinique standard : 50 mg/jour de poudre inactivée par la chaleur (équivalent à ~100 milliards / 1 × 10¹¹ cellules mortes par jour), administrée en gélule, comprimé ou boisson fonctionnelle pendant 2 à 8 semaines dans les essais publiés. La forme inactivée est thermostable, sans exigence de chaîne du froid ni sensibilité aux antibiotiques oraux. Des essais de tolérance mentionnent l'absence de signal à 250 mg/j (5× la dose standard) sur 4 semaines chez l'adulte sain, mais la sécurité à très long terme (> 3 mois) reste peu documentée chez l'humain.",
  "dose_form_en": "Standard clinical dose: 50 mg/day of heat-killed powder (~100 billion / 1 × 10¹¹ non-viable cells/day), taken as capsules, tablets, or functional beverages for 2 to 8 weeks in published trials. Heat inactivation provides high thermal stability, eliminating cold-chain needs and antibiotic sensitivity. Sponsor tolerability studies report no adverse signals at 250 mg/day (5× standard dose) for 4 weeks in healthy adults, though long-term human safety beyond 3 months remains sparsely characterized.",
  "safety_fr": "Aucune limite supérieure (UL) n'est fixée par l'EFSA ou le NIH ODS. L'espèce Lactococcus lactis bénéficie du statut QPS de l'EFSA (absence de gènes acquis d'antibiorésistance requise) et IMMUSE détient un statut GRAS auto-affirmé aux États-Unis. Aucune monographie LiverTox ni hépatotoxicité rapportée. Des effets indésirables bénins (diarrhée, toux asthmatiforme, urticaire) ont été notés chez 5,9 % des patients de l'essai PLATEAU. Prudence théorique chez les patients sous immunosuppresseurs ou atteints de maladies auto-immunes liées à l'IFN-α (ex. lupus), vu la stimulation TLR9/pDC.",
  "safety_en": "No Tolerable Upper Intake Level (UL) is established by EFSA or NIH ODS. The species Lactococcus lactis holds EFSA QPS status (requiring absence of acquired antimicrobial resistance genes), and IMMUSE holds US self-affirmed GRAS status. There is no LiverTox entry and no documented hepatotoxicity. Mild adverse events (diarrhea, cough-variant asthma, urticaria) occurred in 5.9% of LC-Plasma patients in PLATEAU. Exercise theoretical caution with immunosuppressants or type I IFN-driven autoimmune disorders (e.g., lupus) due to TLR9/pDC stimulation.",
  "human_evidence_fr": "Une méta-analyse IPD 2025 (8 ECR, n=619 pDC ; n=555 symptômes) montre un maintien de CD86 (SMD 0,37) et HLA-DR (SMD 0,47) et une baisse modeste de la toux (−0,69 j/28 j) et de la fébricule (−0,26 j/28 j). L'essai COVID-19 PLATEAU (n=100) échoue sur son critère principal symptomatique mais montre une baisse virale plus rapide à J4 (p<0,001). D'autres ECR rapportent moins de jours de symptômes/fatigue chez des sportifs (n=37 et n=51), soignants (2026), écoliers vietnamiens (OR=0,57) et adultes malaisiens (n=320), et des changements géniques cutanés (n=70). Tous sont financés/coécrits par Kirin.",
  "human_evidence_en": "A 2025 IPD meta-analysis (8 RCTs, n=619 pDC; n=555 symptoms) found higher pDC CD86 (SMD 0.37) and HLA-DR (SMD 0.47) alongside small reductions in cough (−0.69 d/28 d) and feverishness (−0.26 d/28 d). The mild COVID-19 PLATEAU RCT (n=100) missed its primary symptom endpoint despite faster viral drop on day 4 (p<0.001). Additional RCTs report fewer symptom/fatigue days in athletes (n=37, n=51), healthcare workers (2026), Vietnamese schoolchildren (OR=0.57), and Malaysian adults (n=320), plus skin gene shifts (n=70). All trials involved Kirin funding.",
  "pk_liver_fr": "En tant que particule bactérienne inactivée de grande taille, LC-Plasma n'est pas absorbé dans la circulation systémique comme une petite molécule : les paramètres pharmacocinétiques classiques (Cmax, ASC, demi-vie plasmatique) et le premier passage hépatique via CYP450 ne s'appliquent pas. Les cellules mortes transitent dans l'estomac puis sont captées localement par le tissu lymphoïde intestinal (GALT / lamina propria), où elles activent les pDC. L'effet systémique est médié par les cytokines (IFN-α/III) et non par des bactéries circulantes. Interactions CYP450 négligeables.",
  "pk_liver_en": "As a large non-viable bacterial particle, LC-Plasma is not absorbed systemically like a small-molecule drug: classical pharmacokinetics (Cmax, AUC, plasma half-life) and CYP450 hepatic first-pass extraction do not apply. Heat-killed cells survive gastric transit and are sampled locally by gut-associated lymphoid tissue (GALT / lamina propria), where they stimulate resident pDCs. Systemic actions are mediated via paracrine/endocrine cytokine signaling (type I/III IFN) rather than circulating microbes. Hepatic CYP450 drug-interaction risk is negligible.",
  "pmids": [
    "41280892",
    "41138036",
    "42188850",
    "37049594",
    "34683350",
    "30071871",
    "35276914",
    "34960061"
  ],
  "refs": [
    {
      "label": "Kato Y et al., Front Immunol 2025 (IPD Meta-Analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41280892/"
    },
    {
      "label": "Yamamoto K et al., Infect Dis Ther 2025 (PLATEAU RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41138036/"
    },
    {
      "label": "Low ZX et al., Trop Med Infect Dis 2026 (HCW RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42188850/"
    },
    {
      "label": "Komano Y et al., Nutrients 2023 (Athlete Fatigue RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37049594/"
    },
    {
      "label": "Fujii T et al., Microorganisms 2021 (Skin RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34683350/"
    },
    {
      "label": "Thu NN et al., Nutrients 2022 (Schoolchildren RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35276914/"
    }
  ]
}
```