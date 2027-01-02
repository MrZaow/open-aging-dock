<!-- task_key=generics_evidence_audit:famotidine_h2_antagonist | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Famotidine (H2-Receptor Antagonist) — Clinical Evidence Audit

**Verdict:** `TIER_3` (Insufficient & Mixed Human Evidence — No Proven Longevity Benefit)
**Scope:** Prescription-flagged (`rx: true`) off-patent generic; **doctor-discussion summary only** (no dosing or self-medication advice).

## 1. Regulatory & Off-Label Status
Famotidine is a competitive H2-receptor antagonist (H2RA) approved for GERD, peptic ulcer disease, pathological hypersecretory conditions, and heartburn. Low-dose tablets (10–20 mg) are OTC in some countries (e.g., US); higher strengths, chronic ulcer regimens, and IV forms are Rx (audited as `rx: true`). **All longevity, healthspan, neuroprotective, cardiovascular, post-viral, and immunomodulatory uses are strictly off-label.**

## 2. Human Clinical Trials & Observational Evidence
No RCT tests famotidine for lifespan, biological aging clocks, frailty, sarcopenia, or all-cause mortality in healthy aging adults. Non-GI evidence is mixed, mostly null on primary/durable endpoints, or unreplicated:

- **Post-COVID Fatigue — STIMULATE-ICP (Lancet Infect Dis 2026; PMID 42419335):** Phase 3 open-label RCT (n=778; ISRCTN10665760). Famotidine 40 mg + loratadine 10 mg daily × 12 wks gave a small FAS fatigue reduction (-1.48 pts, 95% CI -2.88 to -0.08; p=0.038). **Not sustained at 24 wks**; confounded by loratadine and open-label design.
- **PAH — REHAB-PH (Chest 2025; PMID 39761829):** 24-wk DB-PC RCT (n=80, 79 treated; NCT03554291), 20 mg/d. **Null primary endpoint** (6MWD +4.7 m placebo vs -17.0 m famotidine; p=0.24) and null secondary endpoints (BNP, NYHA, RV echo, QoL).
- **Acute COVID-19 (Gut 2022; PMID 35144974):** Phase 2 DB-PC RCT (n=55 ITT; NCT04724720), 80 mg TID × 14 d. **Primary time to resolution null (p=0.4).** Secondary symptom rate faster (p<0.0001; 50% reduction 8.2 vs 11.4 d) with lower IFN-α at day 7 (p=0.04). Hospitalized meta-analysis (4 observational studies, n=46,435; PLoS One 2021, PMID 34735523): **no benefit** for composite outcomes (HR 0.63, 95% CI 0.35–1.16) or mortality (HR 0.67, 95% CI 0.26–1.73; I² 83.7–88.1%); see also J Infect 2023 (PMID 36462586).
- **Chronic Heart Failure (JACC 2006; PMID 17010798):** Retrospective (n=159) plus open-label RCT (n=50; 30 mg/d vs teprenone × 6 mo) reported lower NYHA class, BNP (183±26 vs 285±41 pg/mL), LV size, and CHF readmissions (4% vs 24%, p<0.05). Unreplicated in 20 yrs by a DB-PC RCT; older crossover trials (PMID 1544289, 2565841) noted mild negative inotropy.
- **Alzheimer's / Dementia (EBioMedicine 2026; PMID 42697072):** Target trial emulation (122,972 discovery; 335,506 TriNetX) linked famotidine to lower MCI-to-ADRD progression (RR 0.64, 95% CI 0.55–0.74). Observational EHR signal only; no RCT.
- **Other Context:** Pre-op colorectal cancer RCT (n=23, 40 mg/d × 7 d; PMID 15882879) increased TILs without survival benefit. In septic shock prophylaxis (Crit Care Med 2026, n=15,102; PMID 41405382), PPIs lowered GI bleeding vs H2RAs (OR 0.78, 95% CI 0.64–0.96); mortality similar (OR 0.98).

## 3. Observed Trial Regimens (Context Only)
Oral regimens studied: 20 mg/d (REHAB-PH), 30 mg/d (CHF pilot), 40 mg/d (+ loratadine 10 mg in STIMULATE-ICP, or pre-op CRC), and supratherapeutic 80 mg TID × 14 d (acute COVID-19). Not prescribing guidance.

