<!-- task_key=supplement_evidence_audit:nicotinamide_niacinamide_vitamin_b3_amide | type=supplement_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER 2 — Targeted Clinical Evidence

Nicotinamide (niacinamide), the flush-free amide form of vitamin B3, is an essential NAD+ precursor with **strong targeted human evidence in skin-cancer chemoprevention** and **early functional signals in glaucoma**, yet **no randomized proof of systemic longevity or mortality benefit**. It merits **Tier 2** as a conditional, indication-specific intervention, not a universal anti-aging pill.

### 1. Human Clinical Trials & Meta-Analyses
- **Skin-Cancer Secondary Prevention:** In the Phase 3 **ONTRAC** RCT (`PMID:26488693`, Chen et al., *N Engl J Med* 2015, n = 386 immunocompetent adults, >=2 prior NMSCs), oral nicotinamide **500 mg BID** for 12 months lowered new NMSCs by **23%** (95% CI 4–38%, p = 0.02) and actinic keratoses by 11–20% (p <= 0.01); SCC fell 30% (p = 0.05), BCC 20% (p = 0.12). Benefit vanished after stopping. An RCT meta-analysis (`PMID:35134311`, Mainville et al., *J Cutan Med Surg* 2022; 5-trial pool, n = 552) confirmed fewer skin cancers (RR **0.50**, 95% CI 0.29–0.85, I^2 = 64%; moderate certainty, weak GRADE recommendation) with more digestive AEs. A VA cohort (`PMID:40960808`, Breglio et al., *JAMA Dermatol* 2025, n = 33,822) found a 14% overall reduction (54% if started after the first skin cancer). Conversely, **ONTRANS** in transplant recipients (`PMID:36856616`, Allen et al., *N Engl J Med* 2023, n = 158, stopped early) was **null** (RR 1.0, 95% CI 0.8–1.3, p = 0.96).
- **Glaucoma (Short-Term Surrogate):** Crossover RCTs using 1.5–3.0 g/day (`PMID:32721104`, Hui et al., *Clin Exp Ophthalmol* 2020, n = 57) or 1.0–2.0 g/day in normal-tension glaucoma (`PMID:41167798`, Ha et al., *Br J Ophthalmol* 2026, n = 53) improved ERG PhNR metrics (p <= 0.045), with minimal 12-week visual field shift. A Phase 2 trial adding pyruvate (`PMID:34792559`, De Moraes et al., *JAMA Ophthalmol* 2022, n = 32 completed) improved visual field test locations (p = 0.005). Hard progression outcomes remain pending.
- **T1D & Metabolic Trials:** The 5-year **ENDIT** RCT (`PMID:15043959`, Gale et al., *Lancet* 2004, n = 552; 1.2 g/m^2/day) was **null** for T1D prevention (HR 1.07, p = 0.69) with good safety. An open-label diabetic NAFLD RCT (`PMID:35222903`, El-Kady et al., 2022, n = 61; 1,000 mg/day x 12 wk) left steatosis/fibrosis unchanged while lowering ALT (-26.6%), LDL-C (p = 0.004), and insulin resistance (p = 0.005).
- **Geroscience Caveat:** High nicotinamide feedback-inhibits yeast Sir2 and human SIRT1 (`PMID:12297502`, Bitterman et al., *J Biol Chem* 2002), challenging simplistic anti-aging megadosing.

### 2. Oral Bioavailability, First-Pass & Clearance
Nicotinamide is rapidly and nearly completely absorbed orally (Tmax ~30–45 min fasting; delayed by food or tablets vs liquid, `PMID:8639318`). It avoids much of the gut/hepatic breakdown limiting intact NR/NMN and shows **nonlinear, saturable kinetics** (`PMID:7859933`, Petley et al., *Diabetes* 1995): a 10-fold dose rise yielded a **62-fold AUC increase**, and immediate-release produced **1.7x higher AUC** and 75% higher Cmax than Enduramide. Apparent half-life lengthens with dose (~1 h low, ~4 h at 1–2 g, 7–9.4 h at 4–6 g). Excess hepatic load undergoes **NNMT** methylation to MNA and aldehyde oxidase oxidation to urinary **2PY** (predominant) and **4PY**.

