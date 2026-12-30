<!-- task_key=supplement_evidence_audit:monoacylglycerol_omega_3_om3_mag | type=supplement_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Monoacylglycerol Omega-3 (OM3-MAG) — Verdict: TIER_2

### 1. Classification & Scope
OM3-MAG (predominantly *sn*-1(3)-monoacylglycerol-esterified EPA and/or DHA, including MAG-EPA and MAG-DHA) is a **pre-digested lipid delivery form** of marine omega-3 fatty acids, not a distinct bioactive. Rigorous grading separates **(a) form-specific human PK/biomarker RCTs** from **(b) class-level omega-3 CV outcome meta-analyses**, which mainly tested ethyl esters (EE) and triglycerides (TG).

### 2. Human Clinical Evidence (RCTs & Meta-Analyses)
- **Acute PK vs EE/TG (Strong):** In a triple-blind crossover RCT (`PMID 33564872`, NCT03897660, n=22 adults, ~1.2 g EPA+DHA with low-fat meals), 24-h plasma EPA AUC was reported as ~2 times higher after MAG vs EE and ~1 time higher vs TG (P ≤ 0.0027); EE and TG did not differ. GI side effects (eructation, dysgeusia, bloating, nausea) were similar across forms.
- **Impaired digestion / malabsorption (Strong):** In a double-blind RCT (`PMID 27707818`, n=45 obese adults ± Orlistat pancreatic lipase inhibition, 500 mg EPA + 300 mg DHA/d), day-21 erythrocyte EPA rose +72% and DHA +24% vs TAG (P < 0.001); plasma EPA rose +56% (P < 0.001) and chylomicron EPA AUC (0–10 h) rose +55% (P = 0.012).
- **Comparator nuance:** Cuenoud et al. (`PMID 32272659`) confirmed superior absorption of OM3-MAG (2.9 g/d) vs OM3-EE (3.1 g/d) and parity with OM3-FFA (3.2 g/d), but reported **similar** OM3 blood rises vs OM3-TAG at nutritional doses (1.0–1.2 g/d) in CF children and obese adults.
- **Form-specific clinical efficacy (Mixed/Null):** The largest Phase IIb MAG-EPA RCT (`PMID 38519581`, NCT02333435, n=130 men, 3 g/d for 4–10 wk pre-prostatectomy) yielded 4-fold higher prostate tissue EPA vs placebo, yet was **null on its primary endpoint** (Ki-67: 3.10% vs 2.85%, P = 0.64); only plasma IL-7 shifted among 27 cytokines (P = 0.026). A small CF pilot (`PMID 29861448`, PREMDIC, n=15, MAG-DHA 5 g/d oil × 60 d) corrected erythrocyte AA/DHA imbalance and reduced pHLE complexes and IL-6, without hard clinical endpoints.
- **Class-level CV context (Not OM3-MAG–specific):** Khan et al. (`PMID 34505026`, 38 RCTs, n=149,051) showed modest reductions in CV mortality (RR 0.93, 95% CI 0.88–0.98), non-fatal MI (RR 0.87, 0.81–0.93), CHD events (RR 0.91), and MACE (RR 0.95), strongest for EPA monotherapy. Zero hard-endpoint CVD, cognitive, frailty, or mortality RCTs have tested OM3-MAG directly.

### 3. Oral Bioavailability & Gut/Liver First-Pass
Pre-digested *sn*-1(3)-MAGs require minimal pancreatic lipase cleavage before micellar incorporation and enterocyte uptake (`PMID 27707818`, `PMID 32272659`). Inside enterocytes, they are re-esterified into triglycerides (MGAT/DGAT pathway) and exported in nascent **chylomicrons** via **lymphatic drainage**, largely **bypassing portal hepatic first-pass extraction**.

