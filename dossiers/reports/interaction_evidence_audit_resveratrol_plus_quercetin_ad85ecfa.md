<!-- task_key=interaction_evidence_audit:resveratrol_plus_quercetin | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Resveratrol + Quercetin

**Verdict:** `CAUTION` (Severity `2/4`) — Good short-term tolerability at typical OTC doses in healthy adults, **unproven human synergy** (the popular sulfation-blockade bioavailability claim failed in vivo), and **clinically relevant overlapping CYP/transporter liability** for prescription-drug users.

### 1. Pharmacokinetic Interaction (The Sulfation-Blockade Hypothesis)
- **In vitro rationale:** De Santi et al. (2000) demonstrated potent inhibition of resveratrol sulfation in human liver and duodenal cytosol by quercetin (`IC50` 12 ± 2 pM liver; 15 ± 2 pM duodenum; non-competitive/mixed kinetics, PMID 10923862, 11055264) and inhibition of hepatic glucuronidation (`IC50` 10 ± 1 µM, PMID 11197066).
- **Human steady-state reality:** In an open-label, within-subject steady-state trial in 8 healthy volunteers (la Porte et al., 2010, PMID 20528005), **quercetin 500 mg twice daily did not alter trans-resveratrol (2000 mg twice daily) exposure** (`AUC(12)` 3558 ± 2195 ng·h/mL; `Cmax` 1274 ± 790 ng/mL with a standard breakfast). Notably, a high-fat breakfast *reduced* resveratrol `AUC(12)` by 45% and `Cmax` by 46%, and diarrhea occurred in 6/8 subjects (attributable to high-dose resveratrol).

### 2. Human Clinical Efficacy Evidence
- **Isolated RQ combination RCT:** McAnulty et al. (2013, PMID 23980734) randomized 14 athletes (double-blind crossover; 120 mg resveratrol + 225 mg quercetin/day for 6 days, then 240 mg + 450 mg on day 7 pre-exercise). Post-exercise plasma F2-isoprostanes increased less with RQ (+68%) than placebo (+137%, interaction `p = 0.039`), but protein carbonyls, FRAP, ORAC, TEAC, IL-8, and CRP were unchanged. No single-agent arms were included, so true synergy cannot be concluded.
- **Multi-ingredient RCTs (confounded):**
  - Soare et al. (2014, PMID 24659610): 6-month single-blind RCT (`n = 56` non-obese adults) testing a 10-supplement stack including 100 mg resveratrol + 650 mg quercetin showed **no effect** on arterial stiffness, endothelial function, BP, lipids, glucose/insulin, IGF-1, or inflammatory/oxidative markers.
  - Pfahler & Knepper (2026, PMID 42954735): 24-month open-label phase 2a RCT (`n = 38`, early/intermediate AMD) reported reduced central drusen volume with resveratrol + quercetin + curcumin vs curcumin alone (-13.4% vs +6.9%, `p = 0.02`; BCVA +0.8 vs -2.1 letters, `p = 0.08`). Preliminary and confounded by curcumin.

### 3. Drug-Interaction & Safety Profile (Why CAUTION, Severity 2)
No human DDI trial has tested the *combined* RQ stack alongside prescription drugs, so risk is inferred from verified single-agent human studies:
- **CYP2C9 (convergent inhibition):** Resveratrol 1 g/day × 4 weeks inhibited phenotypic CYP2C9, CYP3A4, and CYP2D6 (and induced CYP1A2) in 42 healthy volunteers (Chow et al., 2010, PMID 20716633). Quercetin 500 mg BID × 10 days inhibited CYP2C9-mediated diclofenac clearance (90% CIs outside 0.80–1.25; Bedada & Neerati, 2018, PMID 29168292). EFSA (2016, doi:10.2903/j.efsa.2016.4368) noted CYP2C9 inhibition by trans-resveratrol sulfate, and Commission Implementing Decision (EU) 2016/1190 authorizes synthetic trans-resveratrol up to 150 mg/day for adults with a label advising medical supervision when taking medicines.
- **P-glycoprotein:** Quercetin 500 mg TID × 7 days increased fexofenadine `AUC` by 55% and `Cmax` by 68% while reducing oral clearance by 37% (`n = 12`, Kim et al., 2009, PMID 19221726).
- **CYP3A4/5 (divergent signals):** Resveratrol inhibits phenotypic CYP3A4 (Chow 2010), whereas repeated quercetin *decreased* oral midazolam `AUC0-∞` in CYP3A5*1 carriers (`n = 18`, Duan et al., 2012, PMID 21680781) and trended downward orally (GMR 0.82, 90% CI 0.61–1.10; `n = 10`) with an opposite IV tendency (Nguyen et al., 2015, PMID 25988261) — complicating net prediction.
- **Hemostasis:** Both down-regulate stimulated tissue factor in vitro (Di Santo et al., 2003, PMID 12871381). A pilot study with Quercetin Phytosome® found no bleeding-time or INR shift with antiplatelets (`n = 30`), warfarin/dabigatran (`n = 20`), or metformin (`n = 12`; Riva et al., 2019, PMID 30226032), but combined RQ hemostasis effects remain untested.