### 3. Upper Limits, LiverTox & Drug Interactions
- **Upper Limits:** **EFSA/SCF (EU) UL = 900 mg/day** (adults; NOAEL 25 mg/kg/day, UF 2; nicotinic acid UL = 10 mg/day). **US NIH/IOM UL = 35 mg/day** reflects total niacin based on **nicotinic acid flushing**, not nicotinamide toxicity. ONTRAC (1,000 mg/day) slightly exceeds the EU UL.
- **LiverTox / Hepatotoxicity:** NCBI LiverTox (`NBK548176`) scores **niacin (nicotinic acid)** **A [HD]** (high-dose hepatotoxin). Nicotinamide is well tolerated <=900 mg/day, but **reversible hepatotoxicity and transaminase rises occur >3 g/day** (`PMID:11126400`, Knip et al., *Diabetologia* 2000; `PMID:4271091`, Winter & Boyer 1973). Avoid unsupervised megadosing.
- **Vascular Signal:** Excess niacin/nicotinamide metabolites **2PY/4PY** correlate with 3-year MACE (US n = 2,331; EU n = 832; adj HR 1.89–1.99 for 4PY), and **4PY** induced endothelial VCAM-1 and leukocyte adhesion in mice (`PMID:38374343`, Ferrell et al., *Nat Med* 2024). Causality at moderate OTC doses remains unproven.
- **Interactions:** Inhibits CYP450, decreasing **primidone** conversion to phenobarbital (r = 0.861, p < 0.01) and elevating **carbamazepine** (`PMID:6214728`, Bourgeois et al., *Neurology* 1982). Monitor liver enzymes and anticonvulsants above 1 g/day; mild insulin resistance is inconsistently reported at high doses (`PMID:11126400`).

