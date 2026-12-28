<!-- task_key=interaction_evidence_audit:quercetin_plus_bromelain | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Verdict: SYNERGY (Severity 2/4 — Complementary OTC Pairing with Rx Precautions)

**Quercetin + bromelain** is a widely co-formulated OTC×OTC pairing combining a dietary flavonol with pineapple-stem thiol endopeptidases (*Ananas comosus*). No clinical trial documents toxicity or antagonism between the two compounds themselves. Overall evidence supports **modest, biologically plausible pharmacodynamic complementarity** with favorable short-term tolerability, **not** proven dramatic pharmacokinetic enhancement in humans.

---

### 1. Pharmacokinetic Audit (Absorption, CYP Enzymes, Efflux Transporters)
* **Unproven human bioavailability claim:** Supplement labels commonly assert that bromelain multiplies quercetin absorption. While oral bromelain is absorbed with retained serum proteolytic activity (PMID 37157782) and co-formulations such as Prosta-Q reference absorption enhancement (PMID 10604689), **no dedicated randomized crossover human PK trial** directly compares plasma quercetin AUC or Cmax with versus without bromelain.
* **Quercetin drug-interaction profile (human PK data):** Repeated high-dose quercetin alters the disposition of several prescription probe substrates in healthy volunteers:
  * **P-glycoprotein (P-gp):** Quercetin 500 mg TID for 7 days increased fexofenadine (60 mg) AUC by **+55%** (*P* < 0.001) and Cmax by **+68%** (*P* = 0.006), lowering oral clearance by **−37%** (n = 12; PMID 19221726). By contrast, effects on intestinal P-gp appear substrate-dependent (variable non-significant reductions with talinolol, n = 10; PMID 24472704).
  * **CYP2E1:** Quercetin 500 mg BID for 10 days raised chlorzoxazone (250 mg) Cmax by **+47.8%**, AUC by **+69.3%**, and half-life by **+36.4%**, reducing apparent oral clearance by **−41.6%** (n = 12; PMID 28983678).
  * **CYP2C9:** Under the same 10-day regimen, quercetin significantly increased diclofenac (100 mg) Cmax, AUC0–∞, and half-life while decreasing oral clearance and 4-hydroxydiclofenac exposure (n = 12; PMID 29168292).
  * **CYP2C8:** Despite in vitro inhibition, 3 weeks of quercetin did **not** inhibit rosiglitazone clearance in humans (GMR AUC∞ 0.98; PMID 16027405).

---

### 2. Pharmacodynamic Synergy & Human Clinical Evidence
* **Chronic prostatitis / CPPS (PMID 10604689):** In a double-blind RCT (n = 30; 15 quercetin vs 13 placebo evaluable), quercetin 500 mg BID for 1 month lowered NIH symptom scores from 21.0 to 13.1 (*P* = 0.003) vs 20.2 to 18.8 with placebo (NS), with ≥25% improvement in 67% vs 20%. A separate **unblinded, open-label** arm (n = 17) taking Prosta-Q (quercetin + bromelain + papain) reported ≥25% improvement in 82%. Because it lacked blinding, a direct comparator arm, papain isolation, and plasma levels, this suggests—but does not prove—synergy.
* **Hospitalized COVID-19 (PMID 34803451):** In a prospective randomized controlled cohort (n = 429) evaluating routine care vs QCB (quercetin + vitamin C + bromelain), CRP and ferritin declined more (*P* < 0.05) and platelet/lymphocyte counts rose more (*P* < 0.05) with QCB, **without reducing clinical event risk**. The QCB arm had more advanced baseline lung findings, and authors called for plasma-level PK and dose-response trials.
* **Multi-ingredient adjuncts:** Post-PLDD lumbar disc herniation supplementation containing quercetin, bromelain, acetyl-L-carnitine, α-lipoic acid, and vitamins (PMID 39274262; n = 52) and histologic prostatitis therapy combining nimesulide, *Serenoa repens*, bromelain, and quercetin (PMID 27208818; n = 140) showed favorable secondary endpoints without reported adverse reactions, though neither isolates quercetin + bromelain.
* **Oral bromelain monotherapy (PMID 37157782):** Meta-analysis (54 qualitative, 39 meta-analyzed studies) found modest pain reduction vs controls (MD −0.27; 95% CI −0.45 to −0.08; n = 9; I² = 29%), minor GI events (flatulence, nausea, headache), and no major health risks.

---

