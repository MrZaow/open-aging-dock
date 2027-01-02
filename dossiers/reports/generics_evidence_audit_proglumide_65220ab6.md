<!-- task_key=generics_evidence_audit:proglumide | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Executive Clinical Assessment — Proglumide (`TIER_3`)

*Doctor-discussion summary only (`rx: true`). Not medical advice, dosing guidance, or an endorsement of off-label self-medication.*

Proglumide (CAS `6620-60-6`; legacy ex-US names incl. *Milid*, *Xylamide*, *Nulsa*) is an older, non-selective oral cholecystokinin receptor antagonist (CCK-AR / CCK-BR; gastrin receptor) with preclinical partial FXR agonism (mean binding affinity `215 nM`, PMID `35163821`). Originally studied ex-US for peptic ulcer disease, it is **not FDA-approved** (OpenFDA Drugs@FDA query returns no approval) and holds **no EMA or FDA approval for longevity, NASH/MASH, chronic pancreatitis, or cancer**.

**Verdict — `TIER_3` (Exploratory / Investigational Only):** There are **zero human RCTs** evaluating proglumide for aging, lifespan, healthspan, frailty, or mortality in healthy adults. Assignment to `TIER_3` reflects a biologically plausible anti-fibrotic/anti-inflammatory repurposing signal in early-phase human hepatopancreatic studies with acceptable short-term Phase 1 tolerability—not proven clinical efficacy or suitability for general longevity prescribing.

### Landmark Human Clinical Studies

- **NASH / MASH Phase 1 Ascending-Dose Trial (NCT04152473; Rabiee et al., *Clin Pharmacol Ther* 2022; PMID `36087237`):** Open-label, non-placebo-controlled trial in `n = 18` adults (`n = 6`/cohort) over 12 weeks at oral trial regimens of `800`, `1,200`, or `1,600 mg/day`. No serious adverse events (SAEs) and no body-weight change occurred. Median percent changes at Week 12 across cohorts 1/2/3 were `+8.42%`, `-5.05%`, `-22.23%` for ALT and `+8.13%`, `-5.44%`, `-28.87%` for FibroScan liver stiffness (kPa). Controlled attenuation parameter (CAP) steatosis fell (`P < 0.05`), and blood microRNAs plus 4-hydroxyproline shifted toward reduced fibrosis. *Key limitation:* tiny, unblinded cohorts lacking histological biopsy confirmation or placebo control.
- **Hepatic Impairment PK & Safety Study (NCT04814602; Hsu et al., *Pharmaceutics* 2022; PMID `35336003`):** Single oral `400 mg` dose in `n = 11` subjects (healthy controls vs Child-Pugh A/B cirrhosis). Mean `Cmax` was `7,847`, `9,721`, and `10,635 ng/mL` (`Tmax ~1 h`), serum elimination `t1/2 = 3 h`, and peak urine concentration `~411 µg/mL` at `3 h` (declining by `5 h`). No adverse events occurred; liver panels were unchanged or improved.
- **Metastatic PDAC Phase 1 Lead-In (NCT05827055; Smith et al., *Pharmaceutics* 2026; PMID `41900865`):** Open-label PROGEM lead-in combining gemcitabine/nab-paclitaxel with oral proglumide `1,200 mg/day` (`400 mg TID` per ClinicalTrials.gov; mean age `68.2 y`, range `54–74 y`). Well tolerated with no unexpected treatment-related AEs. Week 8 biopsies showed decreased Ki67+, collagen1α1, and M2 TAMs with higher CD8+ T-cells and NK cells; McGill pain scores decreased at Week 24/EOT. Randomized Phase 2 outcomes remain pending.
- **Adjuvant Cardiac Adenocarcinoma RCT (Chen et al., *World J Gastroenterol* 2005; PMID `15849809`):** `n = 301` post-resection (`153` proglumide `0.4 g TID` preprandially `>5 yr` vs `148` surgery alone). Five- and 10-year survival were `26.8%` vs `18.2%` and `17.6%` vs `8.9%` (univariate log-rank `P = 0.0460`), **but proglumide was NOT an independent prognostic factor in multivariable Cox regression (`P = 0.081`)**. No definite hepatic or renal toxicity was reported.
- **Legacy Analgesia & Ulcer Trials:** Short double-blind crossover RCTs showed modest opioid-adjunct analgesia with morphine (`n = 36`, 2 wk, median VAS `8→6` vs `7` placebo; PMID `9806692`) and dihydrocodeine (`n = 30`, mean score `8.12→6.82` vs `7.89` placebo; PMID `12792559`). Open duodenal ulcer study (`1,600 mg/day` vs famotidine `40 mg`, `n = 97` analyzed; PMID `8644481`) showed 8-week healing of `83.3%` vs `94%` (`P > 0.05`) with 3 transient skin rashes. Ongoing Phase 1/2 chronic pancreatitis trial: NCT05551858 (`400 mg TID` vs placebo, est. 2030).

