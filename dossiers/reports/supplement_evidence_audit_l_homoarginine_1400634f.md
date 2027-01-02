<!-- task_key=supplement_evidence_audit:l_homoarginine | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: L-Homoarginine (`l_homoarginine`)

**Verdict: `TIER_3` (Insufficient / Preliminary Human Clinical Evidence)** | **Category:** `cardio`

## 1. Executive Assessment
L-Homoarginine (L-hArg) is an endogenous, non-proteinogenic cationic amino acid synthesized mainly in the kidney via AGAT (L-arginine:glycine amidinotransferase) from L-arginine and L-lysine. Low circulating L-hArg frequently correlates with higher cardiovascular morbidity and mortality, but biomarker status does not prove interventional efficacy. Only **one** small human oral supplementation RCT exists (`n=20` healthy young adults, 4 weeks), and all vascular, cognitive, and hepatic secondary outcomes were null.

## 2. Human Clinical Evidence & Causality
- **Foundational PK Crossover RCT (PMID 27434056, Atzler et al., *Br J Clin Pharmacol* 2016):** Double-blind, randomized, placebo-controlled crossover trial (`n=20` healthy young volunteers, 125 mg/day oral L-hArg × 4 weeks). Primary PK endpoints confirmed systemic absorption, but secondary endpoints showed **no change** vs baseline in FMD, PWV, AIx, corticospinal/cortical excitability (MT, ICI, ICF), L-arginine, ADMA, or routine labs.
- **Cognitive Substudy (PMID 29396070, Schönhoff et al., *J Clin Neurosci* 2018):** Memory, learning, and attention in the same 20-subject cohort over 4 weeks showed neither benefit nor acute neurocognitive impairment.
- **Liver Biomarker Study (PMID 36997574, Aghdassi et al., *Sci Rep* 2023):** Combined observational cohorts (`n=7,638`) with a 125 mg/day × 4-week clinical supplementation analysis. Endogenous L-hArg correlated positively with ALT, AST, GGT, Fib-4, and liver fat in men, yet exogenous supplementation did **not** alter liver biomarkers.
- **Population PK Simulation (PMID 35618975, Kleist et al., *Amino Acids* 2022):** In silico modeling of the `n=20` dataset predicted **25 mg/day** would keep trough concentrations within `2.0–4.1 µmol/L` in ~94% of older and ~96% of younger simulated adults; this lower dose remains clinically untested.
- **Causality & Divergent Epidemiology:** Young Finns (`n=2,106`, 10-yr follow-up) plus large **Mendelian randomization** (PMID 28442717, Seppälä et al., *Sci Rep* 2017) found **no causal association** between serum L-hArg and cardiometabolic disease risk, while baseline L-hArg predicted hyperglycemia/abdominal obesity in men and T2D in women. A 2025 Chinese nested case-control (`321` IS cases / `321` controls; PMID 39277534, Mu et al., *Nutr Metab Cardiovasc Dis* 2025) linked highest-quartile hArg to higher ischemic stroke risk (`OR 2.46, 95% CI 1.39–4.35`). Indirectly, 9-day oral `NaNO3` raised endogenous L-hArg by `+24%` in healthy young men (PMID 36142560, Tsikas et al., *Int J Mol Sci* 2022).
- **Preclinical Caution Signal:** In obese ZSF1 rats with HFpEF (PMID 36043453, Büttner et al., *ESC Heart Fail* 2022), L-hArg failed to improve diastolic relaxation and increased cardiac collagen fibrosis (`+57%`, `p=0.027`; `Col1a1 +48%`).

