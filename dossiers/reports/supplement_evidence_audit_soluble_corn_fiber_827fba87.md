<!-- task_key=supplement_evidence_audit:soluble_corn_fiber | type=supplement_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Soluble Corn Fiber (SCF) — Verdict: TIER_2

## Executive Summary
Soluble corn fiber (SCF; regulated alongside resistant maltodextrin/dextrin) is a safe, low-viscosity, fermentable carbohydrate from enzymatic corn-starch hydrolysis. Its evidence rating is **TIER_2**: human RCTs and a 2026 meta-analysis support modest LDL-C/TC lowering (corn-derived fibers broadly), bone calcium retention/absorption, increased fecal bulk, and one short-term executive-function trial, whereas hard aging endpoints (fractures, CVD events, dementia, mortality) are absent and chronic glycemic/CRP/satiety effects remain null.

## Human RCTs & Meta-Analysis

### 1. Cardiometabolic & Lipids (`cardio`)
- **Meta-analysis (PMID 42829185, Cheng et al., *Diabetes Res Clin Pract* 2026):** Adult RCTs of corn-derived dietary fibers significantly lowered total cholesterol (**WMD -7.93 mg/dL**, 95% CI -14.00 to -1.86) and LDL-C (**WMD -8.82 mg/dL**, 95% CI -14.31 to -3.33). Glycemic control, other lipids, anthropometrics, blood pressure, and CRP showed no significant effects (all P > 0.05). *Caveat:* pools corn-derived fibers broadly, not solely isolated SCF.
- **Acute Glycemia & Satiety:** Replacing 50% of digestible carbohydrate with SCF (n=22 males, PMID 32235569) lowered postprandial glucose and insulin iAUC vs maltodextrin. Yet in calorie- and macronutrient-matched meals (n=20, 25 g SCF; PMID 23136915), glucose, insulin, GLP-1, and satiety did not differ from control. A 2026 systematic review (48 crossover studies, PMID 40644449) found only weak appetite/energy-intake effects for SCF vs viscous oat/rye fibers.

### 2. Bone Calcium Retention & Density
- **Postmenopausal women (PMID 27465372, Jakeman et al., *AJCN* 2016; n=14, 50-d crossover, 41Ca tracer):** 10 and 20 g/d SCF fiber improved bone calcium retention by **+4.8%** (P < 0.05) and **+7%** (P < 0.04; ~50 mg/d calcium balance); bone-specific alkaline phosphatase rose +8% at 20 g/d (P = 0.035; NTx/osteocalcin unchanged). Very small sample; an erratum exists (PMID 28251944).
- **Adolescents:** In pubertal females (n=28, PMID 27281813), 10 and 20 g/d SCF increased calcium absorption (+13.3%, P = 0.042; +12.9%, P = 0.026). In the 1-year MetA-Bone RCT (177 randomized, 151 completers, 9–14 y, 12 g/d SCF ± 600 mg Ca; PMID 41936980), whole-body BMC/BMD rose more with SCF vs placebo in **girls only** (216.3 ± 138.3 g vs 139.9 ± 84.0 g, P < 0.05), not in boys or with added calcium.
- **Post-RYGB women (PMID 34888663, Wu et al., *JCEM* 2022; n=20, 20 g/d × 2 mo):** Null primary endpoint — between-group fractional calcium absorption change was +3.4% (95% CI -6.7 to +13.6%), reflecting high microbiome-dependent variability.

### 3. Cognition, Microbiome & Laxation
- **Executive function (PMID 41825740, Alvarado et al., *J Nutr* 2026; n=42, 45–75 y, 18 g/d × 4 wk crossover):** Faster flanker reaction times (congruent -9.8 ms, FDR P = 0.01; incongruent -14.2 ms, FDR P = 0.003) and ~4-fold higher *Parabacteroides* (FDR P < 0.001). Mediation was non-significant (moderation only); awaits replication.
- **Laxation & GI tolerance:** 20 g/d × 10 d (n=36, PMID 23427334) raised 5-day fecal wet weight (P ≤ 0.0007) without altering transit time; 12 g/d × 14 d (n=20, PMID 20090313) was well tolerated with mild-to-moderate GI symptoms.
- **Confounded SCF+Fish Oil trials (PMID 40754387 & PMID 43148836, 50–75 y):** 33 g/d SCF + 7.7 g/d EPA+DHA × 30 d remodeled plasma lipidomics (lower ceramides/triglycerides) and gut transcriptional/microbial profiles vs maltodextrin + corn oil, but effects cannot be separated from omega-3 PUFAs.

