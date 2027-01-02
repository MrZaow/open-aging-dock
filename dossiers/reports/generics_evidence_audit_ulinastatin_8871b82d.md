<!-- task_key=generics_evidence_audit:ulinastatin | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Ulinastatin (`ulinastatin`) — Clinical Evidence Audit (`TIER_3`)

> **Doctor-discussion summary only (`rx: true`).** No personal dosing, prescription, or self-medication guidance. Ulinastatin is an acute-care **IV-only** Kunitz-type serine protease inhibitor (bikunin) with **no FDA/EMA approval** and **zero chronic longevity or healthspan RCTs**.

## 1. Regulatory & Off-Label Status
- **Approved markets (acute Rx):** Japan (*Miraclid*), China (NMPA), India (CDSCO), and South Korea for acute/chronic pancreatitis, shock, or severe sepsis.
- **US / EU status:** **Not approved** by the FDA or EMA (only isolated orphan-drug designations). No oral formulation exists; human-urine-derived or recombinant IV biologic only.

## 2. Verified Landmark Human Evidence (PubMed Live-Checked)
- **Sepsis — ADJUST Multicenter RCT (`PMID 42994751`, *Chest* 2026, NCT02647554):** Double-blind, placebo-controlled ICU trial (347 randomized; 340 safety; 335 ITT: 165 UTI, 170 placebo). 28-day all-cause mortality: **23.6% (39/165) vs 22.9% (39/170)** (diff +0.7%, 95% CI −8.4% to 9.7%, p = 0.98; **HR 1.03, 95% CI 0.66–1.61, p = 0.90**). Secondary mortality and LOS endpoints were null. **Adverse events increased:** 56.8% (96/169) vs 42.7% (73/171), +14.1% (95% CI 3.6%–24.6%, p = 0.009). Routine sepsis use is unsupported.
- **Sepsis — Pilot RCT (`PMID 24737258`, Karnad, *Intensive Care Med* 2014):** Double-blind Indian trial (122 randomized, 114 completed). Primary ITT 28-day mortality was **null** (10.2% [6/59] vs 20.6% [13/63], p = 0.11). Modified ITT (≥6 doses) reached p = 0.045 (7.3% vs 20.3%; multivariate OR 0.26, 95% CI 0.07–0.95) with lower new organ failure (10 vs 26, p = 0.003).
- **Sepsis — Regional Meta-Analysis (`PMID 31849646`, Wang, *Front Pharmacol* 2019):** 13 RCTs + 2 prospective studies (n = 1,358, largely CNKI/Asian cohorts) reported lower mortality (OR 0.48, 95% CI 0.35–0.66, I² = 13%), lower MODS (OR 0.30), and lower IL-6/TNF-α with higher IL-10. ADJUST's null result highlights regional/small-study inflation bias.
- **Acute Pancreatitis (`PMID 40890662`, *BMC Gastroenterol* 2025; `PMID 36289288`, *Sci Rep* 2022):** Pooled 7 SAP studies showed lower mortality risk (95% CI RR 0.20–0.65, I² = 53%) and lower CRP/TNF-α/IL-6, but null hospital stay (I² = 98%) and APACHE-II (I² = 97%). Across 9 RCTs (n = 1,037) adding ulinastatin to somatostatin analogue, ARDS, AKI, and MODS fell, though mortality reduction was **non-significant**.
- **Elderly Perioperative Cognition / POCD (`PMID 34248475`, *Front Neurosci* 2021; `PMID 42875195`, *Ann Thorac Cardiovasc Surg* 2026):** 10-RCT meta-analysis in elderly surgery showed lower early POCD (RR 0.29, 95% CI 0.21–0.41, p < 0.00001) plus lower TNF-α/S100β/CRP/IL-6. A 2026 multicenter double-blind cardiac-valve RCT (n = 300) confirmed fewer early POCD cases (24/150 vs 42/150, p < 0.05) and lower MMP-9/S100β.
- **Healthy-Volunteer Safety (`PMID 28493932`, Chen, *PLoS One* 2017):** Single 2-h IV ascending-dose RCT (n = 51); 13 mild AEs (11 UTI vs 2 placebo), zero serious AEs. Common drug-related AEs: dizziness, injection-site pain, and **decreased WBC count**.

## 3. Observed Acute Trial Regimens (Descriptive Only)
No chronic longevity regimen exists. Hospital-trial IV regimens: **200,000 IU q12h × 5 days** (`PMID 24737258`), **400,000 IU q8h up to 10 days** (`PMID 42994751`), and **single 2-h infusions of 3×10⁵–80×10⁵ U** (`PMID 28493932`).

