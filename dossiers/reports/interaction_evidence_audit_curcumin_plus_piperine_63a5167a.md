<!-- task_key=interaction_evidence_audit:curcumin_plus_piperine | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Curcumin + Piperine

**Classification:** `CAUTION` | **Severity:** 2 / 4 (Moderate)

### 1. Pharmacokinetic & Metabolic Mechanism
Curcumin suffers from very low oral bioavailability due to rapid hepatic and intestinal glucuronidation and first-pass metabolism. Piperine, the principal alkaloid of black pepper (*Piper nigrum*), is routinely co-formulated as a bioenhancer because it inhibits hepatic and intestinal glucuronidation (Shoba et al., 1998; PMID 9619120). Crucially, however, piperine is **not** a selective curcumin enhancer: in human liver microsomes and Caco-2 monolayers, it inhibits human P-glycoprotein (P-gp; digoxin IC50 15.5 µM, cyclosporine A IC50 74.1 µM) and CYP3A4-mediated verapamil metabolism (mixed inhibition, Ki 36–77 µM; Bhardwaj et al., 2002; PMID 12130727). A 2026 perspective reviewing 22 human pharmacokinetic studies (Kaneko, 2026; PMID 42964084) highlights that piperine also inhibits CYP2C9 and acts primarily by impairing drug-metabolizing and efflux barriers rather than selectively improving nutrient uptake.

### 2. Human Clinical Evidence (Efficacy & Replication)
- **Bioavailability trial:** In healthy volunteers given 2 g curcumin alone, serum levels were undetectable or very low; adding 20 mg piperine raised concentrations from 0.25 to 1 h post-dose and increased bioavailability by 2000% without acute adverse effects (Shoba et al., 1998; PMID 9619120).
- **Independent replication caveat:** Kaneko (2026; PMID 42964084) noted that enhancement claims derive largely from manufacturer-affiliated studies; trials without piperine-manufacturer involvement have **not** confirmed enhanced curcumin exposure at typical supplement doses.
- **Cardiometabolic & inflammatory RCT meta-analyses:** In metabolic syndrome, curcumin plus piperine significantly reduced total cholesterol and LDL-C, without significantly altering triglycerides (Hosseini et al., 2023; PMID 36649934). Across 13 RCTs, co-administration increased SOD and GSH while lowering MDA, TNF-α, and IL-6 (Hosseini et al., 2025; PMID 38561618). Conversely, a meta-analysis of 3 RCTs in prediabetes and type 2 diabetes found non-significant numerical reductions in FPG (MD -7.61, 95% CI [-15.26, 0.03], p = 0.05), HOMA-IR (p = 0.09), and BMI (p = 0.07) (Widjanarko et al., 2024; PMID 38863920).

### 3. Safety Profile: Hepatotoxicity (DILI) & Rx Interactions
- **Idiosyncratic liver injury:** The US Drug-Induced Liver Injury Network (DILIN) documented 10 adjudicated cases of turmeric-associated liver injury (2011–2022; 9 hepatocellular, 1 mixed; latency 1–4 months; 5 hospitalized; 1 death from acute liver failure). Of 7 chemically analyzed products, 3 contained piperine, and 7 of 10 patients carried HLA-B*35:01 (allele frequency 0.450 vs. 0.056–0.069 in controls; Halegoua-DeMarzio et al., 2023; PMID 36252717). Recent case reports continue to link concentrated turmeric plus piperine products (including wellness shots) to clinically significant acute DILI (Shrestha et al., 2025; PMID 39995754).
- **Prescription drug interactions:** Because piperine inhibits CYP3A4, CYP2C9, and P-gp (Bhardwaj et al., 2002; Kaneko, 2026), prescription interaction studies repeatedly show altered systemic exposure to co-administered medications, including drugs with a narrow therapeutic index.

