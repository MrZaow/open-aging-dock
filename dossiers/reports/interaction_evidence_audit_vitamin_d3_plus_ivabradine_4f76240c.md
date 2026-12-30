<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_ivabradine | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 (Cholecalciferol) + Ivabradine

**Classification:** `CAUTION` | **Severity:** `2 / 4` (low-to-moderate theoretical and contextual risk; physician or pharmacist discussion advised, not contraindicated).

### 1. Direct Clinical Evidence Gap
A targeted PubMed search combining ivabradine with vitamin D analogs (`cholecalciferol`, `calcitriol`, `ergocalciferol`, `calcifediol`) found **no direct pharmacokinetic or pharmacodynamic interaction trials**, cohort studies, or case reports evaluating the combination (only 3 tangential listings: a POTS review and two trial-directory summaries). Official European labeling for ivabradine (EMA Procoralan EPAR) does not classify routine vitamin D3 supplementation as a clinically significant CYP3A4 inducer or contraindication.

### 2. Pharmacokinetic Mechanism (VDR -> CYP3A4 Axis)
- **Ivabradine CYP3A4 dependence:** Ivabradine and its active N-desmethylated metabolite (S 18982) are selective sinoatrial *I*f (HCN4) inhibitors cleared mainly by **intestinal and hepatic CYP3A4**. Inducers clinically reduce exposure: in 12 healthy volunteers given oral ivabradine 10 mg before and after *Hypericum perforatum* (300 mg three times daily for 14 days), ivabradine Cmax fell from 32.7 ± 16.6 to 15.4 ± 7.0 ng/mL (−53%, P < 0.01) and AUC fell from 114 ± 39.1 to 43.7 ± 12.0 ng·h/mL (−62%, P < 0.01), with S 18982 AUC falling from 56.2 ± 23.4 to 38.3 ± 25.1 ng·h/mL (−32%, P < 0.01) (Portolés et al., 2006, PMID `16988208`).
- **VDR-mediated CYP3A4 regulation:** Active 1α,25(OH)2D3 (calcitriol) activates the nuclear vitamin D receptor (VDR), which heterodimerizes with RXRα and binds vitamin D response elements (VDREs) to transactivate `CYP3A4` and `CYP3A5`, particularly in enterocytes (Qin & Wang, 2019, PMID `31867158`). Conversely, CYP3A4 contributes to oxidative catabolism of active vitamin D.
- **Human in vivo probe signals (indirect):**
  - *Oral midazolam:* In adults with suboptimal 25(OH)D (< 30 ng/mL), up to 16 weeks of daily cholecalciferol repletion increased oral midazolam clearance in all 5 non-CKD controls (median +10.5 L/h, IQR 0.62–16.7 L/h), with no PK change in CKD patients (n = 14) (Tuey et al., 2022, PMID `35678297`).
  - *Atorvastatin:* In 16 patients, cholecalciferol 800 IU/day for 6 weeks significantly lowered atorvastatin and active metabolite levels (P < 0.001), paradoxically alongside lower LDL-C and total cholesterol (Schwartz, 2009, PMID `18754003`).
  - *Immunosuppressants (observational):* Karolinska TDM data showed lower summer (July–September) vs winter (January–March) concentration-to-dose ratios for CYP3A4 substrates tacrolimus and sirolimus, unlike non-CYP3A4 control mycophenolic acid; causality remains unestablished (Lindh et al., 2011, PMID `21349923`).
  - *Systematic review:* Robien et al. (2013, PMID `23307906`) graded most human drug–vitamin D studies as class C/D and highlighted the need for stronger trials on CYP3A4 substrates.

Thus, standard cholecalciferol acts at most as a **weak, context-dependent CYP3A4 modulator**, not comparable to classic potent inducers such as rifampicin or St. John's wort.

### 3. Pharmacodynamic & Heart Failure Context
- **Calcium and conduction:** Vitamin D3 has no established direct effect on the HCN4 current. However, excessive dosing (especially alongside calcium supplements, thiazide diuretics, or renal impairment) can cause hypercalcemia, disturbing cardiac conduction (e.g., AV block, bradycardia) alongside ivabradine.
- **Heart failure RCT divergence (4,000 IU/day):**
  - *VINDICATE* (n = 229 chronic HFrEF patients with 25(OH)D < 50 nmol/L, 4,000 IU/day for 1 year): improved LVEF (+6.07%, 95% CI 3.20–8.95, P < 0.0001) and LV remodeling without improving 6-minute walk distance (Witte et al., 2016, PMID `27058906`).
  - *EVITA 3-year post-intervention follow-up* (advanced HF, 4,000 IU/day for 3 years): neutral mortality (HR 1.06, 95% CI 0.68–1.66 active phase), **but higher hospitalization (HR 1.31, 95% CI 1.01–1.68) and mechanical circulatory support implantation (HR 2.01, 95% CI 1.08–3.76) during active supplementation**, disappearing after discontinuation (Zittermann et al., 2020, PMID `32915512`).

