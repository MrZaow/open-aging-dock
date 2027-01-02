<!-- task_key=supplement_evidence_audit:fermented_panax_ginseng_compound_k | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Executive Summary & Verdict: TIER 3 (Preliminary Human Evidence)

**Fermented *Panax ginseng* standardized or enriched for ginsenoside Compound K (CK, also called IH-901 / M1)** solves a genuine pharmacokinetic bottleneck of traditional ginseng but still lacks robust, large-scale human clinical outcome trials. Consequently, it earns **TIER_3** (`tier: 3`, category `cells`).

---

## 1. Oral Bioavailability, Microbiota Bypass & First-Pass PK

Parent protopanaxadiol ginsenosides (e.g., Rb1) are bulky glycosides with poor intestinal absorption; they require deglycosylation by human gut microbiota to form active secondary metabolites such as CK (`31984805`). Fermentation or enzymatic bioconversion performs this hydrolysis *ex vivo*, markedly boosting systemic CK exposure:

- **22178175 (*J Ethnopharmacol*, 2012):** Open-label, fasting, randomized 2-period crossover in 24 healthy Korean men given 3 g fermented vs non-fermented *Panax ginseng*. Fermented ginseng yielded a **15.5-fold higher** CK AUC(t) (2083.09 ± 91.97 vs 134.50 ± 63.10 ng·h/mL), a reported **27-fold higher** Cmax (325.00 ± 91.97 vs 13.88 ± 7.24 ng/mL), and faster absorption (Tmax 3.29 ± 1.00 vs 12.04 ± 4.96 h).
- **36559300 (*Pharmaceutics*, 2022):** Single-dose crossover in 16 healthy Korean men (6 g FRG vs RG). CK Cmax and AUClast increased **69.23-fold** and **74.53-fold**, respectively; Rh2 increased ~18–20-fold.
- **29375375 (*Front Pharmacol*, 2017) & 28955238 (*Front Pharmacol*, 2017):** Purified CK monomer RCTs in healthy Chinese adults (n=76 single doses 25–800 mg fasting; n=36 repeated 100–400 mg/day × 9 days fed; n=24 food/sex crossover at 200 mg) showed Tmax 1.5–6.0 h, linear exposure over 100–400 mg, steady state by day 7 (accumulation index 2.60–2.78), metabolite conversion to 20(S)-PPD, minimal urinary excretion (pointing to hepatobiliary/fecal clearance), higher exposure with a high-fat meal (Tmax 3.6 to 2.5 h, p=0.015; Cmax/AUC p<0.001), and higher exposure in females.
- Still, *Biomolecules* review (`32664389`) cautions that CK itself retains low water solubility, limited permeability, and efflux constraints.

---

## 2. Human Clinical Trials & Meta-Analyses

Direct clinical RCTs on fermented *Panax ginseng* or CK remain small, short-term (2–12 weeks), and reliant on surrogate or subgroup endpoints:

- **Hepatic enzymes, hs-CRP & fatigue — 32425736 (*Food Nutr Res*, 2020; NCT03260543):** 12-week double-blind RCT in 90 adults with elevated ALT (35–105 IU/L) testing fermented ginseng powder GBCK25 (125 mg/day, 500 mg/day, or placebo). Overall ALT benefit was not reported as positive; only a **male subgroup at 125 mg/day** showed significant GGT (p=0.036) and hs-CRP (p=0.021) reductions, while 500 mg/day reduced fatigue scores vs placebo.
- **Postprandial glycemia — 25015735 (*BMC Complement Altern Med*, 2014; NCT01826409):** 4-week double-blind RCT in 42 adults with impaired fasting glucose or T2D. FRG lowered postprandial glucose AUC and increased postprandial insulin, but had **no effect** on fasting glucose, fasting insulin, or blood lipids.
- **Psychomotor / cortical stress — 32322188 (*Front Neurosci*, 2020):** 2-week double-blind crossover in 19 healthy adults (CK 160 or 960 mg vs placebo). EEG detected altered sustained-attention cortical activity, yet **behavioral reaction times were null** (upper body p=0.354; lower body p=0.926).
- **Broader *Panax ginseng* context — 37465522 (*Front Pharmacol*, 2023) & 39474788 (*Phytother Res*, 2024):** An umbrella review of 19 meta-analyses rated **5 low-quality and 14 critically low-quality** (AMSTAR-2). A 2024 meta-analysis of 15 RCTs (n=671) found a small memory benefit (SMD 0.19, 95% CI 0.02–0.36; high dose SMD 0.33) but **null effects** on global cognition (p=0.86), attention (p=0.54), and executive function (p=0.79). No trials test hard aging, healthspan, or mortality outcomes.