## 3. Oral PK, First-Pass Fate & Transport
- **Absorption (PMID 27434056):** Rapid uptake (`Tmax=1 h`). From baseline `2.87 ± 0.91 µmol/L`, `125 mg` increased `Cmax` by `+8.74 ± 4.46 µmol/L` (single) and `+17.3 ± 4.97 µmol/L` (4 wk); `AUC0-24h` rose from `63.5 ± 28.8` to `225 ± 78.5 µmol·L⁻¹·h`. Absolute oral bioavailability (`%`) and terminal half-life are unquantified in humans (no IV comparator).
- **Catabolism:** Hepatic/renal mitochondrial **AGXT2** transaminates L-hArg to 6-guanidino-2-oxocaproic acid (GOCA) in HepG2 cells and mice (PMID 27752063, Rodionov et al., *Sci Rep* 2016). **Arginase** hydrolyzes L-hArg to L-lysine (`~8%` rise in plasma L-lysine at 4 wk, `p=0.008`; PMID 31028716, Bollenbach et al., *Anal Biochem* 2019).
- **Cellular Uptake (PMID 28684763, Chafai et al., *Sci Rep* 2017):** Substrate of CAT1 (`KM=175 ± 7 µM`), CAT2B (`KM=523 ± 35 µM`), and CAT2A; competitively inhibited by L-arginine and ADMA at physiological concentrations.

## 4. Safety, LiverTox & Regulatory Limits
- **Tolerability:** 125 mg/day × 4 weeks caused no serious adverse events or shifts in routine, cognitive, or hepatic labs (PMIDs 27434056, 29396070, 36997574). Chronic (>4-week) toxicology is lacking.
- **LiverTox:** No entry or DILI monograph in NIH/NIDDK LiverTox (`NBK547852`).
- **Regulatory:** No EFSA UL, no NIH/FDA RDA/UL, and no broad EU Novel Food authorization (Reg. (EU) 2015/2283).
- **Interactions & Caution:** Competitive CAT1 uptake with L-arginine/ADMA; caution in HFpEF/fibrotic heart disease given rat fibrosis data (PMID 36043453).

## 5. Rationale for `TIER_3`
L-Homoarginine lacks Phase II/III efficacy RCTs, meta-analyses, and Mendelian randomization causality, precluding `TIER_1`/`TIER_2`. Conversely, absence of acute toxicity or LiverTox hepatotoxicity precludes `TIER_4`. `TIER_3` accurately reflects promising biomarker biology awaiting powered clinical outcome trials.

