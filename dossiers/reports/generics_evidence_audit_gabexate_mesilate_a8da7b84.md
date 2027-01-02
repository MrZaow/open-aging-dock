<!-- task_key=generics_evidence_audit:gabexate_mesilate | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Clinical Evidence Audit: Gabexate Mesilate

**Verdict:** `TIER_4` (Rejected for longevity translation) | **Category:** `inflammation` | **Rx:** `true`

> **Doctor-discussion summary ONLY.** Not medical advice, personal dosing, or self-medication guidance.

## 1. Identity & Regulatory Status
Gabexate mesilate (FOY; CID 6604561; `C17H27N3O7S`, MW 417.5) is a synthetic serine protease inhibitor (`CHEMBL87563`, `max_phase: 3.0`, `oral: False`). Used inpatient in Japan (DIC, pancreatitis; PMID 31461700) and Italy (70.8%, 831/1,173 AP cases; PMID 17602904, 12795778). **No US FDA label** (openFDA 404). Any aging or outpatient use is off-label and unlicensed.

## 2. Preclinical Longevity Rationale
Rationale rests solely on rodent autodigestion work: aged (18–24 mo) vs young (4–6 mo) rats had 3.3-, 4.6-, and 6.8-fold higher extra-intestinal trypsin-, elastase-, and chymotrypsin-like activity (*Front Aging* 2026; PMID 43249692); 1-week oral gabexate (~19.6 mg/kg/d) cut trypsin-like activity 48%. Rat shock models showed hemodynamic benefit (PMID 36398214, 37349360). **Zero human aging or longevity RCTs exist.**

## 3. Landmark Human Trials & Meta-Analyses
All human evidence covers **short-term inpatient acute care**:

- **AP RCT (PMID 8462805, *Gastroenterology* 1993):** Double-blind multicenter trial (n=223, 29 hospitals; 4 g/d IV × 7 d vs placebo). Null for 90-day mortality and complications.
- **AP Meta-Analyses:** Messori 1995 (5 RCTs; PMID 7720462): no 90-d mortality gain (P=0.27); fewer complications (OR 0.69, 95% CI 0.54–0.89) and surgeries (OR 0.61, 0.41–0.89), clinically small/high-cost. 2003 update (PMID 12795778): null survival (OR 0.70, 0.45–1.09). One small severe-AP RCT (n=52; 100 mg/h IV × 7 d; PMID 11020900) reported lower mortality, contradicting larger trials.
- **Older Adults AP Cohort (PMID 42952646, 2026):** Retrospective (n=220, ≥60 yr; octreotide ± gabexate). Modestly shorter pain (−0.95 d), enzyme recovery (−1.28 d), stay (−1.62 d), and SIRS (adj OR 0.61); **no mortality, organ-dysfunction, or readmission difference**.
- **Post-ERCP Pancreatitis (PEP):** Cavallini 1996 (n=418; 1 g IV/13 h starting 30–90 min pre-ERCP; PMID 8786777) cut PEP (2% vs 8%; P=0.03); Masci 2003 (n=434; PMID 14572565) showed no difference between 500 mg/6.5 h (2.2%) and 1 g/13 h (1.4%). Meta-analyses conflict: 2008 (7 RCTs, n=2,883; PMID 24692807) **null** (OR 0.65, 0.36–1.18; P=0.16) vs 2021 (13 RCTs, n=3,718; PMID 33183879; Peto OR 0.66, 0.49–0.89; RR 0.45 if >30 min pre-ERCP). A 2026 umbrella review (47 meta-analyses, n=137,391; PMID 42972564) did **not** place gabexate in Class I–III suggestive drugs.
- **DIC & Liver:** Japanese hematologic-DIC cohort (n=188; PMID 31461700): lower day-7 resolution vs danaparoid (42.6% vs 61.5%; P=0.031). Phase 3 liver-resection trial `NCT02710266` was **terminated**.

