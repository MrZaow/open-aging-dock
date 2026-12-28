<!-- task_key=interaction_evidence_audit:ginkgo_biloba_plus_clopidogrel | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Verdict: CAUTION (Severity 3/4)

Combining over-the-counter *Ginkgo biloba* leaf extracts with prescription **clopidogrel** warrants **moderate-to-high clinical caution**. Direct human pharmacokinetic and long-term outcome trials of the exact pair remain scarce, and monotherapy meta-analyses do not show universal hemorrhage; nevertheless, real-world hospital signals, serious bleeding case reports, and dual pharmacodynamic/pharmacokinetic plausibility support avoiding unsupervised co-administration and reviewing any use strictly with a physician or pharmacist.

### Mechanistic Evaluation (PD + PK)

- **Pharmacodynamic (bleeding & microcirculation):** Terpene lactones (ginkgolides) in *Ginkgo biloba* antagonize platelet-activating factor (PAF) and standardized extract lowers blood viscosity. Co-administered with clopidogrel (an irreversible P2Y12 ADP-receptor antagonist), additive impairment of primary hemostasis is biologically plausible even when standard *ex vivo* ADP aggregometry appears unchanged—a dissociation demonstrated with cilostazol in humans (PMID 17010102).
- **Pharmacokinetic (CYP2C19 prodrug bioactivation):** Clopidogrel is a prodrug requiring hepatic bioactivation largely via CYP2C19 (with contributions from CYP3A4 and other isoenzymes). In healthy volunteers genotyped for *CYP2C19* (n = 18), 12 days of *Ginkgo biloba* 140 mg twice daily **induced** omeprazole hydroxylation (reducing the omeprazole/5-hydroxyomeprazole AUC ratio across genotypes, most markedly in poor metabolizers; PMID 15608563). Preclinically, rat liver microsomes and *in vivo* rat dosing (4, 20, 100 mg/kg) showed dose-dependent reductions in parent clopidogrel Cmax and AUC0–∞, with **increased active metabolite exposure** at high dose (100 mg/kg; PMID 27487816). A TCM–clopidogrel review reflects this same pattern (PMID 31471773). Because CYP2C19 induction could theoretically raise active metabolite generation rather than block it, direct human PK quantification is still needed.

### Human Clinical Evidence Synthesis

| Study / Design | Key Finding | Limitations |
| :--- | :--- | :--- |
| **PMID 40198642** (*PLoS One*, 2025; retrospective inpatient study, 2,647 Rx) | Clopidogrel and aspirin tied as top interacting drugs (2.61% each). Overall Ginkgo DDIs correlated with bleeding (OR 1.08, p < 0.001) and abnormal coagulation (OR 1.49, p < 0.001); clopidogrel specifically associated with both (p < 0.05). | Retrospective, observational, small OR; DDI severity did not correlate with bleeding (OR 1.01, p = 0.767); confounding precludes causality. |
| **PMID 17010102** (*Br J Clin Pharmacol*, 2007; open-label crossover, n = 10 healthy men) | Single-dose Ginkgo 120 mg + clopidogrel 75 mg did not significantly increase platelet inhibition (ADP/collagen) vs monotherapy; clotting time and platelets unchanged. Ginkgo did prolong bleeding time with cilostazol (p < 0.05). | Very small sample, single dose, healthy male volunteers only. |
| **PMID 21923430** (*Pharmacotherapy*, 2011; meta-analysis, 18 RCTs, n = 1,985) | Standardized GBE monotherapy lowered blood viscosity (WMD −1.03 mPa·s) without clinically relevant shifts in ADP aggregation (WMD −0.35%), fibrinogen, aPTT, or PT. | Monotherapy trials; does not test chronic GBE + P2Y12 blockade in high-risk patients. |
| **PMID 16050865** (*J Gen Intern Med*, 2005; systematic review, 15 case reports) | Spontaneous bleeds temporally linked to ginkgo included 8 intracranial hemorrhages; 3 reports documented prolonged bleeding times; 6 noted non-recurrence after stopping. | 13/15 had competing bleeding risk factors; publication bias and incomplete dechallenge data. |
| **PMID 41281275** (*J Med Biochem*, 2025; cohort, n = 152 CI + CHD) | Clopidogrel + ginkgo diterpene lactone meglumine (GM) lowered platelet adhesion/aggregation and viscosity vs clopidogrel alone, without excess adverse events (p > 0.05). | Non-randomized; **GM** formulation is distinct from standard oral OTC leaf extracts. |