---

## 3. Regulatory Upper Limits, LiverTox & Drug Interactions

- **EFSA / NIH ULs:** Neither **EFSA** nor the **NIH** has established a tolerable Upper Intake Level (UL) for *Panax ginseng* or Compound K. General ginseng holds FDA GRAS status (`30000873`), and NCCIH considers short-term oral use (up to 6 months) generally safe for most adults while advising against use in children, pregnancy, and lactation due to insufficient data and possible estrogenic activity.
- **Tolerability:** Phase I CK doses up to 800 mg single dose and 400 mg/day for 9 days caused no severe AEs (`29375375`). Gastrointestinal upset is notable: **5/24** healthy volunteers reported diarrhea after 3 g fermented ginseng (`22178175`).
- **LiverTox (`31643526`, NBK548200):** Ginseng has **not been implicated** in intrinsic liver injury, though LiverTox flags herb-drug interactions as a potential mechanism. A single idiosyncratic DILI case report exists after ~3 months of ginseng tea/supplementation (`30186097`; AST 717, ALT 343 U/L, resolved in 6 weeks).
- **Drug interactions:** Clinically relevant caution with **warfarin** / anticoagulants (bleeding/INR risk, `25233607`, `30000873`), sedatives, and glucose-lowering drugs (additive postprandial hypoglycemia potential). Long-term (>6 month) CK safety remains unestablished.