## 4. Observed Trial Regimens (NOT Personal Dosing)
Inpatient RCTs infused 500 mg IV/6.5 h or 1 g IV/12.5–13.5 h (PEP), 100 mg/h IV × 7 d, or 4 g/d IV × 7 d (AP). No chronic/oral human regimen exists.

## 5. Pharmacokinetics & Gaps
HPLC plasma half-life is **55 seconds**; whole-blood ACT rises at ≥10 µg/mL (PMID 6415853), requiring continuous IV infusion. Systemic oral human PK is unvalidated (`oral: False`). Specific human hepatic/renal clearance and organ-impairment adjustments were **not confirmed in retrieved PubMed summaries**. Rat hepatocytes show major pH shifts at 1–4 mM (PMID 25280027).

## 6. Safety, Contraindications & Lab Monitoring
- **Fatal anaphylaxis:** 6 fatal IV-drip cases, all onset **within 5 min** (PMID 12837044); keep venous access ≥30 min.
- **Vascular necrosis:** Dose-dependent endothelial injury (0.5–5.0 mM in vitro; PMID 18319564, 18587221) and extravasation (PMID 18181773).
- **Hyperkalemia & bleeding:** Reported K+ rise during continuous infusion (4.53→5.08 mEq/L in 1 h pre-transfusion; PMID 20169971) and ACT prolongation (PMID 6415853).
- **Contraindications:** Hypersensitivity, no resuscitation access, outpatient chronic use. Cautions: renal/hepatic impairment, hyperkalemia, bleeding, pregnancy/lactation.
- **Inpatient labs:** K+/ECG, coagulation (ACT, PT/INR, aPTT, fibrinogen), CBC/platelets, amylase/lipase, LFTs, creatinine/eGFR, 5–30 min allergy checks, IV-site inspection.

## 7. Primary Verified PMIDs
43249692, 33183879, 8786777, 8462805, 7720462, 24692807, 6415853, 12837044.