### Evidence-Based Safety Framing

All decisions regarding adding, continuing, or stopping *Ginkgo biloba* or modifying antithrombotic care belong strictly to **physician or pharmacist discussion**—never self-adjusted dosing. Patients prescribed clopidogrel should avoid unmonitored OTC *Ginkgo* supplements, disclose herbal use prior to any surgical or dental procedure, never discontinue clopidogrel unilaterally, and seek urgent care for abnormal bruising, persistent epistaxis, melena, hematuria, or acute severe headache.

### Verified Sources

All eight PMIDs listed in the structured entry were verified live via NCBI PubMed `esummary.fcgi`, complemented by the NCCIH (NIH) Ginkgo safety overview.

```json
{
  "id": "ginkgo_biloba_plus_clopidogrel",
  "pair_a": "Ginkgo biloba",
  "pair_b": "Clopidogrel",
  "interaction_type": "CAUTION",
  "severity": 3,
  "name_fr": "Ginkgo biloba + Clopidogrel",
  "name_en": "Ginkgo biloba + Clopidogrel",
  "subtitle_fr": "Risque hémorragique additif plausible et modulation CYP2C19 théorique sous antiplaquettaire",
  "subtitle_en": "Plausible additive bleeding risk and theoretical CYP2C19 modulation with P2Y12 antiplatelet therapy",
  "verdict_fr": "Prudence modérée à élevée (sévérité 3/4). L'association d'un complément en vente libre de Ginkgo biloba avec le clopidogrel (antiplaquettaire P2Y12 sur ordonnance) expose à un risque hémorragique potentiellement majoré, bien que les preuves humaines directes restent limitées et hétérogènes. Les méta-analyses d'extraits standardisés en monothérapie ne montrent pas de saignement accru, mais des données observationnelles et des cas graves justifient d'éviter l'automédication et d'en discuter avec le médecin ou le pharmacien.",
  "verdict_en": "Moderate-to-high caution (severity 3/4). Combining over-the-counter Ginkgo biloba with prescription clopidogrel (an irreversible P2Y12 antiplatelet drug) carries plausible additive bleeding risk, although direct human evidence remains small and mixed. Meta-analyses of standardized Ginkgo monotherapy show no excess bleeding, yet hospital observational signals and serious spontaneous bleeding case reports justify avoiding unsupervised co-use and consulting a physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacodynamique, les ginkgolides inhibent le facteur d'activation plaquettaire (PAF) et l'extrait réduit la viscosité sanguine, ce qui peut s'additionner au blocage irréversible du récepteur P2Y12 par le clopidogrel et fragiliser l'hémostase primaire. Sur le plan pharmacocinétique, le clopidogrel est un promédicament activé notamment par le CYP2C19. Chez l'humain, le Ginkgo induit le CYP2C19 (modèle oméprazole, PMID 15608563) ; chez le rat, il accélère la conversion vers le métabolite actif à forte dose (PMID 27487816). L'impact réel sur l'exposition active chez l'humain n'est toutefois pas mesuré.",
  "mechanism_en": "Pharmacodynamically, ginkgolides inhibit platelet-activating factor (PAF) and Ginkgo extract lowers blood viscosity, potentially compounding clopidogrel's irreversible P2Y12 receptor blockade and impairing primary hemostasis. Pharmacokinetically, clopidogrel is a prodrug bioactivated largely via CYP2C19. In humans, Ginkgo induces CYP2C19-mediated omeprazole hydroxylation (PMID 15608563), and in rats high-dose extract accelerates conversion to clopidogrel's active metabolite (PMID 27487816). Whether this meaningfully shifts active metabolite exposure in patients remains unquantified.",
  "clinical_evidence_fr": "Les données directes humaines restent limitées. Dans un essai croisé (n=10 volontaires sains, dose unique), 120 mg de Ginkgo + 75 mg de clopidogrel n'ont pas accentué l'inhibition plaquettaire, mais le Ginkgo a prolongé le temps de saignement avec le cilostazol (PMID 17010102). Une étude hospitalière rétrospective (2 647 prescriptions) associe le clopidogrel (2,61 %) au risque hémorragique (OR global 1,08 ; p<0,001) et aux troubles de coagulation (OR 1,49) sans prouver la causalité (PMID 40198642). Des revues documentent 15 cas de saignements spontanés (8 intracrâniens, 13 avec cofacteurs ; PMID 16050865), tandis que 18 ECR en monothérapie (n=1 985) sont rassurants sur l'hémostase (PMID 21923430). Une cohorte utilisant la lactone diterpénique de ginkgo (GM, distincte de l'extrait oral OTC) ne note pas d'excès d'effets indésirables (PMID 41281275).",
  "clinical_evidence_en": "Direct human trials remain sparse. In a single-dose crossover study (n=10 healthy men), 120 mg Ginkgo plus 75 mg clopidogrel did not significantly enhance platelet inhibition, though Ginkgo prolonged bleeding time with cilostazol (PMID 17010102). A retrospective hospital study (2,647 prescriptions) identified clopidogrel (2.61%) among top interacting drugs linked to bleeding (overall OR 1.08; p<0.001) and abnormal coagulation (OR 1.49), though confounding precludes causality (PMID 40198642). Case literature documents 15 spontaneous bleeds (8 intracranial; 13 with cofactors; PMID 16050865), whereas an 18-RCT meta-analysis of monotherapy (n=1,985) found no clinically relevant hemostatic shift (PMID 21923430). A cohort adding ginkgo diterpene lactone meglumine (GM, distinct from oral OTC leaf extract) noted no excess adverse events (PMID 41281275).",
  "guidance_fr": "Discussion indispensable avec le médecin prescripteur ou le pharmacien avant toute prise ou arrêt. Éviter l'automédication par Ginkgo biloba (extraits concentrés, gélules ou ampoules) sous clopidogrel, en particulier en cas d'antécédent hémorragique, d'ulcère digestif, d'âge avancé ou de bithérapie antiplaquettaire/anticoagulante. Ne jamais interrompre le clopidogrel sans avis médical. Signaler tout complément de Ginkgo avant une chirurgie ou un soin dentaire afin que l'équipe médicale évalue la conduite à tenir. Consulter en urgence devant tout signe de saignement inhabituel (hématomes étendus, épistaxis persistante, selles noires, urines rouges, céphalées brutales).",
  "guidance_en": "Discuss strictly with your prescribing physician or pharmacist before starting or stopping any product. Avoid unsupervised over-the-counter Ginkgo biloba supplements while taking prescription clopidogrel, especially with bleeding history, peptic ulcer disease, older age, or concurrent antiplatelet/anticoagulant therapy. Never stop clopidogrel without medical advice. Disclose any Ginkgo product prior to surgery or dental procedures so clinicians can advise on management. Seek urgent medical evaluation for unusual bleeding signs (extensive bruising, persistent nosebleeds, black stools, hematuria, or sudden severe headache).",
  "pmids": [
    "40198642",
    "17010102",
    "27487816",
    "15608563",
    "21923430",
    "16050865",
    "31471773",
    "41281275"
  ],
  "refs": [
    {
      "label": "PLoS One (2025): Ginkgo biloba drug interactions, bleeding risk & coagulation",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40198642/"
    },
    {
      "label": "Br J Clin Pharmacol (2007): Ginkgo biloba + clopidogrel/cilostazol crossover study",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17010102/"
    },
    {
      "label": "Phytother Res (2016): Ginkgo biloba & clopidogrel pharmacokinetics in rats",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27487816/"
    },
    {
      "label": "Pharmacogenetics (2004): Ginkgo biloba CYP2C19 induction with omeprazole",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15608563/"
    },
    {
      "label": "Pharmacotherapy (2011): Meta-analysis of standardized Ginkgo extract & bleeding",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21923430/"
    },
    {
      "label": "NCCIH (NIH): Ginkgo safety & drug interactions overview",
      "url": "https://www.nccih.nih.gov/health/ginkgo"
    }
  ]
}
```