### 4. Clinical Framing (Physician/Pharmacist Discussion Only)
Because ivabradine is a prescription cardiac agent, any vitamin D3 supplementation plan should be reviewed with the prescribing physician or pharmacist. Practical discussion points include confirming deficiency via 25(OH)D rather than empiric high-dose regimens (especially avoiding unmonitored 4,000 IU/day dosing in advanced heart failure), checking serum calcium and renal function when indicated, tracking resting heart rate and symptoms when initiating or stopping large repletion regimens, and reviewing concurrent strong CYP3A4 modulators.

```json
{
  "id": "vitamin_d3_plus_ivabradine",
  "pair_a": "Vitamin D3",
  "pair_b": "Ivabradine",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Ivabradine",
  "name_en": "Vitamin D3 + Ivabradine",
  "subtitle_fr": "Prudence modérée : aucune étude directe, mais induction CYP3A4 potentielle par le VDR et signal de sécurité à forte dose en insuffisance cardiaque avancée.",
  "subtitle_en": "Moderate caution: no direct human study, but plausible VDR-mediated CYP3A4 induction and a high-dose safety signal in advanced heart failure.",
  "verdict_fr": "Association classée PRUDENCE (sévérité 2/4), sans contre-indication. Aucune étude clinique n’a évalué directement l’association cholécalciférol–ivabradine. L’ivabradine étant éliminée quasi exclusivement par le CYP3A4 et le calcitriol pouvant induire ce gène via le récepteur VDR, une réplétion ou une forte dose de vitamine D3 pourrait, en théorie, réduire modestement l’exposition à l’ivabradine — sans égaler les inducteurs puissants (millepertuis, rifampicine). En parallèle, l’essai EVITA a relevé un surrisque d’hospitalisation et d’assistance mécanique à 4 000 UI/j dans l’insuffisance cardiaque avancée. Toute supplémentation doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Classified as CAUTION (severity 2/4), not contraindicated. No clinical trial or case report has directly evaluated cholecalciferol plus ivabradine. Because ivabradine depends extensively on CYP3A4 clearance and calcitriol can transcriptionally induce CYP3A4 via the vitamin D receptor (VDR), vitamin D3 repletion or high-dose supplementation could theoretically cause modest reductions in ivabradine exposure—far weaker than potent inducers such as St. John's wort or rifampicin. Separately, the EVITA follow-up reported higher hospitalization and mechanical circulatory support rates at 4,000 IU/day in advanced heart failure. Discuss any supplementation with a physician or pharmacist.",
  "mechanism_fr": "Pharmacocinétique (voie VDR–CYP3A4) : l’ivabradine et son métabolite actif (S 18982), inhibiteurs sélectifs du courant If, sont majoritairement métabolisés au niveau intestinal et hépatique par le CYP3A4. Le calcitriol (1,25(OH)2D3) active le récepteur nucléaire VDR, qui forme un hétérodimère avec RXRα et se fixe sur des éléments VDRE pour transactiver CYP3A4 et CYP3A5, notamment dans l’entérocyte. À l’inverse, le CYP3A4 participe aussi au catabolisme oxydatif de la vitamine D active. Sur le plan pharmacodynamique, il n’existe pas d’action directe connue de la vitamine D sur le canal HCN4 ; en revanche, une hypercalcémie iatrogène liée à des doses excessives (ou associée à des thiazidiques/insuffisance rénale) peut perturber la conduction cardiaque et majorer le risque de bradycardie ou de bloc AV.",
  "mechanism_en": "Pharmacokinetics (VDR–CYP3A4 axis): ivabradine and its active N-desmethylated metabolite (S 18982), selective If-current inhibitors, undergo extensive intestinal and hepatic CYP3A4 metabolism. Calcitriol (1,25(OH)2D3) activates the nuclear vitamin D receptor (VDR), which heterodimerizes with RXRα and binds vitamin D response elements (VDREs) to upregulate CYP3A4 and CYP3A5 transcription, particularly in enterocytes. Conversely, CYP3A4 also contributes to oxidative catabolism of active vitamin D. Pharmacodynamically, vitamin D has no known direct action on HCN4 channels; however, supraphysiological-dose hypercalcemia (especially with thiazides or renal impairment) can impair cardiac conduction and add to bradycardia or AV block risk.",
  "clinical_evidence_fr": "Aucune étude clinique directe ne teste vitamine D3 + ivabradine. Les preuves sont indirectes : (1) sensibilité de l’ivabradine à l’induction CYP3A4 démontrée avec le millepertuis (300 mg ×3/j, 14 j) : Cmax −53 % et AUC −62 % chez 12 volontaires (PMID 16988208) ; (2) signaux humains d’induction CYP3A4 par la vitamine D3 : clairance du midazolam oral accrue chez 5/5 témoins après réplétion (médiane +10,5 L/h, inchangée dans la MRC ; PMID 35678297), baisse de l’atorvastatine à 800 UI/j ×6 semaines (PMID 18754003), et variations saisonnières tacrolimus/sirolimus (PMID 21349923) ; (3) en insuffisance cardiaque (population cible), VINDICATE (4 000 UI/j, 1 an) a amélioré la FEVG (+6,07 % ; PMID 27058906), mais le suivi 3 ans d’EVITA (insuffisance cardiaque avancée, 4 000 UI/j) a montré plus d’hospitalisations (HR 1,31) et d’assistances mécaniques (HR 2,01 ; PMID 32915512).",
  "clinical_evidence_en": "No direct human clinical study evaluates vitamin D3 plus ivabradine. Evidence is indirect: (1) ivabradine's sensitivity to CYP3A4 induction was proven with St. John's wort (300 mg TID, 14 days), reducing Cmax by 53% and AUC by 62% in 12 healthy volunteers (PMID 16988208); (2) modest human signals of CYP3A4 induction by vitamin D3 include higher oral midazolam clearance in all 5 non-CKD controls after repletion (median +10.5 L/h; unchanged in CKD, PMID 35678297), lower atorvastatin concentrations at 800 IU/day for 6 weeks (PMID 18754003), and seasonal tacrolimus/sirolimus shifts (PMID 21349923); (3) in heart failure, VINDICATE (4,000 IU/day, 1 year) improved LVEF (+6.07%, PMID 27058906), whereas EVITA's 3-year follow-up in advanced HF reported increased hospitalization (HR 1.31) and mechanical circulatory support (HR 2.01; PMID 32915512).",
  "guidance_fr": "Ne modifiez jamais votre ivabradine ni une supplémentation vitaminique sans l’avis du médecin prescripteur ou du pharmacien. À discuter en consultation : (1) éviter l’automédication à forte dose (ex. ≥ 4 000 UI/j au long cours), surtout en insuffisance cardiaque avancée ou en cas de maladie rénale/prise de thiazidique ; (2) privilégier un bilan préalable de 25(OH)D et, si indiqué, de calcémie et fonction rénale avant toute supplémentation ; (3) en cas d’introduction ou d’arrêt d’une cure importante de vitamine D3, surveiller cliniquement la fréquence cardiaque et l’efficacité anti-angineuse ou insuffisance cardiaque (signaler tachycardie inhabituelle, essoufflement accru ou palpitations) ; (4) vérifier l’absence d’autres inducteurs/inhibiteurs puissants du CYP3A4 (millepertuis, pamplemousse, macrolides, diltiazem).",
  "guidance_en": "Do not start, stop, or adjust ivabradine or vitamin D3 without consulting your prescribing physician or pharmacist. Points for clinical discussion include: (1) avoiding unmonitored high-dose vitamin D3 self-supplementation (e.g., ≥ 4,000 IU/day long-term), particularly in advanced heart failure, chronic kidney disease, or with thiazide diuretics; (2) checking baseline 25(OH)D and, where clinically appropriate, serum calcium and renal function before supplementation; (3) monitoring resting heart rate and symptom control when initiating or stopping large repletion regimens (reporting worsening tachycardia, dyspnea, or palpitations); and (4) reviewing all concomitant strong CYP3A4 modulators (e.g., St. John's wort, grapefruit, macrolides, diltiazem).",
  "pmids": [
    "16988208",
    "35678297",
    "18754003",
    "21349923",
    "23307906",
    "31867158",
    "27058906",
    "32915512"
  ],
  "refs": [
    {
      "label": "Portolés et al. (2006) — St. John's wort lowers ivabradine AUC (PMID 16988208)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16988208/"
    },
    {
      "label": "Tuey et al. (2022) — Cholecalciferol repletion & oral midazolam PK (PMID 35678297)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    },
    {
      "label": "Schwartz (2009) — Vitamin D lowers atorvastatin levels (PMID 18754003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Qin & Wang (2019) — VDR regulation of CYP3A expression (PMID 31867158)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31867158/"
    },
    {
      "label": "Zittermann et al. (2020) — EVITA 3-yr follow-up in advanced HF (PMID 32915512)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32915512/"
    },
    {
      "label": "EMA — Procoralan (ivabradine) EPAR",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/procoralan"
    }
  ]
}
```