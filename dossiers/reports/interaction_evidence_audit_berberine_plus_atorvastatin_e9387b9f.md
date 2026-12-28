<!-- task_key=interaction_evidence_audit:berberine_plus_atorvastatin | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Verdict: CAUTION (Severity 2 / 4)

Co-administration of **berberine** (OTC alkaloid) with **atorvastatin** (Rx HMG-CoA reductase inhibitor) warrants **clinical caution** and **physician or pharmacist review**. Both lower LDL-C via complementary pathways, yet repeated oral berberine inhibits human **CYP3A4** and modulates intestinal/hepatic efflux pathways relevant to atorvastatin clearance. No direct human randomized trial or human pharmacokinetic (PK) interaction study testing berberine plus atorvastatin was confirmed in retrieved PubMed records; risk estimation relies on human probe-substrate studies, transplant PK data, in vitro inactivation kinetics, and preclinical atorvastatin studies.

## Pharmacokinetic Mechanisms

- **CYP3A4 inhibition (primary human risk driver):** Atorvastatin is extensively metabolized by CYP3A4 (FDA prescribing information). In healthy men, repeated berberine (300 mg TID × 14 d) increased oral midazolam Cmax by **38%**, AUC0-∞ by **40%**, and AUC0-12 by **37%**, prolonged t1/2, and lowered oral clearance by **27%** (Guo et al., 2012, PMID: 21870106) — matching **weak-to-moderate CYP3A4 inhibition** (FDA weak band: AUC ratio 1.25–<2.0). It also inhibited CYP2D6 (9-fold urinary dextromethorphan/dextrorphan ratio) and CYP2C9 (doubled losartan/E-3174 ratio).
- **Time-dependent inactivation:** In human liver microsomes, berberine causes time-dependent inhibition of CYP3A4/5 (KI = 14.8 µM, kinact = 0.019 min⁻¹) and CYP2D6 (KI = 2.7 µM, kinact = 0.065 min⁻¹) (McDonald et al., 2020, PMID: 32591416). Despite <1% oral bioavailability, high luminal, enterocytic, and hepatic levels create clinically relevant perpetrator liability (Dumitru et al., 2026, PMID: 42653808).
- **Transporters (P-gp vs OATP1B1/BCRP):** Atorvastatin is a substrate of OATP1B1/1B3, P-gp, and BCRP. In 16 healthy volunteers given a berberine-standardized goldenseal extract, midazolam AUC0-inf rose (GMR 1.43; 90% CI 1.35–1.53), whereas **rosuvastatin** (BCRP/OATP1B1/3 probe, minimal CYP3A4 metabolism) was **unchanged** (Nguyen et al., 2021, PMID: 33174626). Thus, CYP3A4 (and likely intestinal P-gp) drives exposure risk more than OATP1B1/BCRP.

## Clinical & Preclinical Evidence

- **Human dual-substrate anchor (cyclosporine A):** In renal-transplant recipients, berberine (0.2 g TID) raised cyclosporine A trough levels by **29.3%** vs control and increased AUC by **34.5%** (CL/F −40.4%) after 12 days (Wu et al., 2005, PMID: 16133554).
- **Pharmacodynamic synergy (simvastatin analog):** Berberine stabilizes hepatic LDLR mRNA, complementing statin-induced LDLR transcription. In 63 hypercholesterolemic patients, berberine plus **simvastatin** cut LDL-C by **31.8%** (p < 0.05 vs berberine; p < 0.01 vs simvastatin) (Kong et al., 2008, PMID: 18640378). Direct human RCTs for **atorvastatin** + berberine are absent; a 2026 Scottish cost-effectiveness model analyzed atorvastatin monotherapy alongside simvastatin + berberine (Xia et al., 2026, PMID: 42026133).
- **Preclinical atorvastatin data:** In hyperlipidemic rats, berberine raised atorvastatin Cmax, tmax, and AUC0-t (p < 0.01) and prolonged t1/2 while improving lipids and liver histology (Wu et al., 2023, PMID: 38054840; PI3K/AKT/FoxO1 rat model: Yu et al., 2025, PMID: 40355402). In vitro, berberine + statins enhanced CYP3A4 and **hERG** channel inhibition (unconfirmed QT signal; Feng et al., 2018, PMID: 30086269). Zebrafish hemorrhage protection (PMID: 38639436) is exploratory only.

