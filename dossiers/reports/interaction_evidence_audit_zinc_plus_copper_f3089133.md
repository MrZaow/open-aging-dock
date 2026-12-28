<!-- task_key=interaction_evidence_audit:zinc_plus_copper | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Zinc + Copper

**Verdict:** `CAUTION` | **Severity:** `3 / 4` (dose- and duration-dependent antagonism)

### 1. Pharmacokinetic & Homeostatic Mechanism
Unlike classic CYP/P-gp/UGT drug interactions, **Zinc + Copper** interacts through competitive **intestinal absorption blockade** mediated by **metallothionein (MT)**. Repeated high oral zinc intake (typically >=50 mg/d per NIH ODS) upregulates MT expression in small-intestinal enterocytes. Because MT binds copper with much higher affinity than zinc, it traps both dietary copper and endogenously secreted copper (saliva, gastric juice, intestinal secretions) within mucosal cells. As enterocytes naturally slough, bound copper is excreted in feces, creating a negative copper balance.

This pathway underpins the approved prescription use of **zinc acetate** in **Wilson's disease** (PMID 11585025) to maintain negative or neutral copper balance.

### 2. Human Clinical Evidence Summary
- **Randomized human trials (functional copper biomarkers):**
  - **Fischer et al., 1984 (PMID 6486080):** Healthy men taking 2 x 25 mg zinc/day (50 mg/d) vs placebo for 6 weeks had unchanged plasma copper and ferroxidase, yet **erythrocyte Cu,Zn-SOD activity fell significantly at week 6 (p < 0.05)**.
  - **Samman & Roberts, 1988 (PMID 3365292):** Double-blind crossover trial (n=26 women, n=21 men) at 150 mg zinc/day for 6 weeks. In women, serum ceruloplasmin ferroxidase fell (13.0 to 11.3 U/mL), E-SOD declined (4557 to 3638 U/g Hb), and Cu,Zn-SOD declined (2184 to 1672 U/g Hb), despite unchanged plasma copper.
- **Pharmacovigilance & clinical morbidity:**
  - **JADER & VigiBase study, 2026 (PMID 42217623):** Among 2,646 adults receiving oral zinc in JADER, **100 (3.8%)** had copper deficiency (median onset **137 days**; **119.5 vs 260 days** in CKD vs non-CKD). Associated factors included zinc dose (**aROR 3.51** per +1 mg/kg/d; 95% CI 2.51-4.90), **CKD (aROR 9.29; 95% CI 5.88-14.67)**, age >=70 y (**aROR 1.93; 95% CI 1.21-3.08**), and female sex (**aROR 1.64; 95% CI 1.06-2.52**). Cytopenia occurred in **93%** (JADER) and **85%** (VigiBase).
  - **Hemodialysis case report, 2026 (PMID 43234426):** An 83-year-old man on hemodialysis taking zinc acetate for >=5 months developed serum copper of 11 µg/dL with ESA-resistant anemia and thyroid dysfunction; anemia and thyroid function improved after stopping zinc acetate and repleting copper.
  - **Copper deficiency myelopathy review (Jaiser & Winston, 2010; PMID 20232210):** Across 55 cases, **78%** had cytopenias and **47%** had abnormal spinal MRI (posterior cervical/thoracic T2 hyperintensity), mimicking B12 deficiency. Hematologic recovery is typical, whereas **neurologic recovery is often partial**.
  - **Occult OTC exposure (Nations et al., 2008; PMID 18525032):** Excessive zinc-containing denture cream (17,000-34,000 µg/g zinc) caused hyperzincemia, hypocupremia, and severe neurologic disease in 4 patients.
- **Co-formulation trials (AMD):**
  - **AREDS Report No. 8 (2001; PMID 11594942, n=3,640):** Evaluated daily **80 mg zinc (as zinc oxide) co-formulated with 2 mg copper (as cupric oxide)** in a 6.3-year RCT.
  - **AREDS2 (2013; PMID 23644932, n=4,203):** Found no apparent effect of lowering the zinc dose on progression to advanced AMD over a median 5-year follow-up.

### 3. Regulatory Upper Limits
- **Zinc UL (adults, all sources):** **25 mg/day** (EFSA/SCF) | **40 mg/day** (NIH ODS).
- **Copper safe intake / UL (adults, all sources):** **5 mg/day** (EFSA 2023; ADI **0.07 mg/kg bw/day**, hepatic retention endpoint) | **10 mg/day (10,000 µg/d)** (NIH ODS).

