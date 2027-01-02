<!-- task_key=generics_evidence_audit:pemirolast | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Pemirolast (Generics Atlas — Rx Only)

> **Clinical Scope:** Summary for **physician discussion only** — NEVER personal dosing or self-medication advice. Oral pemirolast is **not FDA- or EMA-approved**; US ophthalmic **Alamast 0.1%** (NDA021079, approved 1999-09-24) is listed **Discontinued** on Drugs@FDA.

## 1. Verdict: `TIER_3` (Weak / Mixed Off-Label Evidence)

Pemirolast potassium is a pyrido[1,2-a]pyrimidin-4-one mast-cell stabilizer inhibiting antigen-induced histamine and leukotriene (LTC4/LTD4/LTE4) release and eosinophil chemotaxis, partly via reduced calcium influx. Although mast-cell inflammation contributes to vascular remodeling, human translational evidence for aging or longevity is **weak and largely negative** where rigorously tested, with **zero lifespan or all-cause mortality RCTs**.

## 2. Landmark Human Clinical Trials & Meta-Analyses

- **AORTA Phase 2 RCT — NCT01354184 (`PMID 25963302`, *Br J Surg* 2015):** Double-blind, placebo-controlled trial in **326 patients** (mean age 70.8 yr; 88.0% men) with medium-sized AAA (39–49 mm); diabetes excluded. Observed oral regimens: **10, 25, or 40 mg pemirolast (CRD007)** vs placebo for **52 weeks**. Mean AAA growth was **2.42 mm** overall, with **no significant difference** in aortic expansion or adverse events vs placebo across all active arms.
- **Subthreshold AAA Network Meta-Analysis (`PMID 41875387`, *Interdiscip Cardiovasc Thorac Surg* 2026):** **13 RCTs (n = 3,084)**. No medical therapy significantly reduced AAA growth, surgical referral, or mortality. Pemirolast ranked **lowest by P-score** for growth (**0.06** vs placebo 0.53, propranolol 0.73, telmisartan 0.66) and surgery referral (**0.08** vs placebo 0.45).
- **Pre-DES Coronary Restenosis RCTs:**
  - `PMID 9842024` (*Am Heart J* 1998): Post-PTCA (**n = 205 analyzed**; observed oral regimen **20 mg/day**, 1 wk pre-PTCA to 4 mo). Restenosis: **24.0% vs 46.5%** per patient (p < 0.01); 8-mo event-free survival **81.7% vs 63.4%** (p = 0.013).
  - `PMID 12892037` (*J Cardiol* 2003): Post-stent (**n = 84**, 89 lesions; **20 mg/day × 6 mo**). Restenosis: **15.0% vs 34.1%** per patient (p < 0.05); IVUS neointima CSA **3.1 ± 1.1 vs 4.0 ± 1.2 mm²** (p < 0.05). *Limitation:* small, dated pre-DES cohorts lacking modern multicenter double-blind replication.
- **Other Human Trials:**
  - **Paclitaxel HSR prophylaxis (`PMID 16353140`, *Int J Cancer* 2006):** **84 ovarian cancer patients**; single **10 mg oral regimen** 2 h pre-infusion plus standard premedication eliminated grade ≥2 HSRs (**0/42 vs 5/42** placebo), with unchanged plasma histamine.
  - **Mild asthma (`PMID 1610024`, *Ann Allergy* 1992):** **n = 96**; **25 or 50 mg BID × 6 wk**. Only 50 mg BID reduced nocturnal/composite scores (p = 0.02) and bronchodilator use (p = 0.05); lung function and methacholine challenge unchanged.
  - **Allergic conjunctivitis Cochrane Review (`PMID 26028608`, 2015):** Short-term (1–8 wk) topical symptom relief without serious adverse events; no long-term efficacy data.

## 3. Pharmacokinetics & Interactions

