<!-- task_key=generics_evidence_audit:tranilast | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Clinical Evidence Audit — Tranilast (`tranilast`)

> **Doctor-Discussion Summary Only (`rx: true`)**: Informational synthesis of published clinical evidence for physician review. **Not** personal dosing, prescribing advice, or self-medication instruction.

### 1. Verdict & Regulatory Status — **TIER_3** (`tier: 3`)
- **Tier 3**: Limited/mixed human evidence in narrow fibro-inflammatory niches, **no** human longevity or healthspan RCTs, a **negative landmark Phase III CV trial**, and meaningful hepatic/pharmacogenetic monitoring burdens.
- **Regulatory**: Off-patent Rx approved in Japan since 1982 (Rizaben) for asthma, allergic rhinitis, atopic dermatitis, allergic conjunctivitis, and keloids/hypertrophic scars. **Not approved** for general marketing by the **FDA** or **EMA** (EMA orphan designations only, e.g., post-glaucoma scarring and IPF). Any longevity/NLRP3/antifibrotic use is strictly **off-label / investigational**.

### 2. Landmark Human Clinical Trials & Meta-Analyses
- **PRESTO — Negative Phase III CV RCT (PMID 12208800, *Circulation* 2002)**: Double-blind RCT (**n = 11,484**, post-PCI). Primary 9-mo MACE (death/MI/TVR) was **null**: 15.8% placebo vs 15.5–16.1% (*P* = 0.77–0.81). Angiography (n = 2,018) and IVUS (n = 1,107) showed no MLD or plaque benefit; MI trend at 450 mg BID × 3 mo (1.1% vs 1.8%, *P* = 0.061) was NS. Refuted the smaller Japanese **TREAT** RCT (PMID 10539831; n = 255; restenosis 14.7% at 600 mg/d vs 46.5% placebo).
- **MD Cardiomyopathy / TRPV2 (PMID 39789553, *Orphanet J Rare Dis* 2025; PMID 35578298; pilot PMID 29093384)**: Single-arm open-label study (UMIN000031965 / jRCTs031180038; **n = 18**, BNP > 100 pg/mL). At 28 wk, log(BNP) change was **NS in FAS** (lower only in PPS vs historical beta-blocker data). At 144 wk (n = 15), PBMC TRPV2 stayed suppressed, cardiac indices stabilized, survival was 80.7% (no cardiac deaths), with 1 recurrent diarrhea case. Non-randomized design limits causal inference.
- **Early Diabetic Nephropathy (PMID 16820373, *Nephrol Dial Transplant* 2006)**: Unblinded randomized pilot (**n = 20** on ACEi/ARB, 1 yr). Albuminuria fell 279→191 mg/gCr (*P* = 0.049) and type IV collagen 6.4→4.4 µg/gCr (*P* = 0.02); SCr unchanged. Baseline U-IV imbalance limits certainty.
- **Rosacea RCT (PMID 41424372, *J Dermatolog Treat* 2026; NCT06307223)**: RCT (**n = 45** completed, 12 wk). IGA success: 93.33% combination vs 53.33% tranilast vs 46.67% minocycline (*P* < 0.05); no SAEs.
- **Esophageal Stenosis NMA (PMID 39869370, *Int J Surg* 2025)**: Bayesian NMA (23 studies, **n = 1,271**). Oral tranilast + preemptive EBD lowered post-ER stenosis (OR 0.08, 95% CrI 0.01–0.77), without significantly reducing dilatation sessions.
- **Translation Gap**: Longevity interest rests mainly on preclinical NLRP3 (PMID 41960577), TRPV2 (PMID 40824146), and TGF-β/PDGF (PMID 40323168) models—not human aging RCTs.

### 3. Observed Trial Regimens (Informational Only)
- **Not dosing advice.** Trials studied oral **100 mg TID (300 mg/day)** for 12–144 wk (PMID 39789553, 16820373, 41424372) and **300–450 mg BID (600–900 mg/day)** for 1–3 mo in PRESTO (PMID 12208800), where higher exposure drove hepatobiliary discontinuations.

### 4. PK, Safety, Contraindications & Lab Monitoring
- **PK & UGT1A1**: High protein binding (>90%, albumin). Cleared via **UGT1A1** glucuronidation (hepatic ~2.5× jejunal intrinsic clearance) and O-demethylation to **4-demethyltranilast (N-3)**. Both inhibit bilirubin-UGT (PMID 17220234), causing hyperbilirubinemia in **12%** of Western Phase III patients; ***UGT1A1*28* `(TA)7/(TA)7`** predicted risk (39% vs 7%, *P* = 2×10⁻²²; PMID 14647407).
- **Adverse Signals**: Hepatic lab abnormalities forced discontinuation in **11.4% vs 0.2%** placebo in PRESTO (PMID 12208800). Rare **eosinophilic cystitis** (hematuria, dysuria, eosinophiluria; reversible on stopping; PMID 9503209, 1384294). MD pilot flagged **warfarin potentiation**, worsening renal dysfunction, tachycardia, and PVCs (PMID 29093384). Uricosuric via URAT1/GLUT9/OAT4/OAT10 inhibition (PMID 28357121).
- **Contraindications**: Hypersensitivity; **pregnancy or potential pregnancy**; caution in lactation, severe hepatic/renal impairment, cytopenias, and **warfarin**.
- **Lab Monitoring**: Baseline/serial **LFTs & bilirubin** (*UGT1A1*28* context if elevated), **eGFR/creatinine**, **CBC + eosinophils**, **INR** on warfarin, **uric acid**, and urinalysis if urinary symptoms arise. HbA1c, lipids, and K⁺ per comorbidities (no specific hyperkalemia signal established).