## Pharmacokinetics, First-Pass & Safety
- **Bioavailability & fermentation:** Negligible intact polymer absorption or hepatic first-pass metabolism (only minor free sugars are absorbed). Colonic bacteria slowly ferment part of SCF into SCFAs (acetate, propionate, butyrate) used locally or via portal circulation; unfermented fiber adds fecal bulk.
- **LiverTox & interactions:** Absent from NIH LiverTox; no human hepatotoxicity reported. Low viscosity limits physical drug binding, with no known CYP450/P-gp inhibition.
- **Regulatory thresholds:** No EFSA or NIH toxic UL is established. EFSA sets **25 g/day** total dietary fiber AI for adults (EFSA Journal 2010;8(3):1462). The US FDA (June 2018) exercises enforcement discretion permitting resistant maltodextrin/dextrin declaration as dietary fiber.

## Key Gaps
- Zero RCTs with fracture, CVD event, dementia, or mortality endpoints.
- Lipid meta-analysis pools corn-derived fibers broadly rather than isolated SCF alone.
- Substantial microbiome-dependent responder heterogeneity (post-RYGB and cognition trials).

```json
{
  "id": "soluble_corn_fiber",
  "tier": 2,
  "category": "cardio",
  "name_fr": "Fibre de maïs soluble (SCF)",
  "name_en": "Soluble Corn Fiber (SCF)",
  "subtitle_fr": "Fibre prébiotique peu visqueuse : lipides modestement réduits, rétention calcique osseuse et tolérance digestive élevée, sans preuve clinique dure sur le vieillissement.",
  "subtitle_en": "Low-viscosity prebiotic fiber: modest LDL-C reduction across corn-fiber RCTs, bone calcium retention, and strong GI tolerability, without hard aging endpoints.",
  "verdict_fr": "Niveau 2 (preuves humaines modérées et ciblées). La fibre de maïs soluble (SCF) est une fibre prébiotique fermentescible sûre, utile pour combler le déficit en fibres alimentaires (AJR/AS EFSA 25 g/j). Des essais randomisés montrent un bénéfice modeste sur le cholestérol LDL/total (méta-analyse élargie aux fibres de maïs), la rétention calcique osseuse et la masse fécale, ainsi qu'un signal cognitif isolé à court terme. En revanche, les effets sur la glycémie à jeun, la CRP, la tension artérielle, la satiété isocalorique et la mortalité/fractures restent non démontrés ou nuls.",
  "verdict_en": "Tier 2 (moderate, targeted human evidence). Soluble corn fiber (SCF) is a safe, fermentable prebiotic fiber useful for closing the dietary fiber gap (EFSA AI 25 g/day). Human trials support modest LDL-C and total cholesterol lowering (meta-analysis spanning corn-derived fibers broadly), improved bone calcium retention/absorption, increased fecal wet weight, and a single short-term executive-function signal. However, chronic glycemic control, CRP, blood pressure, isocaloric satiety, and hard aging endpoints (fractures, CVD events, survival) remain unproven or null.",
  "profile_fr": "Glucide non digestible de faible viscosité obtenu par hydrolyse enzymatique de l'amidon de maïs (classé réglementairement avec les dextrines/maltodextrines résistantes, ex. PROMITOR). Ses liaisons glucosidiques résistantes (α-1,2, α-1,3, α-1,6) échappent largement aux amylases de l'intestin grêle et atteignent le côlon, où la fermentation bactérienne enrichit sélectivement des genres tels que Parabacteroides et produit des acides gras à chaîne courte (acétate, propionate, butyrate). À la différence du psyllium ou du bêta-glucane, son absence de gel limite l'impact sur la vidange gastrique et l'appétit, tout en facilitant son incorporation sans épaississement dans les boissons ou repas.",
  "profile_en": "Low-viscosity, non-digestible carbohydrate produced by enzymatic hydrolysis of corn starch (regulated alongside resistant maltodextrin/dextrin, e.g., PROMITOR). Its enzyme-resistant glycosidic linkages (α-1,2, α-1,3, α-1,6) largely escape small-intestinal amylases and reach the colon, where microbial fermentation selectively enriches taxa such as Parabacteroides and generates short-chain fatty acids (acetate, propionate, butyrate). Unlike viscous gel-forming fibers (psyllium, beta-glucan), its low viscosity limits effects on gastric emptying and appetite while enabling effortless blending into beverages and foods.",
  "dose_form_fr": "Poudre soluble (généralement titrée à 70–85 % de fibres alimentaires, sans arôme) à diluer dans de l'eau, une boisson chaude ou froide ou un yaourt. Doses étudiées dans les essais randomisés adultes : 10 à 20 g de fibres/j (rétention calcique, laxation, fonction exécutive à 18 g/j) et jusqu'à 33 g/j en co-supplémentation avec des oméga-3. Une titration progressive (ex. 5–10 g/j puis hausse vers 10–20 g/j en prises fractionnées) optimise le confort digestif, en restant attentif à l'apport total en fibres (AS EFSA : 25 g/j chez l'adulte).",
  "dose_form_en": "Water-soluble powder (commonly standardized to 70–85% dietary fiber, unflavored) mixed into water, hot or cold beverages, or yogurt. Human adult RCT doses span 10–20 g fiber/day (bone calcium retention, fecal bulk, executive function at 18 g/day) and up to 33 g/day in combination trials with fish oil. Gradual titration (e.g., starting at 5–10 g/day and increasing to 10–20 g/day in divided servings) optimizes gastrointestinal comfort within total dietary fiber targets (EFSA AI: 25 g/day for adults).",
  "safety_fr": "Aucune limite supérieure toxique (UL) n'a été fixée par l'EFSA ni par les NIH pour la SCF ; l'EFSA définit un apport suffisant global de 25 g/j de fibres chez l'adulte et la FDA autorise sa déclaration comme fibre alimentaire (discrétion d'application de juin 2018). Effets indésirables dose-dépendants limités au tube digestif : ballonnements, flatulences ou selles molles légers à modérés (bien tolérés entre 12 et 20 g/j dans les RCT). Absente de la base LiverTox (aucune hépatotoxicité humaine rapportée). Prudence chez les personnes souffrant de syndrome de l'intestin irritable (sensibilité à la fermentation), de sténose digestive ou d'antécédents de chirurgie bariatrique. Risque d'interaction médicamenteuse physique jugé faible (faible viscosité), mais espacer par prudence les prises élevées des médicaments à marge thérapeutique étroite.",
  "safety_en": "Neither EFSA nor NIH has established a toxic Upper Limit (UL) for SCF; EFSA sets an Adequate Intake of 25 g/day for total adult dietary fiber, and the FDA exercises enforcement discretion permitting dietary fiber labeling (June 2018 guidance). Adverse effects are dose-dependent and confined to mild-to-moderate GI symptoms (bloating, gas, softer stools), well tolerated at 12–20 g/day in adult RCTs. Not listed in NIH LiverTox, with no reported human hepatotoxicity. Exercise caution in irritable bowel syndrome, bowel strictures, or severe dysbiosis/post-bariatric anatomy. Physical drug-binding risk is low due to minimal viscosity, though separating large fiber doses from narrow-therapeutic-index oral drugs remains prudent.",
  "human_evidence_fr": "Une méta-analyse d'essais randomisés sur les fibres dérivées du maïs chez l'adulte (PMID 42829185, 2026) montre une baisse du cholestérol total (-7,93 mg/dL) et du LDL-C (-8,82 mg/dL), sans effet sur la glycémie, la tension, le poids ou la CRP (fibres de maïs au sens large, pas uniquement SCF isolée). Sur l'os : hausse de la rétention calcique (+4,8 % à 10 g/j ; +7 % à 20 g/j) chez 14 femmes ménopausées (PMID 27465372), absorption calcique accrue chez l'adolescente (PMID 27281813), gain DXA à 1 an chez les filles seules (MetA-Bone, PMID 41936980), mais effet nul après bypass RYGB (PMID 34888663). Un essai croisé (n=42, 45–75 ans, 18 g/j × 4 sem., PMID 41825740) note des temps de réaction améliorés (flanker) sans médiation microbienne significative. Hausse du poids fécal à 20 g/j (PMID 23427334). Les essais SCF+huile de poisson (PMID 40754387) sont confondus par les oméga-3.",
  "human_evidence_en": "A 2026 systematic review and meta-analysis of adult RCTs on corn-derived dietary fibers (PMID 42829185) found lower total cholesterol (-7.93 mg/dL) and LDL-C (-8.82 mg/dL), with null effects on glycemic control, other lipids, blood pressure, anthropometrics, and CRP (caveat: encompasses broader corn fibers, not isolated SCF alone). For bone: dose-dependent calcium retention gains (+4.8% at 10 g/d, +7% at 20 g/d) in 14 postmenopausal women (PMID 27465372), higher calcium absorption in adolescent girls (PMID 27281813), 1-year DXA BMC/BMD gain in girls only (MetA-Bone, PMID 41936980), but null post-RYGB change (+3.4%, 95% CI -6.7 to +13.6%; PMID 34888663). One 4-week crossover RCT (n=42, 45–75 y, 18 g/d; PMID 41825740) improved flanker reaction times without significant mediation. Fecal wet weight increased at 20 g/d (PMID 23427334). SCF+fish oil trials (PMID 40754387) are confounded by EPA/DHA.",
  "pk_liver_fr": "Absorption systémique quasi nulle du polymère intact : la SCF résiste majoritairement à l'hydrolyse enzymatique et à l'absorption dans l'intestin grêle, évitant tout passage hépatique significatif de premier ordre pour la fraction fibreuse (seuls les sucres libres résiduels mineurs sont absorbés). Elle est fermentée lentement et partiellement dans le côlon en acides gras à chaîne courte (acétate, propionate, butyrate) absorbés par les colonocytes puis acheminés via la veine porte (métabolisme énergétique et signalisation métabolique), tandis que la fraction non fermentée augmente la masse fécale. Absence d'inhibition ou d'induction connue des cytochromes CYP450 ou de la P-gp ; aucune monographie LiverTox ni signal d'hépatotoxicité clinique humaine (les modèles murins de dysbiose sévère avec fibres solubles purifiées ne s'extrapolent pas aux doses usuelles humaines).",
  "pk_liver_en": "Intact polymeric SCF has negligible systemic oral bioavailability: it largely resists small-intestinal enzymatic hydrolysis and absorption, bypassing hepatic first-pass metabolism for the fiber fraction (only minor residual free sugars are absorbed). In the colon, gut microbes slowly ferment a portion into short-chain fatty acids (acetate, propionate, butyrate), which feed colonocytes or enter the portal vein for host energy and signaling, while unfermented material increases fecal bulk. No known inhibition or induction of hepatic CYP450 enzymes or intestinal P-gp transporters exists, and SCF has no NIH LiverTox monograph or clinical hepatotoxicity signal in humans (extreme murine dysbiosis models with purified fermentable fibers do not generalize to standard human intake).",
  "pmids": [
    "42829185",
    "27465372",
    "27281813",
    "41936980",
    "34888663",
    "41825740",
    "23427334",
    "40754387"
  ],
  "refs": [
    {
      "label": "PubMed 42829185 — Cheng et al. 2026 (Meta-analysis, lipids)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42829185/"
    },
    {
      "label": "PubMed 27465372 — Jakeman et al. 2016 (Postmenopausal Ca retention)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27465372/"
    },
    {
      "label": "PubMed 41825740 — Alvarado et al. 2026 (Executive function RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41825740/"
    },
    {
      "label": "PubMed 41936980 — Palacios et al. 2026 (MetA-Bone 1-y RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41936980/"
    },
    {
      "label": "FDA Guidance — Isolated Non-Digestible Carbohydrates as Dietary Fiber (2018)",
      "url": "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/guidance-industry-declaration-certain-isolated-or-synthetic-non-digestible-carbohydrates-dietary"
    },
    {
      "label": "EFSA Journal 2010;8(3):1462 — DRVs for Carbohydrates & Dietary Fibre",
      "url": "https://doi.org/10.2903/j.efsa.2010.1462"
    }
  ]
}
```