## 4. PK, Contraindications & Lab Monitoring
- **PK (FDA Label):** Oral bioavailability 40–50%; protein binding 15–20%; ~30–35% metabolic (S-oxide; minimal CYP450 interactions). **65–70% renally cleared** (active tubular secretion). t1/2 2.5–3.5 h normally, >20 h in severe renal impairment; AUC doubles (moderate) or rises ≥5× (severe), requiring adjustment for CrCl <60 mL/min.
- **Contraindications & Cautions:** Hypersensitivity to famotidine/H2RAs. Risks: CNS toxicity/delirium in renal impairment or older adults (ICU emulation, PMID 43127653: MIMIC-IV PPI vs famotidine RR 0.86 [confounding noted]; eICU-CRD RR 0.97; awake/lightly sedated RR 0.74), masking gastric malignancy, mild negative inotropy, QTc risk with polypharmacy/renal failure, and reduced pH-dependent drug absorption.
- **Monitoring:** Baseline/periodic **eGFR/CrCl**, **serum vitamin B12** in long-term use (≥2 yrs OR 1.25, 95% CI 1.17–1.34 vs PPI OR 1.65; JAMA 2013, PMID 24327038), GI red flags, and electrolytes/ECG if indicated (HbA1c/lipids not directly altered).

## 5. Verdict Rationale (`TIER_3`)
Acceptable approved GI safety profile and plausible H2-inflammation biology distinguish famotidine from Tier 4 (net harm), but null/non-durable non-GI RCTs and zero longevity trials preclude Tier 1/2.