```json
{
  "id": "tranilast",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Tranilast",
  "name_en": "Tranilast",
  "subtitle_fr": "Stabilisateur mastocytaire et antifibrotique (Rx Japon ; non approuvé FDA/EMA)",
  "subtitle_en": "Mast-cell stabilizer & antifibrotic agent (Rx in Japan; not FDA/EMA approved)",
  "verdict_fr": "Tier 3 — Preuves humaines limitées/mixtes (PRESTO négatif) ; discussion médicale uniquement.",
  "verdict_en": "Tier 3 — Limited/mixed human evidence (negative PRESTO); doctor-discussion only.",
  "profile_fr": "Dérivé d'acide anthranilique hors brevet commercialisé au Japon depuis 1982 (Rizaben) dans l'asthme, la rhinite allergique, la dermatite atopique et les cicatrices chéloïdes/hypertrophiques. Non approuvé en usage général par la FDA ni l'EMA (désignations orphelines ciblées uniquement, ex. fibrose pulmonaire idiopathique). Son intérêt géroprotecteur repose surtout sur des données précliniques (inhibition de l'inflammasome NLRP3, du canal TRPV2 et de la voie TGF-bêta/fibrose), sans essai clinique de longévité humaine. Toute utilisation anti-inflammatoire systémique ou antifibrotique en Occident reste hors AMM et nécessite un avis spécialisé.",
  "profile_en": "Off-patent anthranilic acid derivative approved in Japan since 1982 (Rizaben) for asthma, allergic rhinitis, atopic dermatitis, and keloids/hypertrophic scars. Not approved for general marketing by the FDA or EMA (rare orphan designations only, e.g., idiopathic pulmonary fibrosis and post-glaucoma scarring). Longevity interest rests mainly on preclinical NLRP3 inflammasome, TRPV2 channel, and TGF-beta/antifibrotic mechanisms rather than human aging trials. Outside approved Asian indications, any systemic antifibrotic or immunomodulatory use is strictly off-label and investigational.",
  "dose_form_fr": "Aucune recommandation posologique personnelle (résumé Rx pour discussion médicale). Schémas observés dans les essais publiés : forme orale à 100 mg trois fois par jour (300 mg/j) durant 12 semaines dans la rosacée (NCT06307223), 1 an dans la néphropathie diabétique précoce et jusqu'à 144 semaines dans la cardiomyopathie dystrophique. Dans PRESTO (resténose post-PCI), des doses plus élevées de 300 à 450 mg deux fois par jour (600–900 mg/j) pendant 1 à 3 mois ont entraîné 11,4 % d'arrêts pour anomalies hépatiques. Ne jamais initier ni ajuster sans médecin.",
  "dose_form_en": "No personal dosing recommendation (Rx physician-discussion summary only). Observed oral regimens in published trials: 100 mg three times daily (300 mg/day) for 12 weeks in rosacea (NCT06307223), 1 year in early diabetic nephropathy, and up to 144 weeks in muscular dystrophy cardiomyopathy. In PRESTO (post-PCI), higher regimens of 300–450 mg twice daily (600–900 mg/day) for 1–3 months drove an 11.4% discontinuation rate for liver test abnormalities. Do not initiate, compound, or adjust without specialist oversight.",
  "safety_fr": "Contre-indiqué en cas d'hypersensibilité et pendant la grossesse (potentiel risque fœtal) ; prudence en allaitement (passage dans le lait). Risques documentés : anomalies hépatiques (11,4 % vs 0,2 % placebo dans PRESTO), hyperbilirubinémie non conjuguée (12 % en phase III, favorisée par UGT1A1*28/Gilbert), rare cystite à éosinophiles (hématurie, dysurie, réversible à l'arrêt), diarrhées, potentiation de la warfarine, aggravation rénale et arythmies/tachycardie signalées en pilote. Suivi médical proposé : bilan hépatique/bilirubine, DFGe/créatinine, NFS/éosinophiles, INR si AVK, acide urique (effet uricosurique) et signes urinaires.",
  "safety_en": "Contraindicated in hypersensitivity and pregnancy (fetal risk concern); caution in lactation (excreted in breast milk). Documented risks: hepatic lab abnormalities (11.4% vs 0.2% placebo in PRESTO), unconjugated hyperbilirubinemia (12% in Phase III; UGT1A1*28/Gilbert susceptibility), rare eosinophilic cystitis (hematuria, irritative voiding; reversible after stopping), diarrhea, warfarin potentiation, worsening renal dysfunction, and tachycardia/PVCs in pilot reports. Physician monitoring: serial LFTs/bilirubin, eGFR/creatinine, CBC with eosinophils, INR on warfarin, uric acid, and urinary symptoms.",
  "human_evidence_fr": "Aucun essai randomisé de longévité ni de survie globale. Essai pivot de phase III négatif : PRESTO (n = 11 484, post-PCI) n'a montré aucun bénéfice à 9 mois sur les MACE (15,8 % placebo vs 15,5–16,1 %, P = 0,77–0,81) ni sur la resténose angiographique/IVUS, infirmant des essais japonais plus petits (TREAT). Signaux ciblés préliminaires : étude multicentrique ouverte à 144 semaines dans la cardiomyopathie dystrophique (n = 18 ; critère principal log[BNP] non significatif en FAS à 28 sem., stabilisation en suivi long), pilote ouvert en néphropathie diabétique précoce (n = 20 ; albuminurie/collagène IV réduits), RCT rosacée (n = 45, 2026 ; association 93,3 % vs 46,7 %) et méta-analyse en réseau sur la sténose œsophagienne post-résection (OR 0,08).",
  "human_evidence_en": "Zero human longevity or healthspan RCTs. Landmark negative Phase III RCT: PRESTO (n = 11,484, post-PCI) showed no benefit on 9-month MACE (15.8% placebo vs 15.5–16.1%, P = 0.77–0.81), angiography, or IVUS plaque volume, refuting smaller positive Japanese trials (TREAT). Exploratory human signals: open-label single-arm muscular dystrophy HF study (n = 18; primary log[BNP] NS in FAS at 28 wk; sustained TRPV2 reduction and stability through 144 wk), early diabetic nephropathy pilot RCT (n = 20; lower albuminuria/type IV collagen), rosacea RCT (n = 45, 2026; 93.3% combo vs 46.7% minocycline), and post-ER esophageal stenosis Bayesian NMA (OR 0.08).",
  "pk_liver_fr": "Absorption orale nécessitant généralement des prises fractionnées (BID–TID dans les essais). Forte liaison aux protéines plasmatiques (>90 %, albumine). Métabolisme hépatique et intestinal majeur par glucuronoconjugaison via UGT1A1 (clairance intrinsèque hépatique ~2,5x supérieure à l'intestin) et O-déméthylation de phase I vers le métabolite 4-déméthyltranilast (N-3). Le tranilast et N-3 inhibent fortement la glucuronidation de la bilirubine par UGT1A1, causant des hyperbilirubinémies surtout chez les porteurs homozygotes UGT1A1*28 (TA7/TA7 : 39 % des cas vs 7 % des témoins, P = 2x10⁻²²). Potentiation clinique de la warfarine rapportée : prudence avec les substrats hépatiques à marge étroite.",
  "pk_liver_en": "Oral drug administered in divided daily schedules (BID–TID in trials) with high plasma protein binding (>90%, mainly albumin). Major clearance occurs via UGT1A1-mediated glucuronidation (hepatic intrinsic clearance ~2.5x jejunal) alongside phase I O-demethylation to 4-demethyltranilast (N-3). Both tranilast and N-3 potently inhibit UGT1A1 bilirubin glucuronidation, driving unconjugated hyperbilirubinemia particularly in UGT1A1*28 (TA)7/(TA)7 carriers (Gilbert syndrome: 39% of cases vs 7% of controls, P = 2x10^-22). Clinically observed warfarin potentiation warrants caution with narrow-therapeutic-index hepatically cleared drugs.",
  "pmids": [
    "12208800",
    "14647407",
    "17220234",
    "39789553",
    "29093384",
    "16820373",
    "41424372",
    "39869370"
  ],
  "refs": [
    {
      "label": "Holmes et al., Circulation 2002 (PRESTO RCT, n=11,484)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12208800/"
    },
    {
      "label": "Danoff et al., Pharmacogenomics J 2004 (UGT1A1*28 & bilirubin)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14647407/"
    },
    {
      "label": "Katoh et al., Drug Metab Dispos 2007 (UGT1A1 metabolism)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17220234/"
    },
    {
      "label": "Matsumura et al., Orphanet J Rare Dis 2025 (MD HF 144-wk)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39789553/"
    },
    {
      "label": "Soma et al., Nephrol Dial Transplant 2006 (Early DN pilot)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16820373/"
    },
    {
      "label": "Rosacea RCT, J Dermatolog Treat 2026 (NCT06307223)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41424372/"
    }
  ]
}
```