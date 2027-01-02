<!-- task_key=generics_evidence_audit:lobenzarit | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Lobenzarit (Lobenzarit Disodium / CCA / Carfenil)

**Verdict: TIER_4 — Insufficient Longevity Evidence & Unfavorable Risk-Benefit Profile**
*Status: Prescription-only legacy drug (`rx: true`), Japanese Pharmacopoeia (JP19; KEGG D01808). NOT FDA-approved (OpenFDA Drugs@FDA: 0 entries); ChEMBL `CHEMBL1986706` (`max_phase = 2.0`, `first_approval = None`). Strictly for physician-patient discussion — NO personal dosing or self-medication advice.*

## 1. Executive Summary
Lobenzarit (disodium 4-chloro-2,2'-iminodibenzoate; CAS `64808-48-6`; PubChem CID `3946`) is an off-patent immunomodulator and antioxidant DMARD developed in Japan in the 1980s for rheumatoid arthritis (RA). Only **85 PubMed publications** exist overall, with **0 hits** for aging, longevity, senescence, lifespan, healthspan, SASP, Alzheimer's, or atherosclerosis, and **no human clinical trials indexed after 1995**. ClinicalTrials.gov lists zero trials testing lobenzarit (its sole keyword match, `NCT03660059`, studies ASP015K).

## 2. Human Clinical Trials & Observed Regimens
*(Historical trial protocols cited for literature review only — NOT prescribing instructions.)*
- **RA Double-Blind RCT — Shiokawa et al., 1984 (PMID: 6392550, *J Rheumatol*)**: Multicenter 16-week trial comparing oral lobenzarit **240 mg/day** (80 mg TID, n=115) vs placebo (n=115) on basal indomethacin 75 mg/day. Improved swollen joint count and Lansbury index at Weeks 12 and 16; effectiveness 63% vs 43%. **Side effects: 38% vs 22%** (mainly GI upset).
- **RA Active-Comparator RCT — Nishioka et al., 1991 (PMID: 1683016, *Ryumachi*)**: Multicenter double-blind comparison of enteric-coated salazosulfapyridine (PJ-306) vs lobenzarit disodium (no English abstract).
- **RA 4-Year Combination Study — Minami et al., 1995 (PMID: 8594657, *Ryumachi*)**: Adding CCA to sodium aurothiomalate or D-penicillamine (n=79 vs 78) showed no overall Lansbury index advantage, though swollen joints improved from month 3. Five GI disorders and 3 renal dysfunctions occurred (authors deemed renal events unlikely CCA-related).
- **RA Retention Cohort — Murayama et al., 1992 (PMID: 1604414, *Ryumachi*)**: Compared pulse methotrexate (n=51) with legacy DMARDs including CCA (n=55); 24-month MTX retention (70.1%) exceeded CCA, bucillamine, sulfasalazine, and auranofin.
- **SLE Open Trial — Hirohata et al., 1994 (PMID: 8070158, *Clin Exp Rheumatol*)**: Fifteen SLE patients on unchanged prednisolone received CCA titration (40 mg BID × 2 wk → 80 mg BID × 4 wk → 80 mg TID/BID to 12 mo). Fourteen completed; WBC and CD4/CD8 rose, anti-DNA fell. Five had adverse events (mild liver dysfunction, GI upset, dizziness; 1 withdrawal). Uncontrolled.
- **Negative Psoriasis Trial — Takematsu et al., 1989 (PMID: 2792493, *Dermatologica*)**: 12-week oral treatment showed no remarkable improvement in psoriatic lesions.

## 3. Pharmacology, PK & Hepatic Profile
Unlike NSAIDs, lobenzarit spares prostaglandin and leukotriene synthesis; it modulates B/T-cell function, reduces endothelial HLA-DR/T-cell adhesion, and scavenges ROS (PMID: 9161931). A 2026 mouse DSS-colitis study reported lower TLR4 (-51.6%) and MAPK (-56.9%) signaling with improved mitochondrial markers (PMID: 42356543), though purely preclinical. **Human PK data are scarce** in PubMed: in beagle dogs (PMID: 1871051), elimination was biexponential with a terminal half-life of **5.8–10.7 hr** (non-human data). In rat microsomes/cytosol (PMID: 8748682), it did not inhibit CYP1A1/1A2, CYP2B1/2B2, CYP2E1, or GST. Rodent hepatoprotection against paracetamol/allyl alcohol (PMID: 8748682, 21781770) contrasts with mild human liver dysfunction reported in SLE (PMID: 8070158).

## 4. Safety, Contraindications & Lab Monitoring
- **Reversible Nephrogenic Diabetes Insipidus (NDI)**: Japanese reports (PMID: 8680099, 1411795) describe polyuria (~3 L/d), polydipsia, and impaired urine osmolality (203–209 mOsm/L) unresponsive to vasopressin; resolved ~7 days after stopping lobenzarit.
- **Hyperkalemia / Tubular Injury**: Recurrent hyperkalemic hyperchloremic metabolic acidosis occurred with concurrent NSAIDs (PMID: 1685199).
- **Murine Viral Myocarditis Hazard**: In coxsackievirus B3-infected mice, early lobenzarit (25 mg/kg/d SC) lowered survival (2/11 vs 8/11) and worsened necrosis via pan-T-cell suppression (PMID: 8386064).
- **Contraindications & Precautions**: Unapproved/off-label for longevity. Avoid or use extreme caution in CKD, tubular disease, prior NDI, hyperkalemia, concurrent NSAIDs or K+-retaining drugs, hepatic impairment, active viral infections, and pregnancy/lactation.
- **Monitoring for Physician Discussion**: eGFR/creatinine, electrolytes (`Na+`, `K+`, `Cl−`, bicarbonate), ALT/AST/ALP/bilirubin, CBC with differential, serum/urine osmolality if polyuric, plus baseline cardio-metabolic panels (lipids, HbA1c, hs-CRP).

```json
{
  "id": "lobenzarit",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Lobenzarit (lobenzarit disodique)",
  "name_en": "Lobenzarit (lobenzarit disodium)",
  "subtitle_fr": "Immunomodulateur/DMARD japonais ancien (JP19) — aucune preuve humaine de longévité",
  "subtitle_en": "Legacy Japanese immunomodulator/DMARD (JP19) — no human longevity evidence",
  "verdict_fr": "TIER 4 — Aucune preuve de longévité, non approuvé FDA et toxicité tubulaire rénale",
  "verdict_en": "TIER 4 — No longevity evidence, not FDA-approved, renal tubular toxicity risks",
  "profile_fr": "Le lobenzarit (disodium 4-chloro-2,2'-iminodibenzoate, Carfenil, CCA ; CAS 64808-48-6) est un immunomodulateur et piégeur de radicaux libres développé au Japon dans les années 1980 pour la polyarthrite rhumatoïde (PR), inscrit à la Pharmacopée japonaise (JP19, KEGG D01808). Il n'est pas approuvé par la FDA (OpenFDA : 0 entrée ; ChEMBL max_phase 2.0, sans première approbation globale listée). Contrairement aux AINS, il n'inhibe pas les prostaglandines ni les leucotriènes mais module la maturation lymphocytaire B/T et l'adhésion endothéliale (PMID 9161931). Synthèse réservée au dialogue médical, hors indication anti-âge.",
  "profile_en": "Lobenzarit (disodium 4-chloro-2,2'-iminodibenzoate, Carfenil, CCA; CAS 64808-48-6) is an off-patent immunomodulator and free-radical scavenger developed in Japan in the 1980s for rheumatoid arthritis (RA) and listed in the Japanese Pharmacopoeia (JP19, KEGG D01808). It is NOT FDA-approved (OpenFDA: 0 entries; ChEMBL max_phase 2.0, first_approval: None) and holds no anti-aging or longevity approval. Unlike NSAIDs, it spares prostaglandin/leukotriene synthesis while modulating B/T-cell activity and endothelial adhesion (PMID 9161931). Summary is strictly for physician-patient discussion, never self-medication.",
  "dose_form_fr": "Forme historique : comprimés oraux de lobenzarit disodique (JP19 ; sel C14H8ClNO4·2Na, PM 335,65 g/mol ; acide libre CID 3946). Aucune recommandation posologique personnelle n'est fournie. À titre purement documentaire, les schémas observés dans les essais cliniques historiques étaient : 240 mg/jour (80 mg 3×/j) pendant 16 semaines dans l'essai randomisé PR (PMID 6392550), et titration progressive de 40 mg 2×/j à 80 mg 2–3×/j sur 12 mois dans l'essai ouvert lupus (PMID 8070158). Tout usage éventuel relève exclusivement d'un médecin prescripteur.",
  "dose_form_en": "Historical dosage form: oral lobenzarit disodium tablets (JP19; disodium salt C14H8ClNO4·2Na, MW 335.65 g/mol; free acid CID 3946). NO personal dosing advice is provided. Strictly as observed historical trial regimens: 240 mg/day (80 mg TID) for 16 weeks in the multicenter RA RCT (PMID 6392550), and stepwise escalation from 40 mg BID to 80 mg BID/TID over 12 months in the open SLE study (PMID 8070158). No longevity regimen has been clinically established; any evaluation belongs solely to a licensed physician.",
  "safety_fr": "Profil de tolérance défavorable hors PR encadrée. Effets indésirables fréquents dans l'essai PR (38 % vs 22 % placebo, surtout digestifs ; PMID 6392550). Toxicités rénales tubulaires documentées : diabète insipide néphrogénique réversible avec polyurie (~3 L/j) résolutif environ 7 jours après arrêt (PMID 8680099), et acidose métabolique hyperkaliémique récidivante sous co-administration d'AINS (PMID 1685199). Atteintes hépatiques légères et vertiges signalés (PMID 8070158). Chez la souris infectée (coxsackie B3), mortalité aggravée (2/11 vs 8/11 ; PMID 8386064). Précautions/contre-indications : IRC, risque d'hyperkaliémie, AINS concomitants, hépatopathie, infections virales actives, grossesse/allaitement. Suivi médical à discuter : DFGe/créatinine, Na+/K+/Cl−/bicarbonates, osmolalité urinaire si polyurie, bilan hépatique, NFS, lipides/HbA1c.",
  "safety_en": "Unfavorable risk-benefit profile outside supervised RA care. Overall adverse events reached 38% vs 22% placebo in the 16-week RA RCT (mostly GI upset; PMID 6392550). Distinct renal tubular toxicities include reversible nephrogenic diabetes insipidus (polyuria ~3 L/day, resolving ~7 days after withdrawal; PMID 8680099) and recurrent hyperkalemic hyperchloremic metabolic acidosis with concurrent NSAIDs (PMID 1685199). Mild liver dysfunction and dizziness occurred in SLE (PMID 8070158). Early use worsened murine coxsackievirus B3 myocarditis survival (2/11 vs 8/11; PMID 8386064). Avoid/caution in CKD, tubular disorders, hyperkalemia risk, concurrent NSAIDs, hepatic impairment, active viral infections, and pregnancy/lactation. Labs to discuss: eGFR/creatinine, Na+/K+/Cl−/bicarbonate, urine osmolality if polyuric, ALT/AST/ALP/bilirubin, CBC, plus lipids/HbA1c.",
  "human_evidence_fr": "Aucune étude humaine sur le vieillissement, la longévité, la sénescence ou la durée de vie en bonne santé (0 résultat PubMed sur 85 articles au total ; aucun essai humain indexé après 1995 ; 0 essai lobenzarit sur ClinicalTrials.gov). Preuves limitées à la rhumatologie ancienne : essai randomisé double aveugle PR (n=115 vs 115, 16 sem. sous indométacine ; efficacité 63 % vs 43 % ; PMID 6392550) ; étude double aveugle vs salazosulfapyridine (PMID 1683016) ; étude combinée PR 4 ans (n=79 vs 78) sans gain global sur l'indice de Lansbury mais moins d'articulations gonflées (PMID 8594657) ; essai ouvert lupus (n=15, 14 complets, baisse anti-ADN mais 5 EI ; PMID 8070158). Échec dans le psoriasis (PMID 2792493) et rétention inférieure au méthotrexate (PMID 1604414).",
  "human_evidence_en": "Zero human trials evaluate aging, longevity, senescence, or healthspan (0 PubMed matches among 85 total papers; no human clinical trials indexed after 1995; 0 lobenzarit trials on ClinicalTrials.gov). Legacy evidence is confined to rheumatology: multicenter double-blind RA RCT (n=115 vs 115, 16 weeks on basal indomethacin; clinical effectiveness 63% vs 43%; PMID 6392550); multicenter double-blind comparison vs enteric-coated salazosulfapyridine in RA (PMID 1683016, no English abstract); 4-year RA combination study (n=79 vs 78) showing fewer swollen joints without overall Lansbury index gain (PMID 8594657); open-label SLE trial (n=15, 14 completed, lower anti-DNA but 5 adverse events; PMID 8070158). Negative in psoriasis (PMID 2792493) and outperformed in retention by methotrexate (PMID 1604414).",
  "pk_liver_fr": "Données pharmacocinétiques humaines très lacunaires dans la littérature indexée PubMed (demi-vie humaine, fraction excrétée rénale, liaison protéique et clairance non documentées en anglais). Chez le chien beagle (HPLC, PMID 1871051), l'élimination plasmatique est biexponentielle avec une demi-vie terminale apparente de 5,8 à 10,7 heures (donnée préclinique non extrapolable directement à l'humain). Sur microsomes hépatiques de rat, le lobenzarit n'inhibe pas les CYP1A1/1A2, CYP2B1/2B2, CYP2E1 ni la GST cytosolique (PMID 8748682). Bien que des modèles rongeurs suggèrent un effet antioxydant hépatoprotecteur aigu (paracétamol, alcool allylique ; PMID 8748682, 21781770), des anomalies hépatiques légères ont été observées chez l'humain (PMID 8070158). Surveillance des transaminases et de la fonction rénale indispensable en discussion médicale.",
  "pk_liver_en": "Human pharmacokinetic characterization is largely absent from indexed English PubMed literature (human half-life, renal excretion fraction, protein binding, and phase I/II metabolic pathways are not robustly established). In beagle dogs (HPLC study, PMID 1871051), plasma elimination followed a biexponential decline with an apparent terminal half-life of 5.8–10.7 hours (canine data only, not directly extrapolatable to humans). In rat liver microsomes and cytosol, lobenzarit did not inhibit CYP1A1/1A2, CYP2B1/2B2, CYP2E1, or GST (PMID 8748682). Although rodent models show acute antioxidant hepatoprotection against paracetamol and allyl alcohol (PMID 8748682, 21781770), mild liver dysfunction occurred in human SLE treatment (PMID 8070158). Discuss hepatic panel and renal function monitoring with a physician.",
  "pmids": [
    "6392550",
    "1683016",
    "8070158",
    "8594657",
    "9161931",
    "8680099",
    "1685199",
    "8386064"
  ],
  "refs": [
    {
      "label": "Shiokawa et al. 1984 — RA Double-Blind RCT (PMID 6392550)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/6392550/"
    },
    {
      "label": "Hirohata et al. 1994 — SLE Open Trial (PMID 8070158)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8070158/"
    },
    {
      "label": "González et al. 1997 — Pharmacology Review (PMID 9161931)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9161931/"
    },
    {
      "label": "Sakane et al. 1996 — Nephrogenic Diabetes Insipidus (PMID 8680099)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8680099/"
    },
    {
      "label": "PubChem CID 3946 — Lobenzarit",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Lobenzarit"
    },
    {
      "label": "KEGG Drug D01808 — Lobenzarit sodium (JP19)",
      "url": "https://www.kegg.jp/entry/D01808"
    }
  ]
}
```