- **Exposure (FDA Alamast NDA021079; PubChem CID 57697):** Topical 0.1% QID × 2 wk (n = 16) yielded Cmax **4.7 ± 0.8 ng/mL**, Tmax **0.42 ± 0.05 h**, and plasma **t1/2 = 4.5 ± 0.2 h**. A single **10 mg oral dose** reached Cmax **0.723 µg/mL**.
- **Elimination:** 84–90% renally eliminated in 24 h; ~10–15% unchanged in urine after topical use. Specific CYP isoforms and formal renal/hepatic dose-adjustment thresholds are **not established** in retrieved FDA/PubMed records.
- **Interaction (`PMID 8005187`, *Eur J Clin Pharmacol* 1994):** In 7 healthy males, oral **10 mg BID** did not alter theophylline clearance or urinary metabolites (Tmax delayed).

## 4. Safety, Contraindications & Lab Monitoring Discussion

- **Contraindications/Warnings (FDA Label):** Hypersensitivity to pemirolast or excipients (e.g., lauralkonium chloride). Drops are strictly topical — not for oral/injected use. Pregnancy Category C (rat teratogenicity at oral ≥250 mg/kg; rabbit negative to 150 mg/kg; no human data). Caution in lactation; pediatric safety <3 yr unestablished.
- **Adverse Events:** No AE excess vs placebo in AORTA (52 wk, older adults). Topical trials (≤17 wk): mild headache/rhinitis/cold symptoms (10–25%), ocular irritation (<5%).
- **Monitoring Discussion (unvalidated, pragmatic if studied off-label):** Baseline/periodic **eGFR/creatinine**, **ALT/AST**, **CBC**, **K+** (negligible potassium salt load unless severe CKD), plus **lipids, HbA1c**, and guideline aortic imaging if AAA is present.