### 4. Upper Limits, LiverTox & Interactions
- **Upper limits:** EFSA (2012) found supplemental combined EPA+DHA up to **5 g/day** raises no safety concerns in adults (no formal universal UL). The U.S. FDA historically advised ≤3 g/day total EPA+DHA, with ≤2 g/day from dietary supplements.
- **Hepatotoxicity:** NIDDK **LiverTox (`NBK548910`)** assigns omega-3 fatty acids **Likelihood Score E** (unlikely cause of clinically apparent liver injury).
- **AFib & bleeding:** High-dose omega-3s raise incident AF in vulnerable groups (`PMID 34505026`: RR 1.26 overall; EPA monotherapy AF RR 1.35, total bleeding RR 1.49). Abuknesha et al. (`PMID 42517224`, 35 RCTs, n=114,592) showed risk concentrated only in **high-CVD-risk adults taking >1,500 mg/d** (OR 1.43, 95% CI 1.14–1.79; ARD +0.8%). In NCT02333435 (`PMID 35063205`, n=130), MAG-EPA 3 g/d pre-prostatectomy did **not** increase perioperative bleeding or complications.
- **Drug interactions:** Mild additive bleeding risk with anticoagulants/antiplatelets (warfarin, aspirin, clopidogrel, DOACs; monitor INR at high doses) and mild additive hypotension with antihypertensives.

### 5. Tier Justification (`TIER_2`)
OM3-MAG earns **TIER_2** (`cardio`) as a well-tolerated, pre-digested carrier of validated EPA/DHA with replicated human PK/RBC superiority over EE and under lipase inhibition/low-fat meals. It does **not** meet `TIER_1`: no OM3-MAG hard-endpoint trials exist, its largest Phase IIb RCT was null (`PMID 38519581`), nutritional-dose gains over TG/rTG with regular meals are modest, and high-dose AF risk applies in high-CVD-risk patients.