```json
{
  "id": "l_homoarginine",
  "tier": 3,
  "category": "cardio",
  "name_fr": "L-Homoarginine",
  "name_en": "L-Homoarginine",
  "subtitle_fr": "Acide aminé non protéinogène : biomarqueur vasculaire solide, mais un seul petit essai humain (n=20) sans bénéfice clinique démontré.",
  "subtitle_en": "Non-proteinogenic amino acid: strong vascular risk biomarker, yet only one small human trial (n=20) with no proven clinical benefit.",
  "verdict_fr": "Niveau 3 (Preuves humaines insuffisantes / préliminaires). Bien que de faibles taux sanguins de L-homoarginine prédisent la mortalité cardiovasculaire dans plusieurs cohortes, la randomisation mendélienne ne confirme aucun effet causal cardiométabolique (PMID 28442717). Un seul essai croisé randomisé chez l'humain sain (n=20, 125 mg/j × 4 semaines) a validé la hausse plasmatique sans modifier la fonction endothéliale, la cognition ni les biomarqueurs hépatiques. Aucun essai clinique de phase II/III ou méta-analyse sur le vieillissement n'est disponible à ce jour ; son usage en complément grand public reste prématuré.",
  "verdict_en": "Tier 3 (Insufficient / preliminary human evidence). Although low endogenous L-homoarginine predicts cardiovascular mortality in multiple cohorts, Mendelian randomization finds no causal cardiometabolic protection (PMID 28442717). Only one small randomized crossover trial in healthy adults (n=20, 125 mg/day × 4 weeks) has been published, raising plasma levels without changing endothelial function, cognition, or liver markers. With zero disease-population outcome RCTs or meta-analyses of supplementation, routine OTC use for healthy aging remains premature pending larger clinical trials.",
  "profile_fr": "Acide aminé cationique endogène homologue de la L-arginine, synthétisé principalement dans le rein à partir de L-arginine et de L-lysine par l'enzyme AGAT (L-arginine:glycine amidinotransférase). Faible substrat de la NO synthase (NOS) et inhibiteur modeste de l'arginase in vitro, il entre en compétition avec la L-arginine et l'ADMA via les transporteurs cationiques CAT1, CAT2A et CAT2B (PMID 28684763). Son profil d'intérêt vise la santé cardiovasculaire et cérébrovasculaire, mais l'intérêt clinique actuel repose surtout sur son rôle de biomarqueur plutôt que sur une supplémentation exogène validée.",
  "profile_en": "Endogenous cationic non-proteinogenic homolog of L-arginine, synthesized mainly in the kidney from L-arginine and L-lysine via AGAT (L-arginine:glycine amidinotransferase). Acting as a weak nitric oxide synthase (NOS) substrate and weak arginase inhibitor in vitro, it competes with L-arginine and ADMA for cellular uptake via cationic amino acid transporters CAT1, CAT2A, and CAT2B (PMID 28684763). Research focuses on cardiovascular and cerebrovascular aging, though current evidence supports biomarker stratification far more than validated exogenous supplementation.",
  "dose_form_fr": "Aucune posologie clinique thérapeutique ni limite supérieure officielle (EFSA, NIH ou FDA) n'existe. La seule étude d'intervention humaine publiée utilisait 125 mg/j par voie orale (gélules) pendant 4 semaines chez de jeunes adultes sains (PMID 27434056), entraînant une accumulation plasmatique notable (multipliée par 7 au pic après 4 semaines). Une modélisation pharmacométrique ultérieure suggère qu'une dose réduite de 25 mg/j suffirait théoriquement à maintenir les concentrations dans l'intervalle physiologique de référence (2,0–4,1 µmol/L) (PMID 35618975), mais cette dose n'a pas encore été testée en essai d'efficacité clinique.",
  "dose_form_en": "No therapeutic dose or official upper limit (EFSA, NIH, or FDA) is established. The sole published human supplementation trial administered 125 mg/day orally (capsules) for 4 weeks in healthy young adults (PMID 27434056), achieving supraphysiological plasma peaks (~7-fold elevation after 4 weeks). Follow-up pharmacometric modeling suggests 25 mg/day may better maintain trough concentrations within healthy reference ranges (2.0–4.1 µmol/L) (PMID 35618975), though this lower regimen remains purely simulated and untested in clinical outcome trials.",
  "safety_fr": "Tolérance aiguë favorable à 125 mg/j sur 4 semaines (aucun effet indésirable grave, bilan biologique, cognition et paramètres hépatiques inchangés ; PMID 27434056, 29396070, 36997574). Aucune monographie d'hépatotoxicité n'est répertoriée dans LiverTox (NBK547852). Limites majeures : absence de données de toxicologie chronique au-delà de 4 semaines, statut « Nouvel Aliment » (UE 2015/2283) non autorisé à grande échelle, et absence de limite maximale EFSA/NIH. Interactions potentielles : compétition sur CAT1 avec la L-arginine et l'ADMA. Un signal préclinique chez le rat HFpEF a montré une fibrose myocardique accrue (+57 % de collagène ; PMID 36043453), appelant à la prudence en cas d'insuffisance cardiaque.",
  "safety_en": "Short-term tolerability at 125 mg/day for 4 weeks was favorable, with no serious adverse events and unchanged routine labs, cognition, and liver biomarkers (PMID 27434056, 29396070, 36997574). No hepatotoxicity monograph exists in LiverTox (NBK547852). Key caveats: no long-term safety data beyond 4 weeks, no established EFSA/NIH upper limit, and no broad EU Novel Food (2015/2283) authorization. Theoretical interaction: competitive CAT1 transport with L-arginine and ADMA. In an obese rat HFpEF model, supplementation increased cardiac collagen fibrosis (+57%; PMID 36043453), warranting caution in heart failure populations.",
  "human_evidence_fr": "Un seul essai contrôlé randomisé croisé en double aveugle (n=20 jeunes volontaires sains, 125 mg/j × 4 semaines vs placebo ; PMID 27434056) a évalué la pharmacocinétique (critère primaire) : aucune modification de la vasodilatation flux-dépendante (FMD), vitesse d'onde de pouls (PWV), index d'augmentation (AIx), excitabilité corticospinale, L-arginine ni ADMA. Les sous-analyses n'ont montré aucun effet sur la mémoire/attention (PMID 29396070) ni sur les enzymes hépatiques (PMID 36997574). Une étude de randomisation mendélienne (PMID 28442717) conclut à l'absence de causalité cardiométabolique, et une étude cas-témoins chinoise (2025) associe même un quartile élevé au risque d'AVC ischémique (OR 2,46 ; PMID 39277534).",
  "human_evidence_en": "Only one double-blind randomized placebo-controlled crossover trial exists (n=20 healthy young adults, 125 mg/day × 4 weeks; PMID 27434056), powered for pharmacokinetics: secondary endpoints showed null effects on flow-mediated dilation (FMD), pulse wave velocity (PWV), augmentation index (AIx), corticospinal excitability, L-arginine, and ADMA. Substudies confirmed neutral effects on cognition (PMID 29396070) and liver enzymes (PMID 36997574). Mendelian randomization found no causal cardiometabolic protection (PMID 28442717), while a 2025 Chinese nested case-control even linked highest-quartile plasma levels to higher ischemic stroke risk (OR 2.46; PMID 39277534).",
  "pk_liver_fr": "Absorption orale rapide (Tmax = 1 h). Après 125 mg, la concentration basale (2,87 ± 0,91 µmol/L) augmente de +8,74 µmol/L (dose unique) et +17,3 µmol/L (4 semaines), avec une AUC0-24h passant de 63,5 à 225 µmol·L⁻¹·h (PMID 27434056). La biodisponibilité absolue (%) et la demi-vie terminale exacte chez l'humain ne sont pas établies sans bras intraveineux ni modélisation compartimentale. Catabolisme hépatique/rénal : transamination par AGXT2 en acide 6-guanidino-2-oxocaproïque (GOCA) (PMID 27752063) et hydrolyse par l'arginase en L-lysine (+8 % de lysine plasmatique après 4 semaines ; PMID 31028716). Effet nul sur ALT, AST, GGT et PA lors de l'essai (PMID 36997574).",
  "pk_liver_en": "Rapid oral absorption (Tmax = 1 h). A 125 mg dose elevated baseline plasma levels (2.87 ± 0.91 µmol/L) by +8.74 µmol/L (single dose) and +17.3 µmol/L (4 weeks), raising AUC0-24h from 63.5 to 225 µmol·L⁻¹·h (PMID 27434056). Absolute oral bioavailability (%) and terminal half-life remain unquantified in humans without an IV reference arm. Metabolic clearance involves hepatic/renal AGXT2 transamination to 6-guanidino-2-oxocaproic acid (GOCA) (PMID 27752063) and arginase-catalyzed hydrolysis to L-lysine (plasma lysine rose ~8% at 4 weeks; PMID 31028716). Supplementation had no effect on ALT, AST, GGT, or AP (PMID 36997574).",
  "pmids": [
    "27434056",
    "29396070",
    "36997574",
    "35618975",
    "28442717",
    "31028716",
    "27752063",
    "28684763"
  ],
  "refs": [
    {
      "label": "Atzler et al. 2016 — Br J Clin Pharmacol (RCT 125 mg/d PK)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27434056/"
    },
    {
      "label": "Schönhoff et al. 2018 — J Clin Neurosci (Cognitive substudy)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29396070/"
    },
    {
      "label": "Aghdassi et al. 2023 — Sci Rep (Liver biomarkers & trial)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36997574/"
    },
    {
      "label": "Kleist et al. 2022 — Amino Acids (Population PK modeling)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35618975/"
    },
    {
      "label": "Seppälä et al. 2017 — Sci Rep (Mendelian randomization)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28442717/"
    },
    {
      "label": "Rodionov et al. 2016 — Sci Rep (AGXT2 metabolism)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27752063/"
    }
  ]
}
```