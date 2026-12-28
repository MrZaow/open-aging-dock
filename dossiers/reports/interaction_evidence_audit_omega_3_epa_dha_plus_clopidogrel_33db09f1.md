<!-- task_key=interaction_evidence_audit:omega_3_epa_dha_plus_clopidogrel | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Audit: Omega-3 (EPA/DHA) + Clopidogrel

**Classification:** `CAUTION` · **Severity:** `2/4` (mild-to-moderate, monitor and discuss with prescriber)

#### 1. Mechanism & Pharmacokinetics
Clopidogrel is an oral thienopyridine prodrug requiring hepatic bioactivation (predominantly via **CYP2C19**) to form its active thiol metabolite, which irreversibly blocks platelet **P2Y12** ADP receptors. Human clinical evidence does **not** indicate clinically relevant CYP2C19 inhibition by EPA/DHA that would impair clopidogrel activation.

Instead, the interaction is **pharmacodynamic and additive**:
- Long-chain omega-3 PUFAs incorporate into platelet membranes and attenuate platelet reactivity through pathways complementary to P2Y12 blockade.
- In the **OMEGA-PCI clot** randomized study (PMID 21617138, n=54), 1 g/day omega-3 PUFAs on top of dual antiplatelet therapy (DAPT) reduced prothrombin fragment 1.2 by **33.8%** (p=0.0013), peak thrombin generation by **13.4%** (p=0.04), and oxidative stress (8-iso-PGF2α) by **13.1%** (p=0.009), while increasing fibrin clot permeability K(s) by **15.3%** (p=0.0005) and shortening lysis time t(50%) by **14.3%** (p<0.0001).

#### 2. Platelet Reactivity Evidence (Nuanced & Assay-Dependent)
- **OMEGA-PCI RCT** (Gajos et al., *J Am Coll Cardiol* 2010, PMID 20394870; single-center, n=63 post-PCI on aspirin 75 mg + clopidogrel 600 mg load / 75 mg/day): adding 1 g/day omega-3 ethyl esters for 1 month reduced the P2Y12 reactivity index by **22.2%** (p=0.020) and maximal ADP-induced aggregation by **13.3%** at 5 µM (p=0.026) and **9.8%** at 20 µM (p=0.029) vs placebo.
- **CYP2C19*2 Genotyped Analysis of the Same Cohort** (Gajos et al., *Kardiol Pol* 2012, PMID 22623230; n=63, 30.2% carriers of *CYP2C19\*2*): benefit concentrated in *CYP2C19\*1/\*2* and *\*2/\*2* carriers (5/20 µM ADP aggregation reduced by **21.4%**, p=0.006, and **14.3%**, p=0.041), with no difference in *\*1/\*1* wild-type patients. Note that PMIDs 20394870, 21617138, and 22623230 derive from the same small single-center investigator-initiated trial program and should not be counted as three large independent outcome trials.
- **Tailored EPA-E Study** (Hosogoe et al., *Int Heart J* 2017, PMID 28717113; n=31 on DAPT given 1,800 or 2,700 mg/day purified EPA-E for 12 weeks): collagen-induced aggregation decreased significantly; overall ADP aggregation and PRU did not change, though among **8 clopidogrel hyporesponders (HTPR)** median PRU fell from **305 to 256** (p=0.012).
- **Retrospective Cerebrovascular Cohort** (Li et al., *Neurol Int* 2015, PMID 26294943; n=438): no statistically significant difference in VerifyNow P2Y12 response (>20% inhibition) with omega-3 ethyl esters during loading (**71.6% vs 67.2%**) or maintenance therapy (**73.8% vs 70.4%**).

#### 3. Clinical Bleeding Outcomes & Dose Dependence
- **Retrospective Matched Cohort** (Watson et al., *Am J Cardiol* 2009, PMID 19801023; n=182 fish oil mean 3 ± 1.25 g/day + aspirin + clopidogrel vs n=182 DAPT controls; 33-month follow-up): **1 vs 0** major bleeds (p=1.0) and **4 (2.2%) vs 7 (3.9%)** minor bleeds (p=0.5).
- **Study-Level Meta-Analysis** (Javaid et al., *J Am Heart Assoc* 2024, PMID 38742535; 11 RCTs, **n=120,643**): no overall increase in pooled bleeding (RR **1.09**, 95% CI **0.91–1.31**, p=0.34), hemorrhagic stroke, intracranial bleeding, or GI bleeding. However, a prespecified **high-dose purified EPA** subgroup showed a **50% relative increase** in bleeding with a modest **+0.6% absolute risk difference**; bleeding risk tracked with **EPA dose** (RD 0.24, 95% CI 0.05–0.43, p=0.02) rather than background antiplatelet use (RD −0.01, 95% CI −0.02 to 0, p=0.056).
- **REDUCE-IT RCT** (Bhatt et al., *N Engl J Med* 2019, PMID 30415628; n=8,179, purified icosapent ethyl 4 g/day vs placebo, median 4.9 years): primary MACE HR **0.75** (p<0.001), serious bleeding **2.7% vs 2.1%** (p=0.06), and atrial fibrillation/flutter hospitalization **3.1% vs 2.1%** (p=0.004).
- **Regulatory Context:** FDA prescribing information for prescription icosapent ethyl (*Vascepa*, NDA 202057) includes a bleeding warning advising monitoring when combined with antithrombotic drugs such as clopidogrel. EFSA's 2012 opinion concluded supplemental EPA+DHA up to 5 g/day poses no general spontaneous-bleeding concern in healthy adults (without setting a formal UL).