```json
{
  "id": "gabexate_mesilate",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Mésilate de gabexate",
  "name_en": "Gabexate Mesilate",
  "subtitle_fr": "Inhibiteur synthétique IV de sérine protéases (demi-vie 55 s) — aucun essai humain de longévité",
  "subtitle_en": "IV-only synthetic serine protease inhibitor (55 s half-life) — zero human longevity trials",
  "verdict_fr": "TIER 4 — Rejeté pour la longévité : médicament hospitalier IV à demi-vie ultra-courte, sans bénéfice humain de survie démontré et exposé à des anaphylaxies fatales.",
  "verdict_en": "TIER 4 — Rejected for longevity: IV-only inpatient drug with ultra-short half-life, no demonstrated survival benefit, and fatal anaphylaxis risk.",
  "profile_fr": "Inhibiteur synthétique de sérine protéases de bas poids moléculaire (FOY ; PubChem CID 6604561 ; MW 417,5 g/mol), ciblant des protéases digestives et plasmatiques (trypsine, chymotrypsine, élastase, coagulation). Utilisé en milieu hospitalier au Japon (CIVD, pancréatite aiguë) et en Italie, mais absent d'openFDA (non homologué par la FDA américaine). Résumé destiné uniquement à la discussion médicale : aucun usage chronique ou préventif contre le vieillissement n'est autorisé. L'intérêt géroscience repose uniquement sur une étude chez le rat âgé (PMID 43249692, 2026) explorant l'hypothèse de l'autodigestion par fuite de protéases pancréatiques hors de l'intestin.",
  "profile_en": "Synthetic low-molecular-weight serine protease inhibitor (FOY; PubChem CID 6604561; MW 417.5 g/mol) targeting digestive and plasma proteases (trypsin, chymotrypsin, elastase, coagulation). Used strictly inpatient in Japan (DIC, acute pancreatitis) and Italy, with no US FDA label (openFDA 404). Doctor-discussion summary ONLY: no chronic or anti-aging indication is licensed. Longevity interest rests solely on a 2026 aged-rat study (PMID 43249692) testing the autodigestion hypothesis of extra-intestinal pancreatic protease leakage.",
  "dose_form_fr": "Aucune posologie personnelle ni recommandation d'automédication. Forme clinique : perfusion intraveineuse continue exclusivement hospitalière (aucune formulation orale commercialisée ; ChEMBL oral: False). Schémas observés dans les essais hospitaliers publiés uniquement à titre descriptif : 500 mg IV sur 6,5 h ou 1 g IV sur 12,5 à 13,5 h (débutés 30 à 90 min avant CPRE pour prophylaxie ; PMID 8786777, 14572565), 100 mg/h IV pendant 7 jours (PMID 11020900) ou 4 g/jour IV pendant 7 jours dans la pancréatite aiguë modérée à sévère (PMID 8462805). Aucun schéma oral ou chronique humain de longévité n'a été évalué.",
  "dose_form_en": "No personal dosing advice or self-medication guidance. Clinical form: inpatient-only continuous IV infusion (no licensed oral formulation; ChEMBL oral: False). Observed inpatient trial regimens (descriptive only): 500 mg IV over 6.5 h or 1 g IV over 12.5–13.5 h starting 30–90 min pre-ERCP (PMID 8786777, 14572565), 100 mg/h IV for 7 days (PMID 11020900), or 4 g/day IV for 7 days in moderate-to-severe acute pancreatitis (PMID 8462805). No human chronic or oral longevity regimen exists or has been validated.",
  "safety_fr": "Risques majeurs incompatibles avec un usage chronique ambulatoire : anaphylaxie rare mais fatale (6 décès rapportés, tous survenus dans les 5 premières minutes de perfusion IV ; maintien d'un abord veineux ≥30 min recommandé ; PMID 12837044), lésions endothéliales nécrotiques/phlébites et extravasation (PMID 18319564, 18181773), hyperkaliémie rapportée sous perfusion continue à haut risque (PMID 20169971) et prolongation du temps de coagulation activé (ACT) dès 10 µg/mL (PMID 6415853). Contre-indications/précautions : hypersensibilité antérieure, absence de réanimation immédiate, insuffisance rénale/hépatique non évaluée, hyperkaliémie, risque hémorragique, grossesse/allaitement. Surveillance hospitalière : K+/ECG, NFS/plaquettes, coagulation, amylase/lipase, bilan hépatique, créatinine/DFGe, site IV.",
  "safety_en": "Major risks preclude chronic outpatient use: rare but fatal anaphylaxis (6 reported deaths, all within 5 minutes of IV drip start; venous access ≥30 min advised; PMID 12837044), necrotic endothelial membrane injury/phlebitis and extravasation (PMID 18319564, 18181773), reported hyperkalemia during continuous infusion in high-risk surgery (PMID 20169971), and ACT prolongation at ≥10 µg/mL (PMID 6415853). Contraindications/cautions: prior hypersensitivity, lack of resuscitation access, unstudied renal/hepatic impairment, hyperkalemia, bleeding risk, pregnancy/lactation. Inpatient labs: K+/ECG, CBC/platelets, coagulation, amylase/lipase, LFTs, creatinine/eGFR, IV-site checks.",
  "human_evidence_fr": "Zéro essai clinique humain sur le vieillissement, la longévité ou la santé métabolique chronique. Chez le rat âgé (18–24 mois), 1 semaine de gabexate oral (~19,6 mg/kg/j) a réduit de 48 % l'activité trypsine-like extra-intestinale (PMID 43249692) — résultat strictement préclinique. En soins aigus humains : l'ECR multicentrique allemand (n=223, 4 g/j IV × 7 j ; PMID 8462805) est négatif sur la mortalité et les complications ; la méta-analyse de 1995 (5 ECR ; PMID 7720462) ne montre aucun gain de mortalité à 90 j (P=0,27 ; complications OR 0,69). En post-CPRE, les résultats divergent : positif dans Cavallini 1996 (n=418 ; 2 % vs 8 % ; PMID 8786777) et une méta-analyse 2021 (13 ECR, n=3 718, Peto OR 0,66 ; PMID 33183879), mais nul en 2008 (7 ECR, n=2 883, OR 0,65, IC 95 % 0,36–1,18 ; PMID 24692807).",
  "human_evidence_en": "Zero human trials on aging, longevity, or chronic healthspan. In aged rats (18–24 mo), 1-week oral gabexate (~19.6 mg/kg/d) cut extra-intestinal trypsin-like activity by 48% (PMID 43249692) — strictly preclinical. In human acute care: the German multicenter RCT (n=223, 4 g/d IV × 7 d; PMID 8462805) was null for mortality and complications; the 1995 meta-analysis (5 RCTs; PMID 7720462) found no 90-day mortality benefit (P=0.27; complications OR 0.69). Post-ERCP findings conflict: positive in Cavallini 1996 (n=418; 2% vs 8%; PMID 8786777) and a 2021 meta-analysis (13 RCTs, n=3,718, Peto OR 0.66; PMID 33183879), but null in 2008 (7 RCTs, n=2,883, OR 0.65, 95% CI 0.36–1.18; PMID 24692807).",
  "pk_liver_fr": "Pharmacocinétique humaine incompatible avec une exposition systémique chronique : la demi-vie plasmatique mesurée par HPLC n'est que de 55 secondes, avec modification du temps de coagulation activé (ACT) dès 10 µg/mL (PMID 6415853), imposant une perfusion IV continue en milieu hospitalier. Aucune pharmacocinétique orale systémique humaine n'est validée (les études orales/entérales restent animales et visent la lumière intestinale). Les paramètres précis de clairance hépatique/rénale, d'enzymes métaboliques et d'ajustement posologique en insuffisance d'organe n'ont pas été confirmés dans les résumés PubMed extraits (lacune de données explicite). In vitro, des concentrations de 1 à 4 mM modifient fortement le pH hépatocytaire (PMID 25280027), et un essai de phase 3 en résection hépatique (NCT02710266) a été arrêté.",
  "pk_liver_en": "Human pharmacokinetics preclude chronic systemic outpatient dosing: HPLC-measured plasma half-life is only 55 seconds, with whole-blood activated coagulation time (ACT) affected at ≥10 µg/mL (PMID 6415853), necessitating continuous inpatient IV infusion. Systemic oral human PK is unvalidated (oral/enteral work remains animal-only targeting luminal proteases). Specific human hepatic/renal clearance rates, metabolic enzymes, and organ-impairment adjustment guidelines were not confirmed in retrieved PubMed summaries (explicit evidence gap). In vitro rat hepatocytes show major pH shifts at 1–4 mM (PMID 25280027), and a Phase 3 liver-resection hepatoprotection trial (NCT02710266) was terminated.",
  "pmids": [
    "43249692",
    "33183879",
    "8786777",
    "8462805",
    "7720462",
    "24692807",
    "6415853",
    "12837044"
  ],
  "refs": [
    {
      "label": "Front Aging 2026 — Aged-rat autodigestion (PMID 43249692)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43249692/"
    },
    {
      "label": "J Formos Med Assoc 2021 — Post-ERCP meta-analysis (PMID 33183879)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33183879/"
    },
    {
      "label": "N Engl J Med 1996 — Cavallini post-ERCP RCT (PMID 8786777)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8786777/"
    },
    {
      "label": "Gastroenterology 1993 — German AP RCT (PMID 8462805)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8462805/"
    },
    {
      "label": "Thromb Res 1983 — Plasma half-life 55 s (PMID 6415853)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/6415853/"
    },
    {
      "label": "Int J Clin Pharmacol Res 2002 — Fatal anaphylaxis (PMID 12837044)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12837044/"
    }
  ]
}
```