### 4. Clinical Guidance & Medical Framing
Curcumin plus piperine represents an intentional pharmacokinetic pairing rather than a benign wellness stack. In healthy adults, mild gastrointestinal tolerance does not eliminate rare idiosyncratic hepatotoxicity risk, and the metabolic rationale at typical low supplement doses remains contested. **For anyone taking prescription medications** (especially CYP3A4, CYP2C9, or P-gp substrates and narrow-therapeutic-index drugs) or with liver/biliary history, any decision to use, avoid, or stop this combination belongs strictly to a **physician or pharmacist**—never self-adjust doses. Promptly evaluate unexplained fatigue, dark urine, pruritus, or jaundice with a clinician.

### 5. Verdict Rationale
Rated **CAUTION (Severity 2/4)** rather than unconditional SYNERGY: while single-dose human PK enhancement and biomarker RCT improvements exist, independent replication at supplement doses is lacking, non-selective CYP/P-gp inhibition threatens polypharmacy safety, and severe idiosyncratic DILI cases warrant conservative clinical framing.

```json
{
  "id": "curcumin_plus_piperine",
  "pair_a": "Curcumin",
  "pair_b": "Piperine",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Curcumine + Pipérine",
  "name_en": "Curcumin + Piperine",
  "subtitle_fr": "Bio-activateur PK à double tranchant : exposition accrue mais inhibition CYP/P-gp et risque hépatique rare (DILI)",
  "subtitle_en": "Double-edged PK enhancer: boosted curcumin exposure vs. CYP/P-gp inhibition and rare DILI risk",
  "verdict_fr": "Prudence modérée (niveau 2/4). L'association curcumine + pipérine vise une synergie pharmacocinétique (hausse de 2000 % en dose unique en 1998) et présente des signaux favorables sur les lipides et l'inflammation. Toutefois, la réplication indépendante aux doses usuelles reste absente, la pipérine inhibe CYP3A4, CYP2C9 et la P-gp (interactions médicamenteuses), et des cas rares mais sévères d'atteinte hépatique (DILI, liés à HLA-B*35:01) sont documentés. Tout usage avec traitement prescrit doit être discuté avec un médecin ou un pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4). Curcumin plus piperine targets pharmacokinetic enhancement (a classic 2000% single-dose bioavailability increase in 1998) and shows favorable biomarker signals for lipids and inflammation. However, independent confirmation at typical supplement doses is lacking, piperine inhibits CYP3A4, CYP2C9, and P-gp (risking altered prescription drug exposure), and rare but potentially severe idiosyncratic liver injury (DILI, linked to HLA-B*35:01) is documented. Discuss any use alongside medications with a physician or pharmacist.",
  "mechanism_fr": "La curcumine subit une glucuronoconjugaison intestinale et hépatique rapide qui limite fortement sa biodisponibilité orale. La pipérine (poivre noir) inhibe cette glucuronidation, prolongeant son exposition systémique. Mais cet effet n'est pas sélectif : sur microsomes hépatiques humains et cellules Caco-2, la pipérine inhibe la P-glycoprotéine (CI50 15,5 µM pour la digoxine ; 74,1 µM pour la ciclosporine A) et le CYP3A4 (inhibition mixte, Ki 36–77 µM), ainsi que le CYP2C9 selon la revue 2026. Ce frein métabolique de premier passage peut aussi élever la concentration d'autres médicaments ou exposer le foie à des métabolites réactifs.",
  "mechanism_en": "Curcumin undergoes rapid intestinal and hepatic glucuronidation, sharply limiting oral bioavailability. Piperine (from black pepper) inhibits this glucuronidation pathway, raising systemic exposure. However, inhibition is non-selective: in human liver microsomes and Caco-2 cells, piperine inhibits P-glycoprotein (IC50 15.5 µM for digoxin; 74.1 µM for cyclosporine A) and CYP3A4 (mixed inhibition, Ki 36–77 µM), and also inhibits CYP2C9 per a 2026 review. Suppressing first-pass clearance can inadvertently elevate co-administered prescription drug levels and alter hepatic exposure.",
  "clinical_evidence_fr": "Chez des volontaires sains (Shoba 1998), 20 mg de pipérine ajoutés à 2 g de curcumine ont accru la biodisponibilité de 2000 %. En 2026, une perspective analysant 22 études PK humaines note toutefois que les essais indépendants du fabricant ne confirment pas ce gain aux doses courantes. Des méta-analyses d'ECR rapportent une baisse du cholestérol total et du LDL-C (sans effet sur les triglycérides) et une amélioration de marqueurs inflammatoires/oxydatifs (13 ECR : SOD, GSH, MDA, TNF-α, IL-6), tandis que 3 ECR glycémiques restent non significatifs (p = 0,05–0,09). Côté sécurité, la série DILIN (10 cas ; 5 hospitalisations, 1 décès) retrouve de la pipérine dans 3/7 produits testés et l'allèle HLA-B*35:01 chez 7/10 patients, complétée par des cas récents (2025).",
  "clinical_evidence_en": "In healthy volunteers (Shoba 1998), adding 20 mg piperine to 2 g curcumin raised bioavailability by 2000%. However, a 2026 perspective reviewing 22 human PK studies found that trials without piperine-manufacturer involvement have not confirmed enhanced absorption at typical supplement doses. RCT meta-analyses report lower total cholesterol and LDL-C (unchanged triglycerides) and improved oxidative/inflammatory markers (13 RCTs: SOD, GSH, MDA, TNF-α, IL-6), whereas 3 glycemic RCTs showed non-significant trends (p = 0.05–0.09). On safety, the DILIN series (10 cases; 5 hospitalized, 1 fatal liver failure) detected piperine in 3/7 tested products and HLA-B*35:01 in 7/10 patients, echoed by 2025 case reports.",
  "guidance_fr": "Ne considérez pas l'ajout de pipérine comme un bonus anodin. En l'absence d'avis médical, ne débutez ni n'ajustez de dose, particulièrement si vous prenez un médicament sur ordonnance : toute association avec des substrats du CYP3A4, du CYP2C9 ou de la P-gp (notamment à marge thérapeutique étroite) relève strictement d'une discussion avec un médecin ou un pharmacien. La vigilance s'impose aussi en cas d'antécédents hépatiques ou biliaires ou de cumul de compléments contenant déjà de l'extrait de poivre noir. En cas de fatigue inhabituelle, urines foncées, démangeaisons ou ictère, arrêtez le produit et consultez rapidement un médecin.",
  "guidance_en": "Do not treat piperine as a harmless absorption booster. Do not initiate or adjust doses on your own, particularly alongside any prescription therapy: co-use with CYP3A4, CYP2C9, or P-gp substrates (especially narrow-therapeutic-index drugs) requires strict physician or pharmacist discussion before use. Extra caution is warranted with prior liver or biliary disease or inadvertent stacking of multiple supplements containing black pepper extract. Seek prompt medical evaluation and discontinue the supplement if unexplained fatigue, dark urine, itching, or jaundice develops.",
  "pmids": [
    "9619120",
    "12130727",
    "36252717",
    "36649934",
    "38561618",
    "38863920",
    "39995754",
    "42964084"
  ],
  "refs": [
    {
      "label": "Shoba et al. 1998 — Planta Med (curcumin + piperine human PK)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9619120/"
    },
    {
      "label": "Bhardwaj et al. 2002 — JPET (human P-gp & CYP3A4 inhibition)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12130727/"
    },
    {
      "label": "Halegoua-DeMarzio et al. 2023 — Am J Med (DILIN 10 cases)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36252717/"
    },
    {
      "label": "Hosseini et al. 2023 — Phytother Res (lipids meta-analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36649934/"
    },
    {
      "label": "Hosseini et al. 2025 — Curr Med Chem (13 RCTs inflammation)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38561618/"
    },
    {
      "label": "Kaneko 2026 — Front Nutr (piperine rationale & 22 PK studies)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42964084/"
    }
  ]
}
```