```json
{
  "id": "pemirolast",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Pémirolast",
  "name_en": "Pemirolast",
  "subtitle_fr": "Stabilisateur mastocytaire — essai AAA négatif, non approuvé pour la longévité",
  "subtitle_en": "Mast-cell stabilizer — null AAA trial, unapproved for longevity",
  "verdict_fr": "Preuves faibles et mitigées pour le vieillissement : échec de l'essai AORTA (AAA) et rang le plus bas en NMA 2026 ; aucun essai de longévité.",
  "verdict_en": "Weak, mixed evidence for aging: null Phase 2 AORTA (AAA) trial and lowest 2026 NMA rank; zero longevity or mortality RCTs.",
  "profile_fr": "Le pémirolast potassique est un stabilisateur mastocytaire (classe pyrido[1,2-a]pyrimidin-4-one) inhibant la libération d'histamine, de leucotriènes (LTC4/LTD4/LTE4) et la chimiotaxie des éosinophiles, notamment via l'influx calcique. Ciblant l'inflammation chronique médiée par les mastocytes, il a été évalué dans l'anévrisme de l'aorte abdominale (AAA) et la resténose coronaire. Il ne s'agit pas d'un médicament de longévité établi : son profil clinique pour le vieillissement repose sur des données historiques modestes contrebalancées par un essai vasculaire moderne négatif. Synthèse réservée à la discussion médicale.",
  "profile_en": "Pemirolast potassium is a pyrido[1,2-a]pyrimidin-4-one mast-cell stabilizer that inhibits antigen-induced histamine and leukotriene (LTC4/LTD4/LTE4) release and eosinophil chemotaxis, partly by limiting calcium influx. Because mast-cell inflammation contributes to vascular remodeling, it was studied in abdominal aortic aneurysm (AAA) and coronary restenosis. It is not an established longevity agent: small historical vascular trials are offset by a negative modern Phase 2 AAA trial, with zero lifespan or mortality RCTs. Intended strictly as a physician-discussion summary.",
  "dose_form_fr": "Formes commercialisées / régulatoires : collyre 0,1 % Alamast (NDA021079, approuvé FDA en 1999, désormais indiqué « Discontinued » sur Drugs@FDA) ; comprimés oraux approuvés historiquement hors États-Unis/UE pour l'asthme ou la rhinite, mais NON approuvés FDA/EMA pour usage oral. Schémas observés dans les essais (information uniquement, JAMAIS de conseil posologique) : 10, 25 ou 40 mg per os sur 52 semaines (AORTA, AAA), 20 mg/j per os sur 4 à 6 mois (resténose coronaire), 10 mg per os en prémédication unique avant paclitaxel, et 25 ou 50 mg 2×/j sur 6 semaines (asthme).",
  "dose_form_en": "Regulatory/marketed forms: 0.1% ophthalmic solution Alamast (FDA NDA021079, approved 1999, now listed Discontinued on Drugs@FDA). Oral tablets are NOT FDA- or EMA-approved for systemic use (historically marketed outside the US/EU for asthma/allergy). Observed trial regimens (descriptive only — NEVER personal dosing advice): oral 10, 25, or 40 mg for 52 weeks (AORTA AAA trial); oral 20 mg/day for 4–6 months (pre-DES coronary restenosis trials); single oral 10 mg pre-infusion (paclitaxel HSR); oral 25 or 50 mg twice daily for 6 weeks (mild chronic asthma).",
  "safety_fr": "Contre-indications (notice FDA Alamast) : hypersensibilité au pémirolast ou aux excipients (ex. chlorure de lauralkonium en collyre). Usage ophtalmique strictement topique, non destiné à l'injection ni à l'ingestion. Grossesse catégorie C FDA (tératogénicité chez le rat à ≥250 mg/kg per os ; négatif chez le lapin à 150 mg/kg ; aucune étude humaine adéquate) ; prudence en allaitement ; sécurité pédiatrique < 3 ans non établie. Tolérance observée : aucun excès d'effets indésirables vs placebo dans AORTA (52 sem., âge moyen 70,8 ans) ; céphalées/rhinites légères (10–25 %) et gêne oculaire (< 5 %) en collyre. Suivi médical pragmatique non validé si hors AMM systémique : eGFR/créatinine, ALT/AST, NFS, kaliémie (sel potassique, charge minime sauf IRC sévère), bilan lipidique/HbA1c.",
  "safety_en": "Contraindications (FDA Alamast label): hypersensitivity to pemirolast or excipients (e.g., lauralkonium chloride preservative). Ophthalmic drops are strictly topical, not for injection or oral ingestion. FDA Pregnancy Category C (rat teratogenicity at oral ≥250 mg/kg; rabbit negative to 150 mg/kg; no adequate human data); caution during lactation; pediatric safety <3 yr unestablished. Observed AEs: no excess vs placebo in AORTA (52 wk, mean age 70.8 yr); mild headache/rhinitis/cold symptoms (10–25%) and ocular discomfort (<5%) in eye-drop trials. Pragmatic, unvalidated clinician monitoring discussion if ever used systemically off-label: eGFR/creatinine, ALT/AST, CBC, K+ (minor potassium-salt consideration in severe CKD), lipids, HbA1c.",
  "human_evidence_fr": "Essai pivot négatif : AORTA (NCT01354184, Br J Surg 2015, n = 326, âge moyen 70,8 ans, AAA 39–49 mm, diabète exclu) n'a montré aucune réduction de croissance aortique (moyenne 2,42 mm/an) avec 10, 25 ou 40 mg sur 52 semaines vs placebo. Méta-analyse en réseau 2026 (13 ECR, n = 3 084) : aucun effet significatif sur la croissance, la chirurgie ou la mortalité des AAA ; pémirolast classé dernier (P-score 0,06 croissance ; 0,08 chirurgie). Signaux positifs anciens/ciblés : resténose post-PTCA (1998, n = 205 : 24,0 % vs 46,5 %, p < 0,01) et post-stent (2003, n = 84 : 15,0 % vs 34,1 %, p < 0,05 ; ère pré-DES), prophylaxie HSR paclitaxel (2006, n = 84 : 0/42 vs 5/42), asthme léger (1992, 50 mg 2×/j) et revue Cochrane allergie oculaire (2015, bénéfice court terme uniquement).",
  "human_evidence_en": "Null landmark RCT: AORTA (NCT01354184, Br J Surg 2015, n=326, mean age 70.8 yr, AAA 39–49 mm, diabetes excluded) showed no reduction in aortic expansion (mean 2.42 mm/12 mo) across 10, 25, or 40 mg for 52 wk vs placebo. A 2026 network meta-analysis (13 RCTs, n=3,084) found no significant benefit on AAA growth, surgical referral, or mortality, ranking pemirolast last (P-score 0.06 growth; 0.08 surgery). Smaller/older positive signals: pre-DES post-PTCA restenosis (1998, n=205: 24.0% vs 46.5%, p<0.01) and stent restenosis (2003, n=84: 15.0% vs 34.1%, p<0.05), paclitaxel HSR prophylaxis (2006, n=84: 0/42 vs 5/42), mild asthma (1992, n=96, 50 mg BID), and short-term ocular allergy (Cochrane 2015).",
  "pk_liver_fr": "Selon la notice FDA Alamast (NDA021079) et PubChem (CID 57697), le collyre 0,1 % 4×/j pendant 2 semaines (n = 16 volontaires sains) donne un Cmax de 4,7 ± 0,8 ng/mL à 0,42 ± 0,05 h et une demi-vie plasmatique t1/2 de 4,5 ± 0,2 h. Une dose orale unique de 10 mg atteint un Cmax de 0,723 µg/mL. L'élimination est majoritairement rénale (84–90 % en 24 h ; ~10–15 % inchangé dans l'urine après voie oculaire). Les isoenzymes CYP exactes, les seuils formels d'ajustement rénal/hépatique et le risque hépatotoxique chronique ne sont pas établis dans les sources FDA/PubMed consultées. Une étude d'interaction (n = 7, 10 mg 2×/j) n'a pas modifié la clairance ni le métabolisme de la théophylline (simple retard du Tmax).",
  "pk_liver_en": "Per FDA Alamast labeling (NDA021079) and PubChem (CID 57697), topical 0.1% QID × 2 weeks in 16 healthy adults yielded Cmax 4.7 ± 0.8 ng/mL at Tmax 0.42 ± 0.05 h and plasma t1/2 of 4.5 ± 0.2 h. A single 10 mg oral dose produced Cmax 0.723 µg/mL. Elimination is predominantly renal (84–90% within 24 h; ~10–15% excreted unchanged in urine after topical dosing). Specific CYP isoforms, formal hepatic/renal dose-adjustment thresholds, and long-term hepatotoxicity data are not established in retrieved FDA/PubMed records. In 7 healthy males (PMID 8005187), oral 10 mg BID did not alter theophylline total/renal clearance or urinary metabolites (Tmax modestly delayed).",
  "pmids": [
    "41875387",
    "25963302",
    "12892037",
    "9842024",
    "16353140",
    "1610024",
    "8005187",
    "26028608"
  ],
  "refs": [
    {
      "label": "AAA Medical Therapy NMA (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41875387/"
    },
    {
      "label": "AORTA Phase 2 RCT (Br J Surg 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25963302/"
    },
    {
      "label": "ClinicalTrials.gov NCT01354184",
      "url": "https://clinicaltrials.gov/study/NCT01354184"
    },
    {
      "label": "Stent Restenosis RCT (J Cardiol 2003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12892037/"
    },
    {
      "label": "PTCA Restenosis RCT (Am Heart J 1998)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9842024/"
    },
    {
      "label": "Cochrane Ocular Allergy Review (2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26028608/"
    }
  ]
}
```