```json
{
  "id": "monoacylglycerol_omega_3_om3_mag",
  "tier": 2,
  "category": "cardio",
  "name_fr": "Oméga-3 monoacylglycérol (OM3-MAG)",
  "name_en": "Monoacylglycerol Omega-3 (OM3-MAG)",
  "subtitle_fr": "Forme pré-digérée sn-1(3)-MAG d'EPA/DHA : biodisponibilité supérieure en régime pauvre en graisses, sans essai clinique dur spécifique",
  "subtitle_en": "Pre-digested sn-1(3)-MAG form of EPA/DHA: higher low-fat/malabsorption bioavailability, no form-specific hard-endpoint trials",
  "verdict_fr": "Forme d'administration EPA/DHA premium crédible et sûre (LiverTox E), utile en cas de repas pauvre en graisses, de malabsorption ou de forte dose. Aucun essai de mortalité ou de longévité spécifique à l'OM3-MAG ne prouve une supériorité clinique sur les triglycérides (TG/rTG).",
  "verdict_en": "Credible, safe (LiverTox E) premium EPA/DHA delivery form, useful with low-fat meals, malabsorption, or high therapeutic dosing. No OM3-MAG-specific mortality or aging RCT proves clinical superiority over standard triglycerides (TG/rTG).",
  "profile_fr": "Les oméga-3 monoacylglycérols (OM3-MAG, dont MAG-EPA et MAG-DHA) estérifient l'EPA ou le DHA en position sn-1(3) sur un squelette glycérol. Contrairement aux esters éthyliques (EE) et aux triglycérides (TG), cette structure mime un produit de lipolyse pancréatique (« pré-digéré »), facilitant son incorporation micellaire et sa capture entérocytaire. Les molécules actives restent l'EPA et le DHA, soutenus par des méta-analyses cardiovasculaires de classe, mais aucune donnée spécifique à l'OM3-MAG n'établit d'effet direct sur la longévité humaine.",
  "profile_en": "Monoacylglycerol omega-3s (OM3-MAG, including MAG-EPA and MAG-DHA) esterify EPA or DHA mainly at the sn-1(3) position of glycerol. Unlike ethyl esters (EE) and triglycerides (TG), this 'pre-digested' structure mimics a pancreatic lipase hydrolysis product, aiding micellar incorporation and enterocyte uptake. The active molecules remain EPA and DHA—supported by class-level cardiovascular meta-analyses—yet no OM3-MAG-specific human trial establishes direct effects on biological aging or lifespan.",
  "dose_form_fr": "Doses étudiées chez l'humain : 0,8 à 1,2 g/j d'EPA+DHA en usage nutritionnel (PMID 27707818, 33564872) et 2,9 à 3,0 g/j en contexte thérapeutique ou oncologique (MAG-EPA, PMID 32272659, 38519581), voire 5 g/j d'huile MAG-DHA en essai pilote de mucoviscidose (PMID 29861448). En prévention courante, viser 500 à 1 000 mg/j d'EPA+DHA (seuil bas sans sur-risque de fibrillation auriculaire). À doses nutritionnelles avec un repas standard, l'avantage face aux formes TG/rTG reste modeste ; l'OM3-MAG se justifie surtout en régime hypolipidique ou à dose élevée.",
  "dose_form_en": "Studied human doses: 0.8–1.2 g/d EPA+DHA in nutritional/PK trials (PMID 27707818, 33564872), 2.9–3.0 g/d in therapeutic/oncology settings (MAG-EPA, PMID 32272659, 38519581), and 5 g/d MAG-DHA oil in a CF pilot (PMID 29861448). For general health, 500–1,000 mg/d EPA+DHA avoids high-dose AF risk thresholds. With typical fat-containing meals, nutritional-dose gains over TG/rTG are modest; OM3-MAG is most justifiable with low-fat diets, lipase inhibition, or high-dose regimens.",
  "safety_fr": "Profil hépatique favorable : LiverTox (NBK548910) classe les oméga-3 en score E (cause improbable d'atteinte hépatique cliniquement apparente). L'EFSA (2012) conclut qu'un apport supplémentaire combiné d'EPA+DHA jusqu'à 5 g/j ne pose pas de problème de sécurité chez l'adulte (la FDA recommande historiquement ≤3 g/j au total, dont ≤2 g/j en complément). Risques de classe dose-dépendants : fibrillation auriculaire (OR 1,43 à >1 500 mg/j chez les sujets à haut risque CV, PMID 42517224) et saignement mineur avec EPA seul (PMID 34505026), bien que MAG-EPA 3 g/j n'ait pas accru le saignement périopératoire (PMID 35063205). Prudence sous anticoagulants/antiagrégants et antihypertenseurs.",
  "safety_en": "Favorable hepatic profile: LiverTox (NBK548910) assigns omega-3 fatty acids Likelihood Score E (unlikely cause of clinically apparent liver injury). EFSA (2012) found supplemental combined EPA+DHA up to 5 g/d raises no safety concerns in adults (FDA historically advised ≤3 g/d total, ≤2 g/d from supplements). Dose-dependent class risks include atrial fibrillation (OR 1.43 at >1,500 mg/d in high-CVD-risk adults, PMID 42517224) and mild bleeding with EPA monotherapy (PMID 34505026), though MAG-EPA 3 g/d did not increase prostatectomy bleeding (PMID 35063205). Monitor with anticoagulants, antiplatelets, and antihypertensives.",
  "human_evidence_fr": "Preuves humaines solides en pharmacocinétique, limitées sur les critères cliniques durs propres à l'OM3-MAG. En essai croisé triple aveugle (n=22, ~1,2 g en repas pauvre en graisses, PMID 33564872), l'AUC 24 h de l'EPA plasmatique était ~2× plus élevée qu'après EE et ~1× plus élevée qu'après TG (p≤0,0027), sans différence de tolérance GI. Sous orlistat (n=45, PMID 27707818), l'OM3-MAG a augmenté l'EPA (+72 %) et le DHA (+24 %) érythrocytaires à J21 vs TAG (p<0,001). À l'inverse, l'essai phase IIb MAG-EPA 3 g/j dans le cancer de la prostate (n=130, PMID 38519581) est négatif sur Ki-67 (p=0,64) malgré un EPA tissulaire quadruplé. Un pilote mucoviscidose (n=15, PMID 29861448) a abaissé l'IL-6 et le ratio AA/DHA. Les bénéfices CV (RR mortalité 0,93, PMID 34505026) proviennent de la classe oméga-3 (surtout EE/TG), non de l'OM3-MAG seul.",
  "human_evidence_en": "Strong human PK evidence, limited OM3-MAG-specific clinical endpoint data. In a triple-blind crossover RCT (n=22, ~1.2 g with low-fat meals, PMID 33564872), 24-h plasma EPA AUC was ~2× higher than EE and ~1× higher than TG (P≤0.0027), with similar GI side effects. Under orlistat-induced malabsorption (n=45, PMID 27707818), MAG raised day-21 RBC EPA (+72%) and DHA (+24%) vs TAG (P<0.001). Conversely, the largest Phase IIb MAG-EPA 3 g/d trial (n=130, prostate cancer, PMID 38519581) was null on Ki-67 (P=0.64) despite 4-fold higher prostate tissue EPA. A CF pilot (n=15, PMID 29861448) lowered IL-6 and AA/DHA. Hard CV outcomes (CV mortality RR 0.93, PMID 34505026) reflect class-level omega-3 trials (mostly EE/TG), not OM3-MAG itself.",
  "pk_liver_fr": "La synthèse humaine de Cuenoud et al. (PMID 32272659) confirme une absorption de l'OM3-MAG nettement supérieure à l'OM3-EE à forte dose (2,9 vs 3,1 g/j) et comparable à l'OM3-FFA (3,2 g/j), mais similaire à l'OM3-TAG aux doses nutritionnelles (1,0–1,2 g/j) chez l'enfant atteint de mucoviscidose ou l'adulte obèse. Après diffusion entérocytaire peu dépendante de la lipase pancréatique, l'OM3-MAG est ré-estérifié en triglycérides (voie MGAT/DGAT) et exporté dans les chylomicrons par voie lymphatique, contournant largement le premier passage hépatique portal. Sous orlistat, l'AUC 0–10 h de l'EPA dans les chylomicrons grimpe de +55 % vs TAG (p=0,012, PMID 27707818).",
  "pk_liver_en": "Cuenoud et al. (PMID 32272659) show OM3-MAG achieves greater absorption than OM3-EE at high doses (2.9 vs 3.1 g/d) and matches OM3-FFA (3.2 g/d), while nutritional doses (1.0–1.2 g/d) yielded OM3 blood rises similar to OM3-TAG in obese adults and children with CF. Following largely pancreatic-lipase-independent enterocyte uptake, OM3-MAG is re-esterified into triglycerides via the MGAT/DGAT pathway and packaged into chylomicrons entering lymphatic drainage, largely bypassing portal hepatic first-pass extraction. Under orlistat, chylomicron EPA AUC (0–10 h) rose +55% vs TAG (P=0.012, PMID 27707818).",
  "pmids": [
    "33564872",
    "32272659",
    "27707818",
    "38519581",
    "35063205",
    "29861448",
    "34505026",
    "42517224"
  ],
  "refs": [
    {
      "label": "Chevalier et al. (2021) — J Nutr (NCT03897660)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33564872/"
    },
    {
      "label": "Cuenoud et al. (2020) — Nutrients (OM3-MAG)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32272659/"
    },
    {
      "label": "Cruz-Hernandez et al. (2016) — J Lipid Res",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27707818/"
    },
    {
      "label": "Robitaille et al. (2024) — Commun Med (MAG-EPA)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38519581/"
    },
    {
      "label": "NIDDK LiverTox — Omega-3 Fatty Acids (NBK548910)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548910/"
    },
    {
      "label": "EFSA (2012) — EPA/DHA/DPA Safety Opinion",
      "url": "https://www.efsa.europa.eu/en/efsajournal/pub/2815"
    }
  ]
}
```