```json
{
  "id": "famotidine_h2_antagonist",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Famotidine (antagoniste H2)",
  "name_en": "Famotidine (H2 antagonist)",
  "subtitle_fr": "Antisécrétoire H2 hors AMM pour la longévité : preuves humaines mixtes ou nulles",
  "subtitle_en": "Off-label H2 blocker for longevity: mixed, non-durable or null human trials",
  "verdict_fr": "Tier 3 — Preuves insuffisantes / mixtes hors indications digestives",
  "verdict_en": "Tier 3 — Insufficient / mixed human evidence outside GI indications",
  "profile_fr": "Antagoniste compétitif des récepteurs H2 à l'histamine, approuvé dans le RGO, les ulcères gastroduodénaux et les syndromes hypersécrétoires. Proposé de façon exploratoire pour la longévité ou le repositionnement (inflammation innée, mastocytes, post-viral, insuffisance cardiaque, déclin cognitif). Aucun essai clinique randomisé ne démontre un bénéfice sur la longévité, la mortalité globale ou les horloges biologiques. Usage strictement hors AMM hors gastro-entérologie.",
  "profile_en": "Competitive histamine H2-receptor antagonist approved for GERD, peptic ulcer disease, and hypersecretory disorders. Explored for repurposing around innate inflammation, mast-cell/histamine signaling, post-viral syndromes, heart failure, and neurodegeneration. No randomized trial demonstrates lifespan, all-cause mortality, or biological-aging benefit. All non-GI uses are strictly off-label and reserved for physician-supervised discussion only.",
  "dose_form_fr": "Comprimés oraux (souvent OTC à faible dose 10–20 mg selon pays ; prescription à dose élevée ou IV). Schémas observés dans les essais (contexte uniquement, aucun conseil posologique) : 20 mg/j × 24 sem (HTAP), 30 mg/j × 6 mois (IC ouverte), 40 mg/j + loratadine 10 mg × 12 sem (COVID long), 80 mg × 3/j × 14 j (COVID aigu phase 2). Discuter exclusivement avec un médecin.",
  "dose_form_en": "Oral tablets (OTC at 10–20 mg in some countries; Rx for higher doses or IV formulations). Observed trial regimens strictly for context (not personal dosing advice): 20 mg/day × 24 wk (PAH), 30 mg/day × 6 mo (open-label CHF), 40 mg/day + loratadine 10 mg × 12 wk (long COVID), and 80 mg TID × 14 d (phase 2 acute COVID-19). Review exclusively with a physician.",
  "safety_fr": "Contre-indication : hypersensibilité grave à la famotidine ou aux autres anti-H2. Précautions : insuffisance rénale modérée à sévère (CrCl <60 mL/min → confusion, délirium, hallucinations), risque de masquage d'un cancer gastrique, surveillance QTc en cas de polymédication ou d'IR, et inotropisme négatif léger décrit dans d'anciens essais croisés. Surveillance médicale : eGFR/CrCl, vitamine B12 au long cours (≥2 ans, OR 1,25 ; JAMA 2013), signes d'alarme digestifs ; HbA1c/lipides non modifiés directement.",
  "safety_en": "Contraindicated in serious hypersensitivity to famotidine or other H2RAs. Cautions: moderate-to-severe renal impairment (CrCl <60 mL/min raises CNS toxicity/delirium risk), potential masking of gastric malignancy, QTc caution with polypharmacy/renal failure, mild negative inotropy noted in older crossover studies, and pH-dependent drug absorption. Monitoring: baseline/periodic eGFR/CrCl, vitamin B12 on long-term therapy (≥2 yrs, OR 1.25; JAMA 2013), and GI red flags. HbA1c/lipids are not directly altered.",
  "human_evidence_fr": "Aucun ECR de longévité. COVID long (STIMULATE-ICP, Lancet Infect Dis 2026, n=778, ouvert) : famotidine + loratadine réduit modestement la fatigue FAS à 12 sem (-1,48 pt, p=0,038), mais l'effet disparaît à 24 sem. HTAP (REHAB-PH, Chest 2025, n=80) : critère principal 6MWD nul (p=0,24). COVID aigu (Gut 2022, n=55) : délai de guérison nul (p=0,4) ; vitesse accélérée (p<0,0001) et baisse IFN-α. Méta-analyse COVID hospitalisé (PLoS One 2021, n=46 435) : nul. IC (JACC 2006, n=50, ouvert) et ADRD (EBioMedicine 2026, RR 0,64) restent exploratoires.",
  "human_evidence_en": "Zero longevity RCTs. Long COVID (STIMULATE-ICP, Lancet Infect Dis 2026, n=778, open-label): famotidine + loratadine slightly lowered 12-wk FAS fatigue (-1.48 pts, p=0.038), NOT sustained at 24 wks. PAH (REHAB-PH, Chest 2025, n=80): null 6MWD primary endpoint (p=0.24). Acute COVID-19 (Gut 2022, n=55): null primary time to resolution (p=0.4); faster symptom-rate/IFN-α reduction. Hospitalized COVID-19 meta-analysis (PLoS One 2021, n=46,435): null mortality/composite. Open-label CHF (JACC 2006, n=50) and ADRD emulation (EBioMedicine 2026, RR 0.64) remain unconfirmed.",
  "pk_liver_fr": "Biodisponibilité orale 40–50 %, liaison protéique 15–20 %. Métabolisme hépatique minime (~30–35 %, métabolite S-oxyde) ; très peu d'interactions CYP450 comparé à la cimétidine. Élimination majoritairement rénale (65–70 %, sécrétion tubulaire active). Demi-vie 2,5–3,5 h (fonction rénale normale), dépassant 20 h en insuffisance rénale sévère ; AUC doublée en IR modérée et ≥5× en IR sévère, imposant un ajustement posologique/espacement dès CrCl <60 mL/min selon la notice FDA. Risque de délirium ICU débattu (J Intensive Care 2026).",
  "pk_liver_en": "Oral bioavailability 40–50%; plasma protein binding 15–20%. Minimal hepatic metabolism (~30–35% S-oxide metabolite), sparing CYP450 pathways versus cimetidine. Eliminated predominantly renally (65–70%, active tubular secretion). Half-life 2.5–3.5 h normally, extending >20 h in severe renal failure; AUC doubles in moderate and rises ≥5× in severe impairment, requiring FDA-label dose/interval adjustment for CrCl <60 mL/min. ICU delirium signal vs PPIs remains mixed/confounded (J Intensive Care 2026).",
  "pmids": [
    "42419335",
    "39761829",
    "35144974",
    "17010798",
    "42697072",
    "24327038",
    "43127653",
    "34735523"
  ],
  "refs": [
    {
      "label": "FDA Label — Pepcid (Famotidine, NDA 019462)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2018/019462s039lbl.pdf"
    },
    {
      "label": "STIMULATE-ICP RCT — Lancet Infect Dis 2026 (PMID 42419335)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42419335/"
    },
    {
      "label": "REHAB-PH PAH RCT — Chest 2025 (PMID 39761829)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39761829/"
    },
    {
      "label": "COVID-19 Phase 2 RCT — Gut 2022 (PMID 35144974)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35144974/"
    },
    {
      "label": "CHF Trial — J Am Coll Cardiol 2006 (PMID 17010798)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17010798/"
    },
    {
      "label": "Vitamin B12 & H2RAs — JAMA 2013 (PMID 24327038)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24327038/"
    }
  ]
}
```