### 4. Clinical Guidance
For **prescription drug users** (especially narrow-therapeutic-index CYP2C9/CYP3A/CYP2D6/P-gp substrates, anticoagulants, antiplatelets, NSAIDs, or immunosuppressants), frame co-use strictly as a **physician/pharmacist discussion** — never self-adjust medications or rely on personal dosing assumptions.

```json
{
  "id": "resveratrol_plus_quercetin",
  "pair_a": "Resveratrol",
  "pair_b": "Quercetin",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Resvératrol + Quercétine",
  "name_en": "Resveratrol + Quercetin",
  "subtitle_fr": "Synergie de biodisponibilité non confirmée chez l'humain ; vigilance sur les interactions CYP2C9, CYP3A et P-gp",
  "subtitle_en": "Unconfirmed human bioavailability synergy; caution for overlapping CYP2C9, CYP3A, and P-gp drug interactions",
  "verdict_fr": "Prudence (sévérité 2/4). Aucune toxicité aiguë propre à l'association n'a été rapportée aux doses courantes chez l'adulte sain, mais la « synergie » pharmacocinétique souvent mise en avant (blocage de la sulfatation du resvératrol par la quercétine) ne s'est pas confirmée chez l'humain à l'état d'équilibre (PMID 20528005). Les essais cliniques combinés restent peu nombreux, de petite taille et ne démontrent pas d'effet supra-additif isolé. Le verdict « Prudence » repose surtout sur le risque cumulatif d'interactions médicamenteuses : chaque polyphénol modifie chez l'humain les enzymes CYP2C9 et CYP3A (ainsi que la P-gp pour la quercétine). Toute prise concomitante avec un traitement sur ordonnance impose l'avis d'un médecin ou d'un pharmacien.",
  "verdict_en": "Caution (severity 2/4). No unique acute toxicity of the combination has been reported in healthy adults at typical supplemental intakes, yet the widely marketed pharmacokinetic 'bioavailability boost' via sulfation blockade failed to replicate at steady state in humans (PMID 20528005). Direct human trials of the pair are scarce, small, and lack single-agent comparator arms needed to prove true synergy. The CAUTION classification primarily reflects overlapping drug-interaction liability: both polyphenols independently modulate human CYP2C9 and CYP3A activity, and quercetin additionally inhibits P-glycoprotein (P-gp). Anyone taking prescription medications should discuss this combination with a physician or pharmacist before starting.",
  "mechanism_fr": "Pharmacocinétique : in vitro (foie et duodénum humains), la quercétine inhibe puissamment la sulfatation (CI50 12 ± 2 pM et 15 ± 2 pM) et la glucuronoconjugaison (CI50 10 ± 1 µM) du resvératrol. Toutefois, in vivo chez l'humain, 500 mg×2/j de quercétine n'ont pas modifié l'exposition au trans-resvératrol (2000 mg×2/j) ; en revanche, un repas riche en graisses a réduit son ASC de 45 % et sa Cmax de 46 %. Côté interactions médicamenteuses, le resvératrol inhibe les indices humains de CYP3A4, CYP2D6 et CYP2C9 (et induit CYP1A2), tandis que la quercétine inhibe CYP2C9 et la pompe d'efflux P-gp et module CYP3A de façon variable selon le site et le génotype CYP3A5. Pharmacodynamie : réduction in vitro du facteur tissulaire et signal antioxydant modeste.",
  "mechanism_en": "Pharmacokinetics: in human liver and duodenum cytosol in vitro, quercetin potently inhibits resveratrol sulfation (IC50 12 ± 2 pM and 15 ± 2 pM) and glucuronidation (IC50 10 ± 1 µM). However, in humans at steady state, quercetin 500 mg twice daily did not alter trans-resveratrol (2000 mg twice daily) exposure; conversely, a high-fat meal cut resveratrol AUC(12) by 45% and Cmax by 46%. For drug-interaction pathways, resveratrol inhibits human CYP3A4, CYP2D6, and CYP2C9 phenotypic indices (and induces CYP1A2), whereas quercetin inhibits CYP2C9 and P-gp efflux and shows divergent, CYP3A5-dependent CYP3A modulation. Pharmacodynamics: overlapping antioxidant signaling and in vitro suppression of stimulated vascular tissue factor expression.",
  "clinical_evidence_fr": "PK humaine directe : la Porte et al. 2010 (n=8, essai ouvert intra-sujet) n'ont observé aucun effet de la quercétine (500 mg×2/j) sur la PK du trans-resvératrol (2000 mg×2/j ; diarrhée chez 6/8 sujets). Essai croisé double aveugle isolé : McAnulty et al. 2013 (n=14 athlètes, 120/225 mg×6 j puis 240/450 mg avant effort) montrent une moindre hausse des F2-isoprostanes (+68 % vs +137 %, p=0,039), sans effet sur IL-8, CRP ni carbonyles protéiques, et sans bras individuels. Essais multi-ingrédients : Soare et al. 2014 (n=56, 6 mois, 10 compléments) est neutre sur la santé cardiométabolique ; Pfahler et al. 2026 (n=38, phase 2a ouverte, DMLA, 24 mois) associent resvératrol+quercétine+curcumine à une baisse du volume de drusen (-13,4 % vs +6,9 %, p=0,02). Preuves DDI humaines séparées : Chow 2010 (n=42), Bedada 2018 (n=12), Kim 2009 (n=12).",
  "clinical_evidence_en": "Direct human PK: la Porte et al. 2010 (n=8, open-label steady-state) found no effect of quercetin (500 mg BID) on trans-resveratrol PK (2000 mg BID; diarrhea in 6/8 subjects). Isolated RCT: McAnulty et al. 2013 (n=14 athletes, DB-PC crossover; 120/225 mg for 6 days, 240/450 mg pre-exercise) reported blunted post-exercise F2-isoprostanes (+68% vs +137%, p=0.039) with no effect on IL-8, CRP, protein carbonyls, or plasma antioxidant capacity, and no single-agent arms. Multi-ingredient RCTs: Soare et al. 2014 (n=56, 6 months, 10-supplement stack) was null for cardiometabolic markers; Pfahler et al. 2026 (n=38, open-label phase 2a in AMD, 24 months) linked resveratrol+quercetin+curcumin to lower central drusen volume (-13.4% vs +6.9% vs curcumin alone, p=0.02). Separate human DDI studies: Chow 2010 (n=42), Bedada 2018 (n=12), and Kim 2009 (n=12).",
  "guidance_fr": "Chez l'adulte en bonne santé sans traitement médicamenteux, ne pas présumer d'un gain prouvé d'absorption lié à l'association et respecter le cadre réglementaire applicable (dans l'UE, le trans-resvératrol en tant que nouvel aliment est autorisé jusqu'à 150 mg/jour chez l'adulte avec mention de surveillance médicale en cas de prise de médicaments). Les fortes doses de resvératrol exposent à des troubles digestifs (diarrhées). En présence d'un traitement sur ordonnance — notamment substrats CYP2C9 (warfarine, AINS comme le diclofénac, losartan), CYP3A4/5, CYP2D6, P-gp (ex. fexofénadine, immunosuppresseurs), anticoagulants ou antiagrégants — toute utilisation combinée doit impérativement être discutée avec un médecin ou un pharmacien (pas de conseil de posologie personnalisé).",
  "guidance_en": "For healthy adults taking no medications, do not assume proven bioavailability synergy from stacking the two polyphenols, and note regulatory limits where applicable (in the EU, synthetic trans-resveratrol novel food supplements are capped at 150 mg/day for adults with a required medical-supervision warning alongside medications). High resveratrol doses carry gastrointestinal risk (notably diarrhea). For anyone taking prescription medications—especially CYP2C9 substrates (e.g., warfarin, diclofenac/NSAIDs, losartan), CYP3A4/5 or CYP2D6 substrates, P-gp substrates (e.g., fexofenadine, select immunosuppressants), anticoagulants, or antiplatelets—discuss this combination with a physician or pharmacist before use (no personal dosing advice is provided). Evidence of combined clinical drug interactions in patients remains unstudied.",
  "pmids": [
    "20528005",
    "23980734",
    "10923862",
    "42954735",
    "24659610",
    "20716633",
    "29168292",
    "19221726"
  ],
  "refs": [
    {
      "label": "la Porte et al. (2010) — Clin Pharmacokinet: Resveratrol + Quercetin steady-state PK (PMID 20528005)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20528005/"
    },
    {
      "label": "McAnulty et al. (2013) — Appl Physiol Nutr Metab: RQ crossover RCT in athletes (PMID 23980734)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23980734/"
    },
    {
      "label": "Chow et al. (2010) — Cancer Prev Res: Resveratrol CYP/phase II DDI study (PMID 20716633)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20716633/"
    },
    {
      "label": "Bedada & Neerati (2018) — Phytother Res: Quercetin CYP2C9 inhibition (PMID 29168292)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29168292/"
    },
    {
      "label": "Kim et al. (2009) — Eur J Clin Pharmacol: Quercetin P-gp inhibition (PMID 19221726)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19221726/"
    },
    {
      "label": "EUR-Lex — Commission Implementing Decision (EU) 2016/1190: trans-resveratrol Novel Food",
      "url": "https://eur-lex.europa.eu/eli/dec_impl/2016/1190/oj"
    }
  ]
}
```