### 3. Safety, Bleeding Nuance & Clinical Framing
* **Hemostasis / bleeding risk:** In vitro bromelain (10 µg/mL) abolished thrombin-induced human platelet aggregation, and oral bromelain (60 mg/kg) reduced rat vessel thrombus formation (PMID 10218125). However, two non-interventional perioperative studies (n = 260; 129 bromelain 1,000–3,000 F.I.P. units/day vs 131 diclofenac 150 mg/day) under LMWH prophylaxis showed **no clinical evidence of enhanced bleeding tendency** vs diclofenac (PMID 21611915).
* **Physician/pharmacist discussion required:** This OTC pair is not a substitute for prescribed therapy. Individuals using **anticoagulants/antiplatelets**, **NSAIDs** (e.g., diclofenac), **CYP2C9/CYP2E1/P-gp substrates**, or **preparing for surgery** should consult a physician or pharmacist before use. Stop and seek care if pineapple-allergy symptoms or unusual bruising/bleeding occur.

```json
{
  "id": "quercetin_plus_bromelain",
  "pair_a": "Quercetin",
  "pair_b": "Bromelain",
  "interaction_type": "SYNERGY",
  "severity": 2,
  "name_fr": "Quercétine + Bromélaïne",
  "name_en": "Quercetin + Bromelain",
  "subtitle_fr": "Synergie anti-inflammatoire plausible ; gain PK humain non démontré et précautions Rx (CYP/P-gp, hémostase)",
  "subtitle_en": "Plausible anti-inflammatory synergy; human PK boost unproven, with Rx caveats (CYP/P-gp, hemostasis)",
  "verdict_fr": "Association OTC×OTC classée SYNERGIE (sévérité 2/4 : précautions Rx notables). Aucune toxicité ni antagonisme direct n'est décrit entre la quercétine et la bromélaïne. Leur complémentarité anti-inflammatoire repose sur des mécanismes distincts et une bonne tolérance à court terme. Toutefois, l'hypothèse commerciale selon laquelle la bromélaïne multiplierait la biodisponibilité orale de la quercétine n'est toujours pas prouvée par un essai pharmacocinétique croisé chez l'humain. Les précautions concernent surtout les traitements Rx associés (anticoagulants, antiagrégants, substrats CYP2C9/CYP2E1/P-gp) et justifient un avis médical ou pharmaceutique.",
  "verdict_en": "OTC×OTC pairing classified as SYNERGY (severity 2/4: notable Rx caveats). No direct toxicity or antagonism is documented between quercetin and bromelain. Their anti-inflammatory complementarity rests on distinct pathways and favorable short-term tolerability. However, the commercial claim that bromelain multiplies oral quercetin bioavailability remains unproven by any dedicated human crossover pharmacokinetic trial. Practical cautions stem primarily from concomitant prescription drugs (anticoagulants, antiplatelets, CYP2C9/CYP2E1/P-gp substrates) and warrant discussion with a physician or pharmacist.",
  "mechanism_fr": "Pharmacodynamie : la quercétine (flavonol) module l'inflammation et le stress oxydatif, tandis que la bromélaïne (endopeptidases à thiol issues de la tige d'ananas) conserve une activité protéolytique sérique après prise orale (PMID 37157782) avec des effets anti-inflammatoires et antalgiques modestes. La bromélaïne inhibe aussi l'agrégation plaquettaire in vitro et la thrombose expérimentale chez le rat (PMID 10218125). Pharmacocinétique : un rôle facilitateur de l'absorption intestinale est invoqué (PMID 10604689) mais non quantifié chez l'humain. À forte dose, la quercétine inhibe in vivo la P-gp (fexofénadine, PMID 19221726), le CYP2E1 (chlorzoxazone, PMID 28983678) et le CYP2C9 (diclofénac, PMID 29168292).",
  "mechanism_en": "Pharmacodynamics: quercetin (a flavonol) modulates inflammatory and oxidative pathways, whereas bromelain (thiol endopeptidases from pineapple stem) retains proteolytic activity in serum after oral absorption (PMID 37157782) with modest anti-inflammatory and analgesic activity. Bromelain also inhibits platelet aggregation in vitro and experimental thrombosis in rats (PMID 10218125). Pharmacokinetics: enhanced intestinal absorption of quercetin is proposed (PMID 10604689) but remains unquantified in humans. At high supplemental doses, quercetin inhibits P-gp (fexofenadine, PMID 19221726), CYP2E1 (chlorzoxazone, PMID 28983678), and CYP2C9 (diclofenac, PMID 29168292) in vivo.",
  "clinical_evidence_fr": "Dans la prostatite chronique de catégorie III (PMID 10604689), un essai randomisé en double aveugle (n=30) a montré une amélioration ≥25 % du score NIH chez 67 % sous quercétine seule contre 20 % sous placebo (P=0,003 sur le score moyen), puis chez 82 % dans un bras ouvert non comparatif (n=17) associant quercétine, bromélaïne et papaïne. Chez 429 patients COVID-19 hospitalisés (PMID 34803451), l'association QCB (quercétine, vitamine C, bromélaïne) a réduit davantage CRP et ferritine (P<0,05) sans diminuer les événements cliniques. Une méta-analyse de la bromélaïne orale (PMID 37157782) note un gain antalgique modeste (DM −0,27 ; IC 95 % −0,45 à −0,08). Aucun essai PK croisé n'isole l'effet de la bromélaïne sur la quercétine. Sous HBPM péri-opératoire (n=260, PMID 21611915), aucun surrisque hémorragique clinique n'a été observé face au diclofénac.",
  "clinical_evidence_en": "In category III chronic prostatitis (PMID 10604689), a double-blind RCT (n=30) showed ≥25% NIH symptom improvement in 67% on quercetin alone vs 20% on placebo (P=0.003 for mean score change), while a separate unblinded open-label arm (n=17) combining quercetin, bromelain, and papain reported 82%. Among 429 hospitalized COVID-19 patients (PMID 34803451), QCB (quercetin, vitamin C, bromelain) reduced CRP and ferritin more than routine care (P<0.05) without lowering clinical events. A bromelain meta-analysis (PMID 37157782) found modest pain reduction (MD −0.27; 95% CI −0.45 to −0.08). No human crossover PK trial isolates bromelain's effect on quercetin exposure. Under perioperative LMWH (n=260, PMID 21611915), bromelain showed no clinical excess bleeding vs diclofenac.",
  "guidance_fr": "Aucun schéma posologique personnel n'est recommandé ici : cette fiche résume uniquement des données publiées. Chez l'adulte sans traitement Rx, la tolérance à court terme est bonne, avec des troubles digestifs mineurs possibles (flatulences, nausées, céphalées ; PMID 37157782). Éviter en cas d'allergie à l'ananas. Consulter impérativement un médecin ou un pharmacien avant toute association avec un anticoagulant, un antiagrégant plaquettaire, un AINS (ex. diclofénac), un substrat du CYP2C9, du CYP2E1 ou de la P-gp (ex. fexofénadine : ASC +55 % sous quercétine), ou en contexte péri-opératoire. Ne remplace aucun traitement prescrit ; consulter en cas d'ecchymoses inhabituelles ou de saignement.",
  "guidance_en": "No personal dosing advice is provided here; this entry summarizes published clinical pharmacology data only. In healthy adults not taking prescription drugs, short-term tolerability is generally favorable, with possible mild GI effects (flatulence, nausea, headache; PMID 37157782). Avoid in pineapple allergy. Always discuss with a physician or pharmacist before combining with anticoagulants, antiplatelets, NSAIDs (e.g., diclofenac), CYP2C9/CYP2E1/P-gp substrates (e.g., fexofenadine: AUC +55% with quercetin), or around surgery. This pairing does not replace prescribed therapy; seek medical evaluation for unusual bruising or bleeding.",
  "pmids": [
    "10604689",
    "34803451",
    "37157782",
    "21611915",
    "10218125",
    "19221726",
    "28983678",
    "29168292"
  ],
  "refs": [
    {
      "label": "Shoskes DA et al. (1999) Urology - Quercetin & Prosta-Q in CPPS (PMID 10604689)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10604689/"
    },
    {
      "label": "Önal H et al. (2021) Turk J Biol - QCB Trial in COVID-19 (PMID 34803451)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34803451/"
    },
    {
      "label": "Leelakanok N et al. (2023) Nutr Health - Bromelain Meta-Analysis (PMID 37157782)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37157782/"
    },
    {
      "label": "Johann K et al. (2011) Sportverletz Sportschaden - Bromelain & LMWH (PMID 21611915)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21611915/"
    },
    {
      "label": "Kim KA et al. (2009) Eur J Clin Pharmacol - Quercetin & Fexofenadine (PMID 19221726)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19221726/"
    },
    {
      "label": "Bedada SK et al. (2018) Eur J Clin Pharmacol - Quercetin & Chlorzoxazone (PMID 28983678)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28983678/"
    }
  ]
}
```