#### 4. Clinical Safety Framing
Because clopidogrel is a prescription antiplatelet agent, patients should **discuss any OTC omega-3 supplementation or dose change with their prescribing physician or pharmacist**, especially before invasive procedures or when on DAPT/anticoagulants. Never adjust clopidogrel independently. Promptly report unusual bruising, prolonged bleeding, recurrent epistaxis, melena, or hematuria.

```json
{
  "id": "omega_3_epa_dha_plus_clopidogrel",
  "pair_a": "Omega-3 (EPA/DHA)",
  "pair_b": "Clopidogrel",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Oméga-3 (EPA/DHA) + Clopidogrel",
  "name_en": "Omega-3 (EPA/DHA) + Clopidogrel",
  "subtitle_fr": "Additivité antiplaquettaire modérée ; risque hémorragique global stable à dose standard, signal dose-dépendant à forte dose d'EPA",
  "subtitle_en": "Mild additive antiplatelet activity; pooled bleeding unchanged at standard doses, modest dose-dependent signal with high-dose EPA",
  "verdict_fr": "Prudence modérée (sévérité 2/4) — aucune contre-indication, mais association OTC × médicament sur ordonnance à valider avec un médecin ou un pharmacien. Les oméga-3 (EPA/DHA) exercent un effet antiplaquettaire et antithrombotique additif au clopidogrel. À doses usuelles, les données cliniques ne montrent pas de surrisque hémorragique majeur, mais l'EPA purifié à forte dose (4 g/j) s'accompagne d'un léger excès dose-dépendant de saignements et les notices FDA recommandent une surveillance clinique sous antiagrégant.",
  "verdict_en": "Moderate caution (severity 2/4) — not contraindicated, but this OTC × prescription pairing warrants physician or pharmacist review. Omega-3 (EPA/DHA) adds mild antiplatelet and antithrombotic activity alongside clopidogrel. Clinical data show no pooled increase in major bleeding at standard supplemental doses, yet high-dose purified EPA (4 g/day) carries a modest dose-dependent bleeding signal, and FDA prescription omega-3 labeling advises bleeding monitoring when co-administered with antiplatelet drugs such as clopidogrel.",
  "mechanism_fr": "Interaction principalement pharmacodynamique. Le clopidogrel est un promédicament activé par voie hépatique (notamment CYP2C19) qui inhibe irréversiblement le récepteur plaquettaire P2Y12. Aucune inhibition pharmacocinétique cliniquement établie de CYP2C19 par les oméga-3 n'a été démontrée chez l'humain. Les EPA/DHA agissent en parallèle : incorporation membranaire, modulation des eïcosanoïdes, baisse de la génération de thrombine (fragment 1.2 −33,8 %, pic −13,4 %) et caillot de fibrine plus perméable (+15,3 %) et plus lysable (t50 % −14,3 %) (OMEGA-PCI clot). Cela explique la baisse résiduelle d'agrégation plaquettaire, y compris chez les porteurs CYP2C19*2.",
  "mechanism_en": "Primarily a pharmacodynamic interaction. Clopidogrel is a hepatic prodrug (bioactivated largely via CYP2C19) whose active metabolite irreversibly blocks the platelet P2Y12 receptor. No clinically established CYP2C19 pharmacokinetic blockade by omega-3 fatty acids reduces clopidogrel activation in humans. Instead, EPA/DHA act through parallel pathways: membrane incorporation, altered eicosanoid signaling, lower thrombin generation (prothrombin fragment 1.2 −33.8%, peak −13.4%), and more permeable (+15.3%), lysis-susceptible (t50% −14.3%) fibrin clots (OMEGA-PCI clot), explaining additive platelet inhibition including in CYP2C19*2 carriers.",
  "clinical_evidence_fr": "Dans OMEGA-PCI (n=63 post-PCI sous aspirine + clopidogrel), 1 g/j d'oméga-3 abaisse l'indice P2Y12 de 22,2 % (p=0,020) et l'agrégation ADP 5/20 µM de 13,3 %/9,8 %, surtout chez les porteurs CYP2C19*2 (n=19 ; −21,4 %/−14,3 %) ; tendance similaire chez 8 hyporépondeurs sous EPA-E (PRU 305→256, p=0,012), mais sans effet significatif dans une cohorte AVC (n=438 : 71,6 % vs 67,2 % en charge ; 73,8 % vs 70,4 % en entretien). Saignements : cohorte de 33 mois (n=364, huile de poisson ~3 g/j + DAPT) sans excès (1 vs 0 grave ; 2,2 % vs 3,9 % mineurs) ; méta-analyse 2024 (11 ECR, n=120 643) neutre au global (RR 1,09 ; IC 95 % 0,91–1,31 ; p=0,34), mais EPA purifié forte dose : +50 % relatif (+0,6 % absolu, p=0,02 selon dose). REDUCE-IT (n=8 179, 4 g/j EPA) : saignements graves 2,7 % vs 2,1 % (p=0,06).",
  "clinical_evidence_en": "In OMEGA-PCI (n=63 post-PCI on aspirin + clopidogrel), 1 g/day omega-3 ethyl esters lowered the P2Y12 reactivity index by 22.2% (p=0.020) and 5/20 µM ADP aggregation by 13.3%/9.8%, driven by CYP2C19*2 carriers (n=19; −21.4%/−14.3%); EPA-E 1.8–2.7 g/day lowered PRU in 8 hyporesponders (305→256, p=0.012), while a stroke cohort (n=438) saw no significant VerifyNow change (71.6% vs 67.2% loading; 73.8% vs 70.4% maintenance). Bleeding: a 33-month matched cohort (n=364, ~3 g/day fish oil + DAPT) showed no excess (1 vs 0 major; 2.2% vs 3.9% minor); a 2024 meta-analysis (11 RCTs, n=120,643) was null overall (RR 1.09, 95% CI 0.91–1.31, p=0.34), whereas high-dose purified EPA raised relative risk by 50% (+0.6% absolute, dose-dependent p=0.02). REDUCE-IT (n=8,179, 4 g/day EPA): serious bleeding 2.7% vs 2.1% (p=0.06).",
  "guidance_fr": "Ne pas initier, augmenter ou arrêter des oméga-3 ni modifier le clopidogrel sans l'avis du médecin prescripteur (cardiologue ou généraliste) ou du pharmacien. Signaler toute prise d'oméga-3 en vente libre, en particulier avant une chirurgie, un geste dentaire ou en cas de bithérapie (aspirine + clopidogrel), d'anticoagulant ou d'antécédent hémorragique. À titre informatif, l'EFSA estime qu'un apport supplémentaire EPA+DHA jusqu'à 5 g/j ne soulève pas d'inquiétude hémorragique générale chez l'adulte sain, mais ce seuil ne remplace pas une évaluation médicale individuelle sous antiagrégant. Consulter rapidement en cas d'ecchymoses inhabituelles, saignements prolongés, épistaxis répétées, sang dans les selles ou les urines.",
  "guidance_en": "Do not start, escalate, or stop omega-3 supplements—and never adjust clopidogrel—without discussing it with the prescribing physician (cardiologist or primary care clinician) or pharmacist. Disclose all OTC omega-3 products prior to surgery, dental procedures, or when taking dual antiplatelet therapy (aspirin + clopidogrel), anticoagulants, or with prior bleeding history. For regulatory context only, EFSA notes supplemental EPA+DHA up to 5 g/day raises no general spontaneous-bleeding concern in healthy adults, but this does not replace individualized clinical review on prescription antiplatelet therapy. Seek prompt medical attention for unusual bruising, prolonged bleeding, recurrent nosebleeds, melena, or hematuria.",
  "pmids": [
    "20394870",
    "21617138",
    "22623230",
    "28717113",
    "26294943",
    "19801023",
    "38742535",
    "30415628"
  ],
  "refs": [
    {
      "label": "Gajos et al., JACC 2010 — OMEGA-PCI (PMID 20394870)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20394870/"
    },
    {
      "label": "Gajos et al., ATVB 2011 — OMEGA-PCI clot (PMID 21617138)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21617138/"
    },
    {
      "label": "Watson et al., Am J Cardiol 2009 — Bleeding cohort (PMID 19801023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19801023/"
    },
    {
      "label": "Javaid et al., JAHA 2024 — Bleeding meta-analysis (PMID 38742535)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38742535/"
    },
    {
      "label": "Bhatt et al., NEJM 2019 — REDUCE-IT (PMID 30415628)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30415628/"
    },
    {
      "label": "FDA Label — Vascepa (icosapent ethyl), NDA 202057",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2019/202057s035lbl.pdf"
    }
  ]
}
```