## 4. PK, Contraindications & Lab Monitoring
- **PK/Clearance:** Terminal half-life ~30–40 min in healthy adults; predominantly renal elimination (~24% unchanged in urine within 6 h), minor hepatic/non-renal clearance — impractical for chronic outpatient use.
- **Safety & Contraindications:** Prior hypersensitivity/anaphylaxis (absolute; rare anaphylactic shock risk). Risks: leukopenia/thrombocytopenia, rash, phlebitis, GI upset, non-depolarizing neuromuscular blocker interaction, excess AEs in ADJUST (+14.1%).
- **Lab Monitoring (inpatient/trial):** CBC (WBC, platelets), `eGFR`/creatinine, AST/ALT, electrolytes (`K+`), infusion allergy checks. Lipids and `HbA1c` are **not** specific short-term toxicity targets.

## 5. Verdict: `TIER_3`
Genuine acute anti-inflammatory, pancreatitis-complication, and early-POCD signals prevent outright dismissal, but **zero chronic longevity RCTs**, the **null 2026 ADJUST sepsis trial with higher AEs**, **IV-only ~40-min PK**, and **no FDA/EMA approval** keep ulinastatin at `TIER_3` — unsuitable for outpatient longevity.

```json
{
  "id": "ulinastatin",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Ulinastatine",
  "name_en": "Ulinastatin",
  "subtitle_fr": "Inhibiteur de protéases à sérine IV (UTI) — synthèse pour discussion médicale uniquement",
  "subtitle_en": "IV serine protease inhibitor (UTI) — doctor-discussion summary only",
  "verdict_fr": "Niveau 3 — Preuves aiguës mitigées, aucune étude de longévité chronique (IV uniquement, hors AMM FDA/EMA)",
  "verdict_en": "Tier 3 — Mixed acute evidence, zero chronic longevity trials (IV-only, non-FDA/EMA)",
  "profile_fr": "Glycoprotéine inhibitrice de protéases à sérine de type Kunitz (trypsine, élastase neutrophile, chymotrypsine, plasmine), dérivée de l'urine humaine (ou recombinante) et apparentée à la bikunine. En recherche translationnelle, elle est étudiée pour atténuer les tempêtes cytokiniques (IL-6, TNF-α, CRP), préserver l'endothélium et limiter la neuro-inflammation périopératoire. Ce profil ne constitue qu'une synthèse documentaire destinée à la discussion médicale : aucune autorisation FDA ou EMA, aucune donnée chez l'adulte sain en prévention du vieillissement, et aucune applicabilité en automédication ou longévité ambulatoire.",
  "profile_en": "Kunitz-type serine protease inhibitor glycoprotein (inhibiting trypsin, neutrophil elastase, chymotrypsin, and plasmin), purified from human urine (or recombinant) and related to bikunin. In translational research, it is investigated for blunting acute cytokine surges (IL-6, TNF-α, CRP), protecting vascular endothelium, and attenuating perioperative neuroinflammation. This entry is strictly a doctor-discussion summary: no FDA or EMA marketing authorization exists, there are zero chronic aging or healthspan trials in healthy adults, and it is unsuitable for self-medication or routine outpatient longevity strategies.",
  "dose_form_fr": "Administration exclusivement intraveineuse (IV) en milieu hospitalier ; aucune biodisponibilité orale. Schémas observés strictement dans les essais cliniques aigus (à titre informatif, jamais de posologie personnelle) : 200 000 UI IV toutes les 12 h pendant 5 jours dans l'essai pilote indien du sepsis (Karnad 2014) ; 400 000 UI IV toutes les 8 h jusqu'à 10 jours dans l'essai ADJUST (sepsis, 2026) ; perfusions uniques de 2 h de 3×10⁵ à 80×10⁵ U en phase I chez des volontaires sains (Chen 2017). Aucun protocole chronique de longévité n'a été établi ni validé.",
  "dose_form_en": "Strictly hospital-based intravenous (IV) infusion; no oral bioavailability. Observed inpatient clinical-trial regimens (descriptive only, never personal dosing guidance): 200,000 IU IV every 12 h for 5 days in the Indian severe-sepsis pilot RCT (Karnad 2014); 400,000 IU IV every 8 h for up to 10 days in the ADJUST sepsis RCT (2026); and single 2-hour IV ascending doses of 3×10⁵ to 80×10⁵ U in healthy volunteers (Chen 2017). No chronic longevity or outpatient preventive regimen has been established or validated.",
  "safety_fr": "Contre-indication absolue : antécédent d'hypersensibilité ou d'anaphylaxie à l'ulinastatine (risque allergique rare mais grave lié à la nature glycoprotéique d'origine humaine). Effets indésirables rapportés : vertiges, douleur ou phlébite au point d'injection, éruption cutanée, troubles digestifs, leucopénie ou thrombocytopénie transitoires. Dans l'essai ADJUST (2026), les événements indésirables étaient significativement plus fréquents sous ulinastatine (56,8 % vs 42,7 %, p = 0,009). Interactions périopératoires signalées avec les curares non dépolarisants. Suivi biologique en essai/hôpital : NFS (leucocytes, plaquettes), créatinine/DFGe, ASAT/ALAT, électrolytes (K+) et surveillance allergique ; les lipides et l'HbA1c ne sont pas des marqueurs de toxicité spécifiques.",
  "safety_en": "Absolute contraindication: prior hypersensitivity or anaphylaxis to ulinastatin (rare but serious allergic risk inherent to a human-derived glycoprotein). Reported adverse events include dizziness, injection-site pain or phlebitis, rash, GI upset, and transient leukopenia or thrombocytopenia. In the 2026 ADJUST sepsis RCT, adverse events were significantly higher with ulinastatin (56.8% vs 42.7%, p = 0.009). Perioperative interactions with non-depolarizing neuromuscular blockers are reported. Trial/inpatient lab monitoring focuses on CBC (WBC, platelets), eGFR/creatinine, AST/ALT, electrolytes (K+), and infusion hypersensitivity; lipids and HbA1c are not primary short-term toxicity markers.",
  "human_evidence_fr": "Aucune étude humaine chronique de longévité ou de fragilité. Les données se limitent au milieu hospitalier aigu et divergent. Sepsis : une méta-analyse de 2019 (13 ECR + 2 études, n=1 358) rapportait moins de décès (OR 0,48 ; IC 95 % 0,35–0,66), et l'essai pilote indien (n=114) était nul en ITT (p=0,11) mais positif en mITT (p=0,045). Or l'essai double aveugle ADJUST (2026, n=335 ITT) infirme tout gain de survie à 28 j (23,6 % vs 22,9 % ; HR 1,03 ; p=0,90) avec plus d'effets indésirables. Pancréatite aiguë sévère : baisse des complications (SDRA, IRA, MODS) ou de mortalité (IC 95 % RR 0,20–0,65), forte hétérogénéité. Chirurgie du sujet âgé : moins de POCD précoce (10 ECR, RR 0,29) et en chirurgie valvulaire (24/150 vs 42/150, p<0,05).",
  "human_evidence_en": "Zero chronic human trials targeting longevity, frailty, or healthspan. Human evidence is restricted to acute inpatient settings with striking divergence. In sepsis, a 2019 regional meta-analysis (13 RCTs + 2 prospective studies, n = 1,358) reported lower mortality (OR 0.48, 95% CI 0.35–0.66), and a 2014 Indian pilot RCT showed null ITT 28-day mortality (p = 0.11) despite a mITT signal (p = 0.045). Crucially, the 2026 multicenter double-blind ADJUST trial (n = 335 ITT) found NO 28-day mortality reduction (23.6% vs 22.9%; HR 1.03, p = 0.90) alongside higher adverse events. In severe acute pancreatitis, pooled meta-analyses show lower ARDS/AKI/MODS complications and mortality (95% CI RR 0.20–0.65) with high heterogeneity. In elderly surgery, early POCD dropped in a 10-RCT meta-analysis (RR 0.29) and a 300-patient cardiac-valve RCT (24/150 vs 42/150, p < 0.05).",
  "pk_liver_fr": "Pharmacocinétique défavorable à un usage chronique : après perfusion IV chez le volontaire sain, l'ulinastatine présente une phase de distribution rapide et une demi-vie d'élimination terminale courte d'environ 30 à 40 minutes, imposant des perfusions répétées ou continues en aigu. L'élimination est majoritairement rénale par filtration glomérulaire (environ 24 % de la dose retrouvée inchangée dans les urines dans les 6 heures), avec une clairance secondaire non rénale et hépatique. Une insuffisance rénale peut donc ralentir l'élimination et prolonger l'exposition ; un suivi du DFGe et du bilan hépatique (ASAT/ALAT) s'impose en contexte clinique.",
  "pk_liver_en": "Pharmacokinetics are poorly suited for chronic use: after IV administration in healthy adults, ulinastatin displays rapid distribution and a short terminal elimination half-life of roughly 30 to 40 minutes, requiring repeated or continuous infusions in acute care. Clearance is predominantly renal via glomerular filtration (roughly 24% recovered unchanged in urine within 6 hours), complemented by minor non-renal and hepatic pathways. Renal impairment can prolong systemic exposure, making eGFR and hepatic panel (AST/ALT) monitoring prudent in clinical research or inpatient settings.",
  "pmids": [
    "42994751",
    "24737258",
    "31849646",
    "40890662",
    "36289288",
    "34248475",
    "42875195",
    "28493932"
  ],
  "refs": [
    {
      "label": "ADJUST Sepsis RCT — Chest 2026 (PMID 42994751)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42994751/"
    },
    {
      "label": "Karnad et al. Severe Sepsis RCT — ICM 2014 (PMID 24737258)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24737258/"
    },
    {
      "label": "Wang et al. Sepsis Meta-Analysis — Front Pharmacol 2019",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31849646/"
    },
    {
      "label": "Bandyopadhyay et al. SAP Meta-Analysis — BMC Gastroenterol 2025",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40890662/"
    },
    {
      "label": "Duan et al. Elderly POCD Meta-Analysis — Front Neurosci 2021",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34248475/"
    },
    {
      "label": "Chen et al. Healthy Volunteer Safety — PLoS One 2017",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28493932/"
    }
  ]
}
```