```json
{
  "id": "fermented_panax_ginseng_compound_k",
  "tier": 3,
  "category": "cells",
  "name_fr": "Panax ginseng fermenté (Compound K)",
  "name_en": "Fermented Panax ginseng (Compound K)",
  "subtitle_fr": "Métabolite de ginsénoside contournant le microbiote : biodisponibilité démontrée, essais cliniques encore limités.",
  "subtitle_en": "Microbiota-bypassing ginsenoside metabolite with proven oral PK gain but small, short-term human clinical trials.",
  "verdict_fr": "TIER 3 — Preuves cliniques préliminaires. La fermentation résout nettement le verrou pharmacocinétique du Compound K (ASC ×15,5 à ×74,5 vs ginseng non fermenté en essais croisés) avec une tolérance correcte à court terme. Toutefois, les essais cliniques d'efficacité dédiés restent petits (n=19–90), courts (2–12 semaines) et mitigés (glycémie postprandiale, fatigue, GGT/hs-CRP uniquement chez l'homme ; temps de réaction nuls). Les méta-analyses globales du ginseng sont majoritairement de qualité critique (14/19 sur AMSTAR-2). Aucune donnée de longévité ni de sécurité au long cours n'est disponible.",
  "verdict_en": "TIER 3 — Preliminary clinical evidence. Fermentation clearly solves the oral bioavailability bottleneck of ginsenoside Compound K (15.5× to 74.5× higher AUC vs non-fermented ginseng in healthy-volunteer crossovers), and short-term tolerability looks favorable. However, human efficacy trials directly testing fermented ginseng or CK are small (n=19–90), brief (2–12 weeks), and yield mixed or subgroup-only results (postprandial glucose AUC, fatigue, male GGT/hs-CRP; null reaction times). The broader ginseng meta-analytic base is predominantly critically low quality (14/19 on AMSTAR-2). No hard aging endpoints or long-term safety data exist yet.",
  "profile_fr": "Le Panax ginseng fermenté recourt à une hydrolyse microbienne ou enzymatique pour convertir les ginsénosides protopanaxadiols natifs (surtout Rb1) en métabolites déglycosylés dominés par le Compound K (IH-901). Cette approche vise les voies métaboliques, inflammatoires, hépatiques et de stress cellulaire en s'affranchissant des variations du microbiote. Contrairement au ginseng classique, la fermentation décuple nettement le CK plasmatique, mais l'hétérogénéité des extraits et la rareté des essais cliniques limitent encore la validation d'effets sur la longévité.",
  "profile_en": "Fermented Panax ginseng uses microbial or enzymatic hydrolysis to convert bulky native protopanaxadiol ginsenosides (mainly Rb1) into downstream deglycosylated metabolites led by Compound K (IH-901; 20-O-beta-D-glucopyranosyl-20(S)-protopanaxadiol). This targets metabolic, inflammatory, hepatic, and cellular stress pathways without relying on variable gut flora conversion. Unlike standard Asian ginseng, fermented preparations dramatically elevate circulating CK levels, yet formulation heterogeneity and limited clinical endpoints remain key obstacles to validating longevity or healthspan claims.",
  "dose_form_fr": "Les compléments de Panax ginseng fermenté vendus librement standardisent rarement la teneur réelle en Compound K (CK). Les essais PK humains ont testé 3 à 6 g/jour de ginseng fermenté, l'essai clinique de 12 semaines 125 à 500 mg/jour d'extrait GBCK25, et les essais de phase I du CK pur 100 à 400 mg/jour. Un repas riche en lipides accélère et augmente nettement l'absorption (Tmax de 3,6 à 2,5 h, p=0,015), avec un état d'équilibre atteint vers le 7e jour. Aucune limite supérieure (UL) EFSA ou NIH ni posologie anti-âge validée n'est établie; les données de sécurité se limitent au court terme (≤6 mois).",
  "dose_form_en": "Commercial OTC fermented Panax ginseng extracts rarely standardize Compound K (CK) consistently. Human PK trials used 3–6 g/day of fermented ginseng powder, while the 12-week liver/fatigue RCT tested 125–500 mg/day of GBCK25 extract and Phase I monomer CK trials tested 100–400 mg/day with food. A high-fat meal accelerates and amplifies CK absorption (Tmax 3.6 to 2.5 h, p=0.015), and steady state occurs after ~7 days. No official EFSA or NIH Upper Intake Level (UL) or standardized aging dose exists; short-term use under 6 months reflects current safety data.",
  "safety_fr": "La tolérance à court terme semble satisfaisante : aucune réaction grave jusqu'à 800 mg en dose unique ou 400 mg/j sur 9 jours (29375375), mais des diarrhées sont survenues chez 5/24 sujets après 3 g de ginseng fermenté (22178175). Le NCCIH juge l'usage oral sûr jusqu'à 6 mois ; au-delà, le recul manque. Déconseillé chez l'enfant, la femme enceinte ou allaitante (activité œstrogénique possible, LactMed NBK501814). LiverTox (NBK548200) ne retient pas d'hépatotoxicité intrinsèque malgré un cas isolé de DILI idiosyncrasique (30186097). Prudence avec la warfarine (saignements), les sédatifs et les antidiabétiques.",
  "safety_en": "Short-term tolerability appears acceptable: single CK doses up to 800 mg and 9-day dosing up to 400 mg/day produced no severe adverse events (29375375), though diarrhea occurred in 5/24 men after 3 g fermented ginseng (22178175). NCCIH notes general Asian ginseng appears safe orally up to 6 months, with unestablished long-term safety; avoid during pregnancy, lactation, and childhood due to insufficient data and possible estrogenic activity (LactMed NBK501814). LiverTox (NBK548200) reports no established intrinsic hepatotoxicity, despite one idiosyncratic DILI case (30186097). Caution is warranted with warfarin (bleeding risk), sedatives, and antidiabetics.",
  "human_evidence_fr": "Les essais cliniques directs sur le ginseng fermenté ou le CK restent limités, courts (2–12 semaines) et mitigés. Dans un ECR de 12 semaines chez 90 adultes avec ALAT élevées (32425736), GBCK25 a réduit les GGT (p=0,036) et la hs-CRP (p=0,021) uniquement chez un sous-groupe masculin à 125 mg/j, et la fatigue à 500 mg/j. Un ECR de 4 semaines (n=42, 25015735) a abaissé la glycémie postprandiale sans effet à jeun ni sur les lipides. Un essai CK (n=19, 32322188) a montré un signal EEG sans amélioration des temps de réaction (p≥0,354). Les méta-analyses globales sont de faible qualité (14/19 critiques, AMSTAR-2, 37465522).",
  "human_evidence_en": "Direct clinical evidence on fermented Panax ginseng or CK is small, short-term (2–12 weeks), and mixed. In a 12-week RCT of 90 adults with elevated ALT (32425736), GBCK25 lowered GGT (p=0.036) and hs-CRP (p=0.021) only in a male subgroup at 125 mg/day, while 500 mg/day reduced fatigue scores. A 4-week RCT (n=42, IFG/T2D, 25015735) lowered postprandial glucose AUC without changing fasting glucose, insulin, or lipids. A 2-week CK crossover (n=19, 32322188) showed EEG changes but null reaction-time gains (p≥0.354). Broad ginseng meta-analyses show weak quality (14/19 critically low on AMSTAR-2, 37465522) and modest memory-only signals (SMD 0.19, 39474788).",
  "pk_liver_fr": "Les ginsénosides natifs (Rb1) sont faiblement absorbés et dépendent du microbiote intestinal pour générer le Compound K (CK/IH-901). La fermentation contourne cette limite: des essais croisés montrent une ASC(t) ×15,5 et une Cmax annoncée ×27 après 3 g (n=24, 22178175), et jusqu'à ×74,5 (ASC) / ×69,2 (Cmax) après 6 g de FRG (n=16, 36559300). Le CK pur affiche une cinétique linéaire (100–400 mg), un indice d'accumulation de 2,60–2,78, un Tmax de 1,5–6,0 h, une exposition accrue chez la femme et avec les lipides, une conversion en PPD et une excrétion rénale minime. LiverTox (NBK548200) ne rapporte pas d'hépatotoxicité intrinsèque.",
  "pk_liver_en": "Unfermented ginsenosides (e.g., Rb1) absorb poorly and depend on gut microbiota hydrolysis into Compound K (CK/IH-901). Fermentation bypasses this bottleneck: crossover trials showed 15.5× higher CK AUC(t) and reported 27× higher Cmax after 3 g fermented ginseng (n=24, 22178175), and 74.5× AUClast / 69.2× Cmax after 6 g FRG (n=16, 36559300). Pure CK exhibits linear exposure (100–400 mg), accumulation index 2.60–2.78, Tmax 1.5–6.0 h, higher exposure in women and after high-fat meals, PPD bioconversion, and minimal renal excretion (29375375, 28955238). LiverTox (NBK548200) does not implicate ginseng in intrinsic DILI, though herb-drug interactions are flagged.",
  "pmids": [
    "22178175",
    "36559300",
    "29375375",
    "32425736",
    "25015735",
    "32322188",
    "37465522",
    "39474788"
  ],
  "refs": [
    {
      "label": "PubMed 22178175 — PK fermented vs non-fermented ginseng (2012)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22178175/"
    },
    {
      "label": "PubMed 36559300 — PK FRG vs RG crossover (2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36559300/"
    },
    {
      "label": "PubMed 29375375 — Compound K safety & PK trials (2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29375375/"
    },
    {
      "label": "PubMed 32425736 — GBCK25 12-week liver/fatigue RCT (2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32425736/"
    },
    {
      "label": "PubMed 37465522 — Ginseng umbrella review (2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37465522/"
    },
    {
      "label": "NCCIH — Asian Ginseng: Usefulness and Safety",
      "url": "https://www.nccih.nih.gov/health/asian-ginseng"
    }
  ]
}
```