### 4. Practical Guidance (Physician / Pharmacist Discussion)
- Track **total daily zinc** across food, supplements, cold lozenges, and non-obvious products (e.g., denture adhesives).
- In **high-risk groups** (age >=70 y, CKD/hemodialysis, upper GI/bariatric surgery, malabsorption, prolonged high-dose zinc), discuss periodic **serum copper, ceruloplasmin, and CBC** checks with a physician or pharmacist — noting serum copper alone can miss early functional depletion.
- During **prescribed zinc acetate therapy (e.g., Wilson's disease)**, never self-supplement copper without specialist approval.

```json
{
  "id": "zinc_plus_copper",
  "pair_a": "Zinc",
  "pair_b": "Copper",
  "interaction_type": "CAUTION",
  "severity": 3,
  "name_fr": "Zinc + Cuivre",
  "name_en": "Zinc + Copper",
  "subtitle_fr": "Antagonisme d'absorption médié par la métallothionéine et risque de carence en cuivre",
  "subtitle_en": "Metallothionein-mediated absorption antagonism and copper-deficiency risk",
  "verdict_fr": "Prudence (sévérité 3/4) : interaction pharmacocinétique antagoniste dose-dépendante et bien démontrée chez l'humain. Un excès chronique de zinc bloque l'absorption intestinale du cuivre et peut provoquer une hypocuprémie avec cytopénies (anémie, neutropénie) et myélopathie parfois irréversible. Les faibles apports respectant les limites supérieures (EFSA : zinc 25 mg/j ; NIH : 40 mg/j) ou les formules équilibrées validées restent sûrs, mais un excès prolongé impose un avis médical ou pharmaceutique.",
  "verdict_en": "Caution (severity 3/4): a well-established, dose-dependent antagonistic pharmacokinetic interaction in humans. Chronic excess zinc blocks intestinal copper absorption and can trigger hypocupremia with cytopenias (anemia, neutropenia) and potentially irreversible myelopathy. Balanced intakes within upper limits (EFSA: zinc 25 mg/d; NIH: 40 mg/d) or validated co-formulations are safe, whereas prolonged high-dose zinc requires physician or pharmacist oversight.",
  "mechanism_fr": "Des apports oraux élevés et répétés en zinc (typiquement >=50 mg/j selon le NIH ODS) induisent la synthèse de métallothionéine (MT) dans les entérocytes de l'intestin grêle. Or la MT possède une affinité de liaison nettement supérieure pour le cuivre que pour le zinc : elle piège le cuivre alimentaire ainsi que le cuivre endogène sécrété (salive, suc gastrique, sécrétions intestinales). Lors du renouvellement naturel des entérocytes, ce cuivre piégé est éliminé dans les selles, créant un bilan cuprique négatif. Ce mécanisme pharmacologique est exploité à visée thérapeutique par l'acétate de zinc dans la maladie de Wilson (PMID 11585025). Aucune interaction CYP/P-gp ou UGT n'est impliquée ; l'antagonisme est purement absorptif et homéostatique.",
  "mechanism_en": "Repeated high oral zinc intake (typically >=50 mg/d per NIH ODS) upregulates metallothionein (MT) synthesis in small-intestinal enterocytes. Because MT binds copper with substantially higher affinity than zinc, it traps both dietary copper and endogenously secreted copper (saliva, gastric juice, intestinal secretions) inside mucosal cells. As enterocytes naturally slough, trapped copper is excreted in feces, producing a negative copper balance. This exact pathway is harnessed therapeutically with zinc acetate in Wilson's disease (PMID 11585025). No CYP, P-gp, or UGT pathways are involved; the interaction is purely absorptive and homeostatic.",
  "clinical_evidence_fr": "Les essais randomisés humains montrent une baisse fonctionnelle du statut cuprique dès 50 mg/j de zinc sur 6 semaines (baisse de la Cu,Zn-SOD érythrocytaire, p<0,05 ; PMID 6486080) et à 150 mg/j (chute de la céruloplasmine ferroxidase et de la SOD chez la femme ; PMID 3365292). En pharmacovigilance (JADER, n=2646 ; PMID 42217623), 3,8 % présentaient une carence en cuivre (délai médian 137 j ; cytopénie 93 %), associée à la dose (aROR 3,51/+1 mg/kg/j), à la maladie rénale chronique (aROR 9,29) et à l'âge >=70 ans (aROR 1,93). Sur 55 cas de myélopathie carentielle : 78 % de cytopénies, 47 % d'anomalies IRM et récupération neurologique partielle (PMID 20232210). Des adhésifs dentaires au zinc ont causé des déficits sévères (PMID 18525032). AREDS (n=3640) associait 80 mg de zinc à 2 mg de cuivre (PMID 11594942) ; AREDS2 (n=4203) n'a pas montré d'effet apparent d'un zinc réduit (PMID 23644932).",
  "clinical_evidence_en": "Human trials show impaired copper status at 50 mg/d zinc for 6 weeks (lower erythrocyte Cu,Zn-SOD, p<0.05; PMID 6486080) and at 150 mg/d in a crossover trial (lower ceruloplasmin ferroxidase and SOD in women; PMID 3365292). In JADER pharmacovigilance data (n=2,646; PMID 42217623), 3.8% had copper deficiency (median onset 137 d; cytopenia 93%), linked to zinc dose (aROR 3.51 per +1 mg/kg/d), CKD (aROR 9.29), and age >=70 y (aROR 1.93). Across 55 copper deficiency myelopathy cases, 78% had cytopenias and 47% abnormal spinal MRI, with partial neurologic recovery (PMID 20232210). Zinc-rich denture creams also caused severe neurologic disease (PMID 18525032). AREDS (n=3,640) co-formulated 80 mg zinc with 2 mg copper (PMID 11594942); AREDS2 (n=4,203) showed no apparent effect of lower-dose zinc on AMD progression (PMID 23644932).",
  "guidance_fr": "Ne pas dépasser durablement les limites supérieures totales (alimentation + compléments) sans suivi médical : zinc 25 mg/j (EFSA) / 40 mg/j (NIH ODS) ; cuivre 5 mg/j (EFSA 2023, DJA 0,07 mg/kg/j) / 10 mg/j (NIH ODS). Comptabiliser les sources cachées de zinc (pastilles, complexes immunitaires, crèmes adhésives dentaires). Toute supplémentation élevée ou prolongée en zinc — en particulier chez les personnes >=70 ans, en insuffisance rénale chronique, sous hémodialyse ou après chirurgie bariatrique/digestive haute — doit être discutée avec un médecin ou pharmacien (bilan cuprique, céruloplasmine, NFS). En cas de maladie de Wilson ou de traitement prescrit par acétate de zinc, ne jamais ajouter de cuivre en automédication sans l'accord du spécialiste.",
  "guidance_en": "Avoid chronically exceeding total tolerable upper intakes (diet + supplements) without medical supervision: zinc 25 mg/d (EFSA) / 40 mg/d (NIH ODS); copper 5 mg/d (EFSA 2023, ADI 0.07 mg/kg/d) / 10 mg/d (NIH ODS). Account for hidden zinc sources (cold lozenges, immune blends, zinc-containing denture adhesives). Any high-dose or prolonged zinc regimen—especially in adults aged >=70 y, CKD/hemodialysis patients, or after upper GI/bariatric surgery—should be discussed with a physician or pharmacist regarding periodic serum copper, ceruloplasmin, and CBC monitoring. In Wilson's disease or prescribed zinc acetate therapy, never self-supplement copper without specialist approval.",
  "pmids": [
    "42217623",
    "20232210",
    "6486080",
    "3365292",
    "18525032",
    "11594942",
    "23644932",
    "11585025"
  ],
  "refs": [
    {
      "label": "NIH ODS — Zinc Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/Zinc-HealthProfessional/"
    },
    {
      "label": "NIH ODS — Copper Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/Copper-HealthProfessional/"
    },
    {
      "label": "EFSA (2023) — Re-evaluation of Health-Based Guidance Values for Copper",
      "url": "https://www.efsa.europa.eu/en/efsajournal/pub/7728"
    },
    {
      "label": "PubMed 42217623 — Pharmacovigilance of Zinc-Induced Copper Deficiency (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42217623/"
    },
    {
      "label": "PubMed 20232210 — Copper Deficiency Myelopathy Review (J Neurol 2010)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20232210/"
    },
    {
      "label": "PubMed 11594942 — AREDS Report No. 8 (Arch Ophthalmol 2001)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11594942/"
    }
  ]
}
```