## Clinical Safety & Product Quality

No confirmed human rhabdomyolysis cases from berberine + atorvastatin were found in retrieved PubMed hits. However, higher systemic atorvastatin exposure raises theoretical dose-dependent risks (myalgia, myopathy, CK and transaminase elevations), especially with higher statin doses, older age, renal/hepatic impairment, or polypharmacy. Supplement alkaloid content varies widely and European regulatory limits differ substantially (PMID: 42653808). Any addition, cessation, or discussion of a non-CYP3A4-dependent statin must be guided solely by the prescribing physician or pharmacist; never adjust Rx doses independently.

```json
{
  "id": "berberine_plus_atorvastatin",
  "pair_a": "Berberine",
  "pair_b": "Atorvastatin",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Berbérine + Atorvastatine",
  "name_en": "Berberine + Atorvastatin",
  "subtitle_fr": "Inhibition modérée du CYP3A4 et exposition accrue possible à l'atorvastatine ; synergie LDL observée avec la simvastatine",
  "subtitle_en": "Mild-to-moderate CYP3A4 inhibition may raise atorvastatin exposure; additive LDL-C lowering seen with simvastatin",
  "verdict_fr": "Prudence recommandée (sévérité 2/4). Aucun essai clinique randomisé ni étude pharmacocinétique humaine directe n'évalue l'association berbérine + atorvastatine. En revanche, la berbérine inhibe le CYP3A4 chez l'humain (AUC du midazolam +40 %, AUC de la ciclosporine +34,5 %), principale voie de métabolisme de l'atorvastatine, et augmente son exposition chez le rat. Bien qu'une baisse additive du LDL-C ait été décrite avec la simvastatine, cette association OTC×Rx nécessite l'avis d'un médecin ou d'un pharmacien.",
  "verdict_en": "Caution advised (severity 2/4). No direct human randomized trial or pharmacokinetic study evaluates berberine plus atorvastatin. However, repeated berberine inhibits human CYP3A4 (midazolam AUC +40%, cyclosporine AUC +34.5%), atorvastatin's primary metabolic pathway, and raises atorvastatin exposure in rats. Although additive LDL-C lowering is documented with simvastatin, this OTC×Rx pairing requires physician or pharmacist review before co-use.",
  "mechanism_fr": "L'atorvastatine est un substrat du CYP3A4 et des transporteurs OATP1B1/1B3, P-gp et BCRP. Chez l'humain, la berbérine (300 mg 3×/j, 14 j) inhibe de façon dépendante du temps le CYP3A4 (ainsi que CYP2D6 et CYP2C9) via des concentrations intestinales et hépatiques élevées malgré une biodisponibilité systémique faible (<1 %). Un extrait standardisé en berbérine n'a pas modifié la pharmacocinétique de la rosuvastatine (OATP1B1/BCRP), suggérant que le risque repose surtout sur le CYP3A4 et la P-gp. Sur le plan pharmacodynamique, la berbérine stabilise l'ARNm du récepteur LDL, en complément de l'inhibition de la HMG-CoA réductase par les statines.",
  "mechanism_en": "Atorvastatin is a substrate of CYP3A4 and the OATP1B1/1B3, P-gp, and BCRP transporters. In humans, repeated berberine (300 mg TID, 14 d) inhibits CYP3A4 (plus CYP2D6 and CYP2C9) through high enterocytic and hepatic concentrations despite <1% oral bioavailability; in liver microsomes it exhibits time-dependent CYP3A4/5 inactivation. A berberine-standardized goldenseal extract did not alter rosuvastatin (OATP1B1/BCRP) kinetics, indicating CYP3A4 (and likely intestinal P-gp) drives the risk. Pharmacodynamically, berberine stabilizes hepatic LDLR mRNA, complementing statin HMG-CoA reductase inhibition.",
  "clinical_evidence_fr": "Preuves humaines indirectes : chez des volontaires sains, la berbérine augmente la Cmax (+38 %) et l'AUC0-∞ (+40 %) du midazolam tout en réduisant sa clairance orale (−27 % ; Guo 2012). Chez des greffés rénaux, elle majore l'AUC de la ciclosporine A de +34,5 % (CL/F −40,4 % ; Wu 2005). À l'inverse, un extrait standardisé en berbérine élève l'AUC du midazolam (GMR 1,43) sans modifier la rosuvastatine (Nguyen 2021). Chez 63 patients, berbérine + simvastatine baisse le LDL-C de −31,8 % vs monothérapies (Kong 2008). Pour l'atorvastatine, seules des données chez le rat montrent une hausse de Cmax, tmax et AUC0-t (Wu 2023), tandis qu'in vitro l'association accroît l'inhibition du CYP3A4 et de hERG (signal QT théorique ; Feng 2018).",
  "clinical_evidence_en": "Human evidence is indirect: in healthy volunteers, repeated berberine raised oral midazolam Cmax (+38%) and AUC0-∞ (+40%) while reducing oral clearance (−27%; Guo 2012). In renal-transplant recipients, it raised cyclosporine A AUC by +34.5% (CL/F −40.4%; Wu 2005). Conversely, a berberine-standardized extract raised midazolam AUC (GMR 1.43) without changing rosuvastatin kinetics (Nguyen 2021). In 63 hypercholesterolemic patients, berberine + simvastatin lowered LDL-C by 31.8% vs monotherapies (Kong 2008). For atorvastatin specifically, only rat PK data show elevated Cmax, tmax, and AUC0-t (Wu 2023), while in vitro data note enhanced CYP3A4 and hERG inhibition (theoretical QT signal; Feng 2018).",
  "guidance_fr": "Discutez systématiquement de tout ajout ou arrêt de berbérine avec votre médecin prescripteur ou votre pharmacien — ne modifiez jamais vous-même la dose d'atorvastatine. L'exposition accrue potentielle pourrait majorer les effets indésirables dose-dépendants des statines (myalgies, myopathie, élévation des CPK ou des transaminases), surtout en cas de forte dose d'atorvastatine, d'âge avancé, d'insuffisance rénale ou hépatique, ou de polymédication. La teneur des compléments en berbérine varie fortement selon les produits. Consultez en urgence en cas de douleurs musculaires inexpliquées, faiblesse ou urines foncées. Le médecin peut évaluer une surveillance biologique ou une alternative non dépendante du CYP3A4.",
  "guidance_en": "Always discuss adding or stopping berberine with your prescribing physician or pharmacist — never adjust prescription atorvastatin doses independently. Potential increases in atorvastatin exposure may raise dose-dependent risks (myalgia, myopathy, elevated CK or liver transaminases), particularly with higher statin doses, older age, renal/hepatic impairment, or concurrent CYP3A4 inhibitors. Commercial berberine supplement potency is unstandardized, adding dose uncertainty. Seek medical evaluation for unexplained muscle pain, tenderness, weakness, or dark urine. A clinician may consider lab monitoring or discussing a non-CYP3A4-dependent statin if adjunctive therapy is desired.",
  "pmids": [
    "21870106",
    "16133554",
    "33174626",
    "32591416",
    "38054840",
    "18640378",
    "30086269",
    "42653808"
  ],
  "refs": [
    {
      "label": "Guo Y et al. (2012) Eur J Clin Pharmacol — Berberine CYP3A4/2D6/2C9 inhibition in humans",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21870106/"
    },
    {
      "label": "Wu X et al. (2005) Eur J Clin Pharmacol — Berberine and cyclosporin A PK in transplant recipients",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16133554/"
    },
    {
      "label": "Nguyen JT et al. (2021) Clin Pharmacol Ther — Goldenseal/berberine CYP3A vs rosuvastatin cocktail",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33174626/"
    },
    {
      "label": "Wu F et al. (2023) Xenobiotica — Berberine and atorvastatin PK/PD in hyperlipidemic rats",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38054840/"
    },
    {
      "label": "Kong WJ et al. (2008) Metabolism — Simvastatin plus berberine in 63 hypercholesterolemic patients",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18640378/"
    },
    {
      "label": "Dumitru CN et al. (2026) Pharmaceuticals — Berberine-drug interactions risk stratification review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42653808/"
    }
  ]
}
```