### Trial Monitoring, Contraindications & Drug Interactions

- **Observed Trial Monitoring (`NCT04152473`, `NCT05551858`, `36087237`, `35336003`):** Baseline and periodic CBC (WBC, Hb, platelets), comprehensive metabolic panel (ALT, AST, ALP, total bilirubin, PT/INR, creatinine, BUN, eGFR, electrolytes including K⁺), HbA1c, and non-invasive liver fibrosis/steatosis imaging (FibroScan/CAP) in metabolic cohorts.
- **Key Exclusions / Contraindications (Trial Protocols):** Pregnancy or lactation; CKD/renal impairment (`eGFR < 60 mL/min/1.73m²` in NCT05551858; `< 90` in NCT04814602; creatinine `> 2.0 mg/dL`); active gallbladder disease or biliary dyskinesia; Child-Pugh C cirrhosis, hepatic encephalopathy, or recent variceal bleed; active viral/autoimmune hepatitis or alcohol abuse; ALT/AST `> 2–5× ULN`; uncontrolled CVD, diabetes (`HbA1c > 8%` or T1D in NCT05551858), or cytopenias (`WBC < 3.5 K/µL`, `Hb < 8.5–9.5 g/dL`, `platelets < 150k/mm³`).
- **Interactions & Warnings:** May potentiate exogenous opioids (PMIDs `9806692`, `12792559`), antagonized haloperidol efficacy in a Huntington's chorea pilot (`n = 8`, PMID `8591802`), and worsened carboplatin bone-marrow CFU-GM toxicity in rats (PMID `40586867`). ClinicalTrials.gov Phase 1 trial NCT06017323 was withdrawn (`n = 0`).

### Clinical Bottom Line

Discuss with a specialist only in the context of registered clinical trials (`NCT05551858`, `NCT05827055`) for chronic pancreatitis, MASH, or PDAC. Evidence does **not** support off-label longevity use outside formal protocols.