```json
{
  "id": "nicotinamide_niacinamide_vitamin_b3_amide",
  "tier": 2,
  "category": "cells",
  "name_fr": "Nicotinamide (niacinamide, vitamine B3 amide)",
  "name_en": "Nicotinamide (niacinamide, vitamin B3 amide)",
  "subtitle_fr": "Précurseur NAD+ sans flush : prévention ciblée des cancers cutanés non mélanomes et pistes glaucome ; pas un anti-âge global prouvé.",
  "subtitle_en": "Flush-free NAD+ precursor: targeted skin-cancer chemoprevention and early glaucoma data; not a proven systemic anti-aging pill.",
  "verdict_fr": "Preuves humaines ciblées de niveau 2 (conditionnel). L'essai de phase 3 ONTRAC (NEJM 2015, n = 386), une méta-analyse d'ECR (2022) et une cohorte VA (n = 33 822, 2025) soutiennent 500 mg x 2/j pour la prévention secondaire des carcinomes cutanés chez l'immunocompétent à haut risque, mais pas chez le greffé (ONTRANS, nul). Des signaux rétiniens encourageants existent dans le glaucome à court terme, sans preuve de longévité globale ni de réduction de mortalité. À hautes concentrations, il inhibe aussi SIRT1 en feedback.",
  "verdict_en": "Targeted Tier 2 (conditional) human evidence. The ONTRAC Phase 3 RCT (NEJM 2015, n = 386), an RCT meta-analysis (2022), and a matched VA cohort (n = 33,822, 2025) support 500 mg twice daily for secondary prevention of nonmelanoma skin cancer in high-risk immunocompetent adults, though not in transplant recipients (ONTRANS, null). Short-term retinal signals appear in glaucoma, yet no human longevity or mortality benefit exists. At high cellular levels it also feedback-inhibits SIRT1.",
  "profile_fr": "Forme amide hydrosoluble de la vitamine B3, distincte de l'acide nicotinique car elle n'active pas le récepteur GPR109A et ne provoque ni flush cutané ni baisse marquée du LDL. Elle alimente directement la voie de sauvetage du NAD+ (via NAMPT), soutenant la réparation de l'ADN par PARP-1 après irradiation UV et la bioénergétique mitochondriale. En géroscience, son intérêt est nuancé : l'excès intracellulaire freine rétroactivement les sirtuines (SIRT1) et sature la méthylation hépatique (NNMT), redirigeant le surplus vers des pyridones urinaires (2PY/4PY).",
  "profile_en": "Water-soluble amide form of vitamin B3, distinct from nicotinic acid because it does not trigger GPR109A-mediated cutaneous flushing or strong LDL lowering. It directly feeds the NAD+ salvage pathway (via NAMPT), supporting PARP-mediated DNA repair after UV damage and mitochondrial bioenergetics. Its geroscience profile is nuanced: excess intracellular nicotinamide feedback-inhibits sirtuins (SIRT1) and saturates hepatic methylation (NNMT), shunting surplus load toward urinary pyridone metabolites (2PY/4PY).",
  "dose_form_fr": "Forme standard à libération immédiate (IR) préférable : son AUC orale est 1,7 fois supérieure à la libération prolongée (Enduramide) et correspond aux essais dermatologiques. Entretien nutritionnel : rester sous l'UL EFSA/SCF de 900 mg/j. Prévention cutanée ciblée (sous suivi médical) : 500 mg deux fois par jour (1 000 mg/j, légèrement au-dessus de l'UL UE) ; protection perdue à l'arrêt. Éviter les mégadoses (>1,5–3 g/j) hors protocole clinique.",
  "dose_form_en": "Standard immediate-release (IR) form is preferred: its oral AUC is 1.7-fold higher than sustained-release Enduramide and matches landmark dermatology trials. General OTC maintenance: stay well below the EFSA/SCF UL of 900 mg/day. Targeted skin-cancer prevention (clinician-guided): 500 mg twice daily (1,000 mg/day, slightly above the EU UL), with protection lost upon discontinuation. Avoid unsupervised megadoses (>1.5–3 g/day) outside monitored clinical trials.",
  "safety_fr": "Limites officielles : UL EFSA/SCF = 900 mg/j (adulte, NOAEL 25 mg/kg/j) ; UL NIH/IOM US = 35 mg/j (niacine totale, basé sur le flush de l'acide nicotinique, pas la toxicité du nicotinamide). LiverTox (NBK548176) classe la niacine en A [HD] (hépatotoxique à forte dose). Le nicotinamide est bien mieux toléré <=900 mg/j, mais expose à une hépatotoxicité réversible et à des élévations de transaminases au-delà de 3 g/j (Knip 2000). Risque digestif accru en méta-analyse. Signal cardiovasculaire : les métabolites terminaux 2PY/4PY sont associés au risque MACE et à VCAM-1 (Nat Med 2024). Interactions : inhibe le CYP450, hausse de la carbamazépine et baisse de conversion de la primidone.",
  "safety_en": "Official limits: EFSA/SCF UL = 900 mg/day (adults, NOAEL 25 mg/kg/day); US NIH/IOM UL = 35 mg/day (total niacin, based on nicotinic acid flushing rather than nicotinamide toxicity). NCBI LiverTox (NBK548176) scores niacin A [HD] (high-dose hepatotoxin). Nicotinamide is safer <=900 mg/day, yet reversible hepatotoxicity and transaminase elevations occur above 3 g/day (Knip 2000). RCT meta-analysis notes more digestive AEs. Vascular caution: excess metabolites 2PY/4PY associate with MACE risk and endothelial VCAM-1 (Nat Med 2024). Interactions: inhibits CYP450 metabolism, raising carbamazepine levels and reducing primidone conversion.",
  "human_evidence_fr": "ONTRAC phase 3 (n = 386, 500 mg x 2/j, 12 mois) : -23 % de nouveaux cancers cutanés non mélanomes (p = 0,02) et -11 à -20 % de kératoses actiniques ; gain perdu à l'arrêt. Méta-analyse 2022 (5 essais, n = 552) : RR 0,50 (IC 95 % 0,29–0,85, I² = 64 %, certitude modérée). Cohorte VA 2025 (n = 33 822) : -14 % global (-54 % si initié après le 1er cancer). ONTRANS chez greffés (n = 158) : nul (RR 1,0, p = 0,96). Glaucome (2 ECR croisés 2020 et 2026, n = 57 et n = 53, 1–3 g/j) : amélioration électrorétinographique PhNR (p <= 0,045), sans gain robuste sur le champ visuel à 12 semaines. ENDIT diabète type 1 (n = 552, 5 ans) : nul (HR 1,07).",
  "human_evidence_en": "ONTRAC Phase 3 (n = 386, 500 mg BID, 12 mo): -23% new nonmelanoma skin cancers (p = 0.02) and -11% to -20% actinic keratoses; benefit vanished after stopping. 2022 meta-analysis (5 trials, n = 552): RR 0.50 (95% CI 0.29–0.85, I² = 64%, moderate certainty). 2025 VA cohort (n = 33,822): -14% overall (-54% after first skin cancer). ONTRANS transplant RCT (n = 158): null (RR 1.0, p = 0.96). Glaucoma crossover RCTs (2020 & 2026, n = 57 & n = 53, 1–3 g/day): PhNR ERG improved (p <= 0.045), but global visual field indices were unchanged at 12 wk. ENDIT T1D trial (n = 552, 5 yr): null (HR 1.07).",
  "pk_liver_fr": "Absorption orale rapide et quasi complète (Tmax 30–45 min à jeun ; ralentie par les repas ou comprimés vs liquide). Haute biodisponibilité systémique, contournant la dégradation intestinale/hépatique marquée qui limite le NR et le NMN. Cinétique saturable non linéaire : une dose multipliée par 10 multiplie l'AUC par 62 (Petley 1995), et la forme IR donne une AUC 1,7x supérieure à l'Enduramide. Demi-vie dose-dépendante (~1 h à faible dose, ~4 h vers 1–2 g, 7–9,4 h à 4–6 g). Clairance hépatique par méthylation NNMT en MNA puis oxydation (AOX1) en 2PY (majoritaire) et 4PY urinaires. Surveillance hépatique conseillée si >1 g/j chronique.",
  "pk_liver_en": "Rapid, nearly complete oral absorption (Tmax 30–45 min fasting; slowed by food or tablets vs liquid). High systemic bioavailability, largely bypassing the extensive gut/liver degradation limiting intact NR and NMN. Nonlinear, saturable kinetics: a 10-fold oral dose rise yields a 62-fold AUC increase (Petley 1995), with IR achieving 1.7-fold higher AUC than Enduramide. Dose-dependent elimination half-life (~1 h low dose, ~4 h at 1–2 g, 7–9.4 h at 4–6 g). Hepatic clearance via NNMT methylation to MNA then aldehyde oxidase conversion to urinary 2PY (predominant) and 4PY. Monitor liver enzymes during chronic dosing >1 g/day.",
  "pmids": [
    "26488693",
    "36856616",
    "35134311",
    "40960808",
    "32721104",
    "41167798",
    "38374343",
    "11126400"
  ],
  "refs": [
    {
      "label": "ONTRAC Phase 3 RCT (NEJM 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26488693/"
    },
    {
      "label": "ONTRANS Transplant RCT (NEJM 2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36856616/"
    },
    {
      "label": "VA Cohort Study (JAMA Dermatol 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40960808/"
    },
    {
      "label": "Excess Niacin & 4PY (Nat Med 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38374343/"
    },
    {
      "label": "EFSA UL Summary Report (2024)",
      "url": "https://www.efsa.europa.eu/sites/default/files/2024-05/ul-summary-report.pdf"
    },
    {
      "label": "NCBI LiverTox: Niacin (NBK548176)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548176/"
    }
  ]
}
```