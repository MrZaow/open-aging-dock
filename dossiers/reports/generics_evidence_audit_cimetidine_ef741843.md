<!-- task_key=generics_evidence_audit:cimetidine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Cimetidine (`generics_evidence_audit:cimetidine`)

> **Doctor-discussion summary ONLY (`rx: true`).** No personal dosing, prescribing, or self-medication advice.

## Verdict: **TIER_3** — Speculative Niche CRC Signal; Unvalidated for Healthy Aging

Cimetidine is a first-generation off-patent H2-receptor antagonist (H2RA) approved for peptic ulcer disease, GERD, and hypersecretory states (short-term 200 mg tablets have had OTC status in some markets, while 300/400/800 mg, chronic use, and off-label repurposing remain physician-supervised Rx territory). **Zero human RCTs or cohorts show longevity, healthspan, epigenetic clock, frailty, or all-cause mortality benefits** in healthy adults.

## Landmark Human Trials & Observational Evidence

- **Resected colorectal cancer — Cochrane (`PMID 22895966`, Deva & Jameson 2012, CD007814):** 6 RCTs (1995–2007; n=1,229; 5 cimetidine, 1 ranitidine). All H2RAs: HR 0.70 (95% CI 0.48–1.03; p=0.07). **Cimetidine subgroup (5 trials, n=421):** overall survival HR 0.53 (95% CI 0.32–0.87). Authors flagged heterogeneous older designs predating modern staging/adjuvant therapy and called for prospective RCTs.
- **Biomarker-stratified CRC (`PMID 11870500`, Matsumoto et al. 2002, *Br J Cancer*):** n=64 curative-resected CRC; *observed regimen:* oral cimetidine 800 mg/day + 5-FU 200 mg/day vs 5-FU alone (1 year, starting 2 weeks post-op). 10-year survival: 84.6% vs 49.8% (p<0.0001); high sLe^x (CSLEX) tumors 95.5% vs 35.1% (p=0.0001); low/negative 70.0% vs 85.7% (n.s.). Hypothesized mechanism: endothelial E-selectin blockade and immunomodulation (ReDO review, `PMID 25525463`, Pantziarka et al. 2014).
- **Gastric cancer — early positive vs larger null RCT:** Tønnesen 1988 (`PMID 2902494`, *Lancet*; n=181; *observed:* 400 mg twice daily ≤2 yr) reported median survival 450 vs 316 days. The larger double-blind **British Stomach Cancer Group RCT** (`PMID 10604733`, Langman 1999, *Br J Cancer*; n=442; *observed:* 400 mg or 800 mg twice daily) was **null**: median 13 vs 11 mo (p=0.42); 5-yr survival 21% vs 18%.
- **Cognitive aging (`PMID 21314645`, Gray et al. 2011, *J Am Geriatr Soc*):** Cohort of n=2,923 adults ≥65 (mean 6.7 yr; 585 dementia, 453 AD). Cumulative H2RA use was **not** protective (dementia p=0.35; AD p=0.23); >1,080 standard daily doses gave adj HR 1.28 (0.95–1.72) dementia and 1.41 (1.00–1.97) AD.
- **PFAPA (`PMID 42443943`, Alsabri et al. 2026):** NMA (16 studies, n=2,048) surgical vs medical (incl. cimetidine): OR 1.10 (0.21–5.69; I²=97.4%), very low certainty.

## Pharmacokinetics, DDIs & Geriatric Safety

- **CYP450 inhibition (`PMID 10411963`):** Broad competitive inhibition of CYP1A2, CYP2C9, CYP2C19, CYP2D6, and CYP3A4 creates major DDIs (warfarin, phenytoin, theophylline, tricyclics). Substrate magnitude varies (e.g., `PMID 42732925`, n=18: repeated 400 mg cimetidine + aildenafil gave Cmax GMR 0.99, AUC GMR 1.17).
- **Renal OCT2/MATE1 conflict (`PMID 3593625`, Somogyi 1987, n=7):** *Observed:* 400 mg twice daily raised metformin AUC by **50%** and cut 24 h renal clearance by **27%** (p<0.008) via OCT2/MATE1 blockade (`PMID 29975542`, Müller 2018), and tubular secretion effects can confound creatinine-based eGFR.
- **Chronic harms:** ≥2 yr H2RA use (no PPI) raised vitamin B12 deficiency risk (25,956 cases / 184,199 controls; `PMID 24327038`, Lam 2013, *JAMA*; OR 1.25 [1.17–1.34]). High/prolonged exposure can trigger reversible antiandrogenic effects (gynecomastia, reduced libido) and CNS confusion/delirium in older or renally impaired adults (**2023 AGS Beers Criteria**, `PMID 37139824`). Rare hypersensitivity: EAACI 2026 (`PMID 43062097`).

## Contraindications, Monitoring & Off-Label Status