```json
{
  "id": "proglumide",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Proglumide",
  "name_en": "Proglumide",
  "subtitle_fr": "Antagoniste oral historique des récepteurs CCK étudié dans la fibrose hépato-pancréatique (Rx, non approuvé FDA)",
  "subtitle_en": "Legacy oral CCK receptor antagonist investigated for liver and pancreatic fibrosis (Rx, unapproved FDA)",
  "verdict_fr": "TIER 3 — Signal exploratoire uniquement : données Phase 1 anti-fibrotiques prometteuses et tolérance courte rassurante, mais aucune autorisation FDA ni ECR humain de longévité.",
  "verdict_en": "TIER 3 — Exploratory investigational signal only: early Phase 1 anti-fibrotic/TME data and benign short-term safety, but no FDA approval and zero human longevity RCTs.",
  "profile_fr": "Le proglumide (CAS 6620-60-6 ; anciens noms hors US : Milid, Xylamide, Nulsa) est un antagoniste oral non sélectif des récepteurs de la cholécystokinine (CCK-AR/CCK-BR, gastrine), libre de brevet, doté d'un agonisme partiel FXR préclinique. Ancien médicament anti-ulcéreux, il n'est pas approuvé par la FDA ni autorisé par l'EMA/FDA pour la longévité ou la fibrose. Son intérêt translationnel vise le blocage des cellules étoilées, de la fibrose hépato-pancréatique et des macrophages M2 immunosuppresseurs (PMID 33115780, 41900865). Les données humaines restent précoces et hors champ géroscience.",
  "profile_en": "Proglumide (CAS 6620-60-6; legacy ex-US brands Milid, Xylamide, Nulsa) is an off-patent, non-selective oral cholecystokinin receptor antagonist (CCK-AR/CCK-BR, gastrin receptor) with preclinical partial FXR agonism. Developed decades ago for peptic ulcer disease, it is not FDA-approved and holds no EMA/FDA geroscience or anti-fibrotic authorization. Mechanistic interest centers on blocking CCK-driven stellate-cell activation, hepatic/pancreatic fibrosis, and immunosuppressive M2 macrophage signaling (PMIDs 33115780, 41900865). Human data remain confined to small early-phase hepatic, pancreatic, pain, and legacy GI studies—never longevity.",
  "dose_form_fr": "Schémas observés en essais cliniques UNIQUEMENT (AUCUN conseil de posologie personnelle) : proglumide oral administré dans des études à 800, 1 200 ou 1 600 mg/j sur 12 semaines dans la NASH (PMID 36087237), 1 200 mg/j (400 mg ×3/j selon NCT05827055) avec chimiothérapie dans le cancer pancréatique (PMID 41900865), dose unique de 400 mg en PK hépatique (PMID 35336003), et 0,4 g ×3/j préprandial en oncologie gastrique (PMID 15849809). Statut non approuvé FDA et hors indication longévité : usage réservé aux essais encadrés par un médecin.",
  "dose_form_en": "Observed trial regimens ONLY (NOT personal dosing or prescribing advice): oral proglumide capsules/tablets administered in clinical trials at 800, 1,200, or 1,600 mg/day for 12 weeks in NASH (PMID 36087237), 1,200 mg/day (400 mg TID per NCT05827055) with chemotherapy in PDAC (PMID 41900865), 400 mg single dose in hepatic PK assessment (PMID 35336003), and 0.4 g TID preprandially in gastric cancer follow-up (PMID 15849809). Off-label / unapproved status: no FDA approval (OpenFDA: no record) and no longevity indication; any exposure belongs strictly in approved clinical trials under physician oversight.",
  "safety_fr": "Tolérance précoce globalement favorable (aucun EIG dans NASH n=18 ni PK cirrhose n=11 ; 3/48 éruptions cutanées transitoires, PMID 8644481). Suivi biologique en essai : NFS (leucocytes, Hb, plaquettes), fonction rénale (créatinine, urée, DFGe), bilan hépatique (ALAT, ASAT, PAL, bilirubine, TP/INR), ionogramme (dont K+), HbA1c, et FibroScan/CAP. Exclusions clés : grossesse/allaitement, IRC (DFGe<60–90 ; Cr>2,0 mg/dL), pathologie ou dyskinésie biliaire active, cirrhose Child-Pugh C, hépatite virale/auto-immune, alcoolisme actif, ALAT/ASAT>2–5× LSN, MCV/diabète non contrôlés. Potentialise les opioïdes (PMID 9806692, 12792559) ; réduit l'effet de l'halopéridol (PMID 8591802) ; myélotoxicité accrue avec carboplatine chez le rat (PMID 40586867).",
  "safety_en": "Short-term Phase 1 tolerability was favorable (no SAEs in NASH n=18 or cirrhosis PK n=11; transient skin rash in 3/48 ulcer patients, PMID 8644481). Trial lab monitoring spans CBC (WBC, Hb, platelets), renal panel (creatinine, BUN, eGFR), liver panel (ALT, AST, ALP, bilirubin, PT/INR), electrolytes (incl. K+), and HbA1c, plus FibroScan/CAP in metabolic cohorts. Key trial exclusions: pregnancy/lactation, CKD (eGFR<60–90; Cr>2.0 mg/dL), active gallbladder disease/dyskinesia, Child-Pugh C cirrhosis, viral/autoimmune hepatitis, alcohol abuse, ALT/AST>2–5x ULN, uncontrolled CVD/diabetes. Potentiates opioids (PMIDs 9806692, 12792559); reduced haloperidol effect in pilot (PMID 8591802); rat carboplatin myelotoxicity warning (PMID 40586867).",
  "human_evidence_fr": "Aucun ECR humain sur le vieillissement, la fragilité ou la mortalité chez l'adulte sain n'existe. Phase 1 NASH ouverte (NCT04152473, PMID 36087237 ; n=18, 12 sem.) : variation médiane FibroScan +8,13 %, -5,44 %, -28,87 % (kPa) et ALAT +8,42 %, -5,05 %, -22,23 % (800/1 200/1 600 mg/j), baisse CAP (P<0,05), sans EIG — signal exploratoire sans placebo ni biopsie. Phase 1 PROGEM pancréas (PMID 41900865) : remodelage tumoral (baisse Ki67+, collagène1α1, TAM M2 ; hausse CD8+/NK). ECR adénocarcinome du cardia (n=301, PMID 15849809) : survie univariée P=0,0460 mais non significative en Cox multivarié (P=0,081). Petits ECR douleur sous opioïdes (PMID 9806692, 12792559) : effet modeste ; essai ulcère (PMID 8644481) sans différence vs famotidine.",
  "human_evidence_en": "No human longevity, aging, frailty, or healthy-adult mortality RCT exists. In NASH Phase 1 (NCT04152473, PMID 36087237; n=18 open-label, 12 wk), FibroScan kPa median changes were +8.13%, -5.44%, -28.87% and ALT +8.42%, -5.05%, -22.23% (800/1,200/1,600 mg/day), with lower CAP steatosis (P<0.05) and no SAEs—exploratory only without placebo or biopsy. PDAC Phase 1 lead-in (PMID 41900865) showed favorable TME remodeling (lower Ki67+, collagen1α1, M2 TAMs; higher CD8+/NK). Cardiac adenocarcinoma RCT (n=301, PMID 15849809) showed univariate survival gain (P=0.0460) but NS on Cox regression (P=0.081). Small opioid-adjunct RCTs (PMIDs 9806692, 12792559) showed modest pain scores; ulcer study (PMID 8644481) matched famotidine statistically (NS).",
  "pk_liver_fr": "En étude PK à dose unique orale de 400 mg (NCT04814602, PMID 35336003 ; n=11), la Cmax atteignait 7 847 ng/mL (témoins), 9 721 ng/mL (Child-Pugh A) et 10 635 ng/mL (Child-Pugh B), avec un Tmax ~1 h et une demi-vie d'élimination sérique de 3 h. Le pic urinaire (~411 µg/mL) survient à 3 h et décroît à 5 h, traduisant une élimination rénale rapide et une hausse modérée d'exposition dans la cirrhose compensée. Bilans hépatiques stables ou améliorés, sans effet indésirable. Les stades Child-Pugh C et l'IRC (DFGe<60–90) ne sont pas évalués.",
  "pk_liver_en": "In single-dose 400 mg oral PK testing (NCT04814602, PMID 35336003; n=11), Cmax was 7,847 ng/mL (healthy controls), 9,721 ng/mL (Child-Pugh A), and 10,635 ng/mL (Child-Pugh B), reaching Tmax around 1 h with a serum elimination half-life of 3 h. Peak urine concentration (~411 µg/mL) occurred at 3 h and declined by 5 h, indicating rapid urinary clearance and modest exposure elevation in compensated cirrhosis. Liver panels stayed unchanged or improved without adverse events. Preclinical models show CCK-BR blockade prevents NASH/HCC (PMID 33115780); CKD (eGFR<60–90) and Child-Pugh C remain uncharacterized.",
  "pmids": [
    "36087237",
    "35336003",
    "41900865",
    "15849809",
    "9806692",
    "12792559",
    "8644481",
    "33115780"
  ],
  "refs": [
    {
      "label": "Rabiee et al., Clin Pharmacol Ther 2022 (NASH Phase 1)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36087237/"
    },
    {
      "label": "Hsu et al., Pharmaceutics 2022 (Cirrhosis PK)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35336003/"
    },
    {
      "label": "Smith et al., Pharmaceutics 2026 (PROGEM Phase 1)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41900865/"
    },
    {
      "label": "Chen et al., World J Gastroenterol 2005 (Adjuvant RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15849809/"
    },
    {
      "label": "ClinicalTrials.gov NCT04152473 (NASH Phase 1)",
      "url": "https://clinicaltrials.gov/study/NCT04152473"
    },
    {
      "label": "ClinicalTrials.gov NCT05551858 (Chronic Pancreatitis Ph 1/2)",
      "url": "https://clinicaltrials.gov/study/NCT05551858"
    }
  ]
}
```