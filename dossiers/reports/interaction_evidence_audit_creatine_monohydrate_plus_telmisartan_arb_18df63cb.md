<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_telmisartan_arb | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Verdict: **CAUTION (Severity 2/4)**

No direct pharmacokinetic (PK) or severe pharmacodynamic (PD) contraindication is established between **creatine monohydrate** (OTC supplement) and **telmisartan** (prescription angiotensin II receptor blocker, ARB). Nevertheless, this combination warrants **monitoring caution** because creatine elevates **serum creatinine (SCr)** and can artifactually depress **creatinine-based eGFR**, confounding routine renal safety monitoring during ARB therapy—especially in hypertension, diabetes, or chronic kidney disease (CKD).

### 1. Pharmacokinetic Profile (Low Direct Risk)
- **Telmisartan:** Taken up into hepatocytes via **OATP1B3 (`SLCO1B3`)**, conjugated predominantly by **UGT1A3** (minimal CYP450 involvement), and eliminated mainly via hepatobiliary/fecal excretion with minimal renal clearance. A pharmacogenomic study of 188 healthy volunteers confirmed `UGT1A3*2`, `SLCO1B3`, and sex as major determinants of telmisartan exposure (PMID 32498119).
- **Creatine Monohydrate:** Absorbed and distributed via `SLC6A8` transporters, slowly converted non-enzymatically to creatinine, and cleared by glomerular filtration. Creatine is not known to meaningfully inhibit or induce UGT1A3, OATP1B3, CYP450 enzymes, or biliary efflux transporters, nor to form GI chelates with telmisartan.

### 2. Diagnostic & Pharmacodynamic Evidence
- **Creatinine / eGFR Confounding:** Serum creatinine reflects both GFR and creatine turnover (PMID 31708357). Two 2026 RCT meta-analyses demonstrate modest but statistically significant SCr rises with creatine—**MD +0.13 mg/dL** (95% CI 0.07–0.18; 19 RCTs; PMID 42035842) and **MD +0.14 mg/dL** (95% CI 0.05–0.22; 26 RCTs, n = 1,036; PMID 42507286)—with a corresponding drop in creatinine-based GFR (**MD −10.75 mL/min**, 95% CI −17.48 to −4.02; PMID 42507286).
- **Measured GFR & Renal Integrity:** In the same 2026 meta-analysis (PMID 42507286), **Cr-EDTA GFR** showed no significant reduction (MD +5.89 mL/min, 95% CI −0.30 to 12.08; P = 0.06), and urea, albuminuria, and proteinuria were unchanged. Twelve-week RCTs measuring **cystatin C** in healthy exercising men (PMID 18188581) and **⁵¹Cr-EDTA clearance** in type 2 diabetes (PMID 20976468; P = 0.58) likewise found no acute renal injury or electrolyte shifts.
- **Telmisartan Monitoring Context:** Per FDA/DailyMed labeling for telmisartan, periodic **serum creatinine and potassium** monitoring is recommended in at-risk patients. In Bakris & Weir's review of 12 ACEi RCTs (class principles extending to ARBs; PMID 10724055), acute SCr rises up to **30%** stabilizing within 2 months associate with long-term renoprotection, whereas rises **>30%** or **K⁺ ≥ 5.6 mmol/L** prompt reassessment. An undisclosed creatine-related SCr bump can therefore trigger false alarms (unnecessary ARB withdrawal) or obscure genuine hemodynamic kidney injury.
- **Evidence Gaps:** RCTs lasting >1 year are lacking (PMID 42035842), and renal safety in moderate-to-severe **CKD** requires individualized caution (PMID 42545747). Dehydration, intense training, NSAIDs, or diuretics compound ARB-related hypotension and prerenal risk.

### 3. Clinical Safety Framing (Physician / Pharmacist Discussion Only)
- **No unilateral changes:** Discuss starting, continuing, or pausing creatine with the prescribing physician or pharmacist; never adjust or discontinue telmisartan without medical advice.
- **Disclose before lab draws:** Inform the clinician and laboratory of creatine use before metabolic panels so SCr/eGFR trends are interpreted accurately.
- **Alternative marker & electrolytes:** When SCr rises or baseline CKD/diabetes is present, the clinician may discuss adding **cystatin C** (unaffected by creatine turnover) plus **serum potassium** monitoring.
- **Red flags:** Seek prompt medical review for dizziness, syncope, swelling, or reduced urine output, especially during dehydration or concomitant NSAID/diuretic use.