- **Contraindications/precautions:** H2RA hypersensitivity; uninvestigated alarm symptoms (masking gastric malignancy); unadjusted severe renal/hepatic impairment; narrow-index co-meds (warfarin, theophylline, phenytoin, dofetilide, high-dose metformin); older adults at delirium risk.
- **Labs:** eGFR (+ **cystatin C** if creatinine rises), **vitamin B12** (± MMA) for prolonged use, LFTs if impaired/co-medicated, INR/drug levels for interacting agents, cognitive checks in ≥65 yr. Lipids, HbA1c, K+ are secondary unless managing comorbidities.
- **Off-label status:** Longevity, dementia prevention, and adjuvant oncology are **unapproved**; famotidine or indicated PPIs are generally preferred for acid suppression.

```json
{
  "id": "cimetidine",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Cimétidine",
  "name_en": "Cimetidine",
  "subtitle_fr": "Antagoniste H2 — Signal adjuvant colorectal ancien, fort risque d'interactions (Rx)",
  "subtitle_en": "H2-receptor antagonist — Older CRC adjunct signal, high DDI burden (Rx)",
  "verdict_fr": "Tier 3 (signal préliminaire de niche, non validé pour la longévité). Aucun essai humain ne démontre de bénéfice sur l'espérance de vie en bonne santé. Le seul signal positif notable concerne l'adjuvant post-chirurgical du cancer colorectal dans d'anciens essais hétérogènes (Cochrane : HR 0,53), alors qu'un grand ECR dans le cancer gastrique est négatif (n=442) et qu'une cohorte cognitive est neutre. Les fortes interactions CYP450/OCT2-MATE1 (+50 % d'AUC de la metformine), la carence en B12 et le risque gériatrique de confusion défavorisent son usage hors AMM.",
  "verdict_en": "Tier 3 (preliminary niche signal; unvalidated for longevity). No human trial demonstrates healthspan or lifespan benefits in healthy adults. The sole notable survival signal is resected colorectal cancer adjuvant therapy in small, older heterogeneous trials (Cochrane subgroup: HR 0.53), whereas a larger gastric cancer RCT (n=442) was null and a prospective dementia cohort showed no protection. Broad CYP450/OCT2-MATE1 interactions (+50% metformin AUC), B12 depletion, and geriatric delirium risk disfavor chronic off-label use.",
  "profile_fr": "Antagoniste compétitif des récepteurs H2 de l'histamine, historique dans l'ulcère gastroduodénal, le RGO et les états hypersécrétoires. Son intérêt en repositionnement (ReDO) repose sur des mécanismes hors acidité : blocage de l'expression endothéliale de la sélectine E (adhésion des cellules tumorales sLe^x/sLe^a) et modulation immunitaire (inhibition supposée des lymphocytes T suppresseurs). En pratique courante, elle est largement supplantée par la famotidine et les IPP en raison de son profil pharmacocinétique complexe.",
  "profile_en": "First-generation competitive histamine H2-receptor antagonist approved for peptic ulcer disease, GERD, and hypersecretory conditions. Repurposing interest (e.g., ReDO project) centers on non-acid mechanisms: blocking endothelial E-selectin expression (inhibiting sLe^x/sLe^a tumor cell adhesion) and immunomodulation (attenuating histamine-driven suppressor T-cell signaling). In routine acid-suppression care, it has been largely displaced by famotidine and PPIs due to its complex interaction profile.",
  "dose_form_fr": "À discuter exclusivement avec un médecin (usage hors AMM et formes fortes classées Rx ; le 200 mg courte durée peut être OTC selon les pays). Aucun schéma personnel recommandé ici. Schémas observés uniquement dans les essais cliniques : 800 mg/j par voie orale + 5-FU 200 mg/j pendant 1 an en adjuvant colorectal (Matsumoto 2002) ; 400 mg ou 800 mg deux fois/j dans l'ECR gastrique (Langman 1999) ; 400 mg deux fois/j dans l'étude d'interaction avec la metformine (Somogyi 1987). Adaptation rénale impérative selon le DFG.",
  "dose_form_en": "Doctor-discussion summary ONLY (no personal dosing advice; high-strength and chronic/off-label use are Rx-classified, though 200 mg short-term heartburn tablets have had OTC status in some markets). Observed clinical trial regimens only: 800 mg/day oral + 5-FU 200 mg/day for 1 year in resected CRC (Matsumoto 2002); 400 mg or 800 mg twice daily in the gastric cancer RCT (Langman 1999); 400 mg twice daily in the metformin PK study (Somogyi 1987). Renal dose adjustment is essential when eGFR is reduced.",
  "safety_fr": "Contre-indications et précautions : hypersensibilité aux anti-H2, symptomatologie gastrique d'alarme non explorée (masquage d'un cancer), insuffisance rénale/hépatique sévère non ajustée, polymédication à marge étroite (warfarine, théophylline, phénytoïne, dofétilide) et sujets ≥65 ans à risque de délirium (critères AGS Beers 2023). Effets indésirables : gynécomastie/effets antiandrogéniques réversibles à forte dose, confusion mentale chez le sujet âgé, carence en vitamine B12 à ≥2 ans (OR 1,25). Suivi biologique : DFG (et cystatine C), B12, transaminases, INR/taux sanguins des co-traitements.",
  "safety_en": "Contraindications & precautions: H2RA hypersensitivity, uninvestigated alarm symptoms (masking gastric malignancy), unadjusted severe renal/hepatic impairment, narrow-therapeutic-index co-medications (warfarin, theophylline, phenytoin, dofetilide), and older adults at delirium risk (2023 AGS Beers Criteria). Key harms: reversible antiandrogenic effects (gynecomastia, low libido) at high/chronic doses, CNS confusion in older/impaired patients, and vitamin B12 deficiency after ≥2 years (OR 1.25). Monitoring: eGFR (plus cystatin C), B12, LFTs, INR/drug levels as clinically relevant.",
  "human_evidence_fr": "Colorectal adjuvant (Cochrane, Deva & Jameson 2012, 6 ECR, n=1 229) : tous anti-H2 HR 0,70 (IC 95 % 0,48-1,03, p=0,07) ; sous-groupe cimétidine (5 essais, n=421) HR 0,53 (0,32-0,87), mais essais anciens et hétérogènes. Matsumoto 2002 (n=64) : survie à 10 ans 84,6 % vs 49,8 % (p<0,0001 ; sLe^x élevé 95,5 % vs 35,1 %). Cancer gastrique : grand ECR double aveugle négatif (Langman 1999, n=442, médiane 13 vs 11 mois, p=0,42). Démence (Gray 2011, n=2 923, 6,7 ans) : aucun effet protecteur (p=0,35 ; >1 080 doses : HR MA 1,41 [1,00-1,97]). Aucun ECR de longévité.",
  "human_evidence_en": "Adjuvant CRC (Cochrane, Deva & Jameson 2012, 6 RCTs, n=1,229): pooled H2RAs HR 0.70 (95% CI 0.48-1.03, p=0.07); cimetidine subgroup (5 trials, n=421) HR 0.53 (0.32-0.87), limited by older heterogeneous protocols. Matsumoto 2002 (n=64): 10-year survival 84.6% vs 49.8% (p<0.0001; high sLe^x 95.5% vs 35.1%). Gastric cancer: larger double-blind RCT was null (Langman 1999, n=442, median 13 vs 11 mo, p=0.42). Dementia cohort (Gray 2011, n=2,923, 6.7 yr): no protection (p=0.35; >1,080 SDDs AD HR 1.41 [1.00-1.97]). Zero healthy-aging longevity RCTs.",
  "pk_liver_fr": "Élimination majoritairement rénale (sécrétion tubulaire active), allongée en cas d'insuffisance rénale. Inhibiteur compétitif à large spectre du cytochrome P450 (CYP1A2, CYP2C9, CYP2C19, CYP2D6, CYP3A4), exposant à des interactions cliniquement majeures (ampleur dépendante du substrat). Bloque également les transporteurs rénaux OCT2 et MATE1/MATE2-K : dans l'étude humaine Somogyi 1987 (n=7), elle augmente l'AUC plasmatique de la metformine de 50 % et réduit sa clairance rénale de 27 % (p<0,008), et peut fausser la créatininémie sans altérer le vrai DFG.",
  "pk_liver_en": "Primarily cleared renally via active tubular secretion, with elimination prolonged in renal impairment. Broad-spectrum competitive CYP450 inhibitor (CYP1A2, CYP2C9, CYP2C19, CYP2D6, CYP3A4), driving major drug-drug interactions whose magnitude varies by substrate. Also inhibits renal OCT2 and MATE1/MATE2-K transporters: in humans (Somogyi 1987, n=7), it raised metformin plasma AUC by 50% and reduced 24 h renal clearance by 27% (p<0.008), and can confound creatinine-based eGFR via altered tubular secretion.",
  "pmids": [
    "22895966",
    "11870500",
    "10604733",
    "21314645",
    "3593625",
    "24327038",
    "37139824",
    "25525463"
  ],
  "refs": [
    {
      "label": "Deva & Jameson 2012 — Cochrane CRC H2RA Review (CD007814)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22895966/"
    },
    {
      "label": "Matsumoto et al. 2002 — Br J Cancer (sLe^x/sLe^a CRC)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11870500/"
    },
    {
      "label": "Langman et al. 1999 — Br J Cancer (Gastric Cancer RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10604733/"
    },
    {
      "label": "Gray et al. 2011 — J Am Geriatr Soc (Dementia Cohort)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21314645/"
    },
    {
      "label": "Somogyi et al. 1987 — Br J Clin Pharmacol (Metformin DDI)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3593625/"
    },
    {
      "label": "2023 AGS Beers Criteria — J Am Geriatr Soc",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37139824/"
    }
  ]
}
```