*All 8 PMIDs were verified live via NCBI PubMed (`esummary.fcgi`/`efetch.fcgi`), and the DailyMed telmisartan label resolved HTTP 200. Direct human trials of the exact pair remain absent.*

```json
{
  "id": "creatine_monohydrate_plus_telmisartan_arb",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Telmisartan (ARB)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Telmisartan (ARA II)",
  "name_en": "Creatine Monohydrate + Telmisartan (ARB)",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe attendue, mais risque de confusion diagnostique sur la créatininémie et le DFGe lors du suivi rénal sous ARA II.",
  "subtitle_en": "No direct pharmacokinetic interaction expected, but elevated serum creatinine can confound eGFR-based renal safety monitoring during ARB therapy.",
  "verdict_fr": "Prudence modérée (niveau 2/4) : aucune contre-indication directe ni interaction pharmacocinétique établie entre la créatine monohydrate et le telmisartan (ARA II). Toutefois, une vigilance clinique est nécessaire car la supplémentation en créatine élève fréquemment la créatininémie par conversion métabolique non enzymatique, ce qui abaisse artificiellement le débit de filtration glomérulaire estimé (DFGe). Comme la créatininémie et la kaliémie servent à surveiller la tolérance rénale du telmisartan, ce biais biologique peut mimer une néphrotoxicité ou masquer une altération hémodynamique réelle. Cette association doit être discutée avec le médecin prescripteur ou le pharmacien avant mise en place ou poursuite, en particulier en cas de maladie rénale chronique ou de diabète.",
  "verdict_en": "Moderate caution (severity 2/4): no direct contraindication or established pharmacokinetic interaction exists between creatine monohydrate and telmisartan (ARB). Clinical vigilance is nonetheless warranted because creatine supplementation commonly raises serum creatinine via non-enzymatic turnover, artificially lowering creatinine-based estimated glomerular filtration rate (eGFR). Because routine telmisartan safety monitoring relies on serum creatinine and potassium, this biomarker artifact can mimic drug-related acute kidney injury or mask true hemodynamic deterioration. Discuss this combination with the prescribing physician or pharmacist before starting or continuing creatine, especially in patients with chronic kidney disease, diabetes, or reduced renal reserve.",
  "mechanism_fr": "Sur le plan pharmacocinétique, aucune interaction directe n'est attendue : le telmisartan est capté par le foie via OATP1B3 (SLCO1B3), conjugué principalement par l'UGT1A3 (voie CYP450 négligeable) et éliminé principalement par voie biliaire, tandis que la créatine est transportée par SLC6A8, convertie lentement en créatinine puis filtrée par le glomérule. L'enjeu est avant tout diagnostique et physiologique : la créatinine supplémentaire issue de la créatine augmente la créatininémie sans baisse réelle du DFG, alors que les ARA II modifient l'hémodynamique glomérulaire par vasodilatation de l'artériole efférente, pouvant entraîner une hausse physiologique attendue de la créatininémie (jusqu'à ~30 % à l'instauration). La superposition des deux effets complique l'interprétation des bilans standards.",
  "mechanism_en": "No direct pharmacokinetic interaction is expected: telmisartan undergoes hepatic uptake via OATP1B3 (SLCO1B3), primary glucuronidation via UGT1A3 (minimal CYP450 metabolism), and predominantly biliary elimination, whereas creatine uses SLC6A8 transport, slowly converts non-enzymatically to creatinine, and is cleared by glomerular filtration. The core interaction is diagnostic and physiological: exogenous creatine expands the creatinine pool and raises serum creatinine independently of true GFR, while ARBs lower intraglomerular pressure via efferent arteriolar dilation and can produce an expected hemodynamic serum creatinine rise (up to ~30% during initiation). Combining both complicates interpretation of standard creatinine-based lab panels and hydration-sensitive renal status.",
  "clinical_evidence_fr": "Aucun essai clinique humain n'a étudié spécifiquement l'association créatine + telmisartan. Des méta-analyses récentes d'essais randomisés confirment toutefois que la créatine augmente la créatininémie (+0,13 à +0,14 mg/dL en moyenne ; PMID 42035842, 42507286) et abaisse le DFGe basé sur la créatinine (−10,75 mL/min ; PMID 42507286), sans altération significative du DFG mesuré au 51Cr-EDTA (+5,89 mL/min, P = 0,06), de l'urée, de la protéinurie ou de l'albuminurie. Des essais de 12 semaines utilisant la cystatine C (PMID 18188581) ou le 51Cr-EDTA chez des patients diabétiques de type 2 (PMID 20976468) confirment l'absence de toxicité rénale aiguë. Les données à plus d'un an et dans la maladie rénale chronique modérée à sévère restent toutefois limitées (PMID 42545747).",
  "clinical_evidence_en": "No human clinical trial has directly tested the creatine plus telmisartan combination. Recent meta-analyses of randomized trials show creatine increases serum creatinine (MD +0.13 to +0.14 mg/dL; PMID 42035842, 42507286) and lowers creatinine-based eGFR (MD −10.75 mL/min; PMID 42507286), without significant impairment in measured Cr-EDTA GFR (MD +5.89 mL/min, P = 0.06), urea, albuminuria, or proteinuria. Twelve-week trials assessing cystatin C in exercising men (PMID 18188581) and 51Cr-EDTA clearance in type 2 diabetes (PMID 20976468) showed no renal injury or electrolyte shifts. However, RCTs exceeding 1 year and robust data in moderate-to-severe CKD remain scarce (PMID 42545747), while RAAS monitoring hinges on accurate creatinine trends (PMID 10724055).",
  "guidance_fr": "Discuter systématiquement avec le médecin prescripteur ou le pharmacien avant d'associer la créatine au telmisartan ; ne jamais modifier ni arrêter le telmisartan sans avis médical. Signaler toute prise de créatine au médecin et au laboratoire avant une prise de sang afin d'éviter un faux diagnostic d'insuffisance rénale ou une baisse inutile du traitement. En cas de hausse de la créatininémie ou de terrain à risque (maladie rénale chronique, diabète, déshydratation, prise d'AINS ou de diurétiques), le médecin pourra discuter d'un marqueur indépendant de la créatine comme la cystatine C ainsi que du suivi de la kaliémie. Maintenir une hydratation adéquate et demander un avis rapide en cas de vertiges, d'œdèmes inhabituels ou de baisse du volume urinaire.",
  "guidance_en": "Discuss any planned or ongoing creatine use with the prescribing physician or pharmacist; never alter or discontinue telmisartan without medical advice. Always disclose creatine supplementation before blood work so clinicians can interpret creatinine and eGFR shifts accurately rather than misattributing a benign rise to ARB toxicity—or overlooking genuine kidney injury. When creatinine rises or risk factors exist (CKD, diabetes, dehydration, concomitant NSAIDs or diuretics), the clinician may discuss checking a creatinine-independent marker such as cystatin C alongside serum potassium. Maintain adequate hydration and seek prompt medical evaluation for dizziness, syncope, swelling, or reduced urine output.",
  "pmids": [
    "42507286",
    "42035842",
    "42545747",
    "20976468",
    "18188581",
    "31708357",
    "32498119",
    "10724055"
  ],
  "refs": [
    {
      "label": "DailyMed — Telmisartan Oral Tablet (FDA Prescribing Information)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=29bddc43-2809-4e1f-ae35-2865e15e9bb6"
    },
    {
      "label": "PubMed 42507286 — de Souza Almeida et al. (2026), Int Urol Nephrol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42507286/"
    },
    {
      "label": "PubMed 42035842 — Tsiaras et al. (2026), J Ren Nutr",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "PubMed 20976468 — Gualano et al. (2011), Eur J Appl Physiol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20976468/"
    },
    {
      "label": "PubMed 32498119 — Hirvensalo et al. (2020), Clin Pharmacol Ther",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32498119/"
    },
    {
      "label": "PubMed 10724055 — Bakris & Weir (2000), Arch Intern Med",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10724055/"
    }
  ]
}
```