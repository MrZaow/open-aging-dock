<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_cysteamine_bitartrate | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Cysteamine Bitartrate (OTC × Rx)

**Classification:** `NEUTRAL` — Severity `1/4` (no direct drug–drug interaction documented; compatible standard co-therapy in nephropathic cystinosis, with disease- and formulation-level precautions).

### 1. Direct Regulatory & Labeling Findings
Official FDA prescribing information on DailyMed explicitly permits coadministration of vitamin D with both marketed oral cysteamine bitartrate formulations:
- **PROCYSBI (delayed-release, set ID `d3a3ec28-f746-463a-bb92-3bc8826db09e`, June 2026):** Section 7.3 states PROCYSBI *"can be administered with other electrolyte and mineral replacements necessary for management of Fanconi syndrome, as well as vitamin D and thyroid hormone."*
- **CYSTAGON (immediate-release, set ID `f495b76d-96c6-48e5-8fa3-30a4336628eb`, August 2021):** States *"None have been described"* under Drug Interactions and confirms coadministration with electrolyte/mineral replacements, vitamin D, and thyroid hormone.

### 2. Pharmacokinetic & Metabolic Assessment
- **CYP450 enzymes:** Per PROCYSBI Section 12.3, an in vitro study indicates cysteamine bitartrate does **not** inhibit `CYP1A2`, `CYP2A6`, `CYP2B6`, `CYP2C8`, `CYP2C9`, `CYP2C19`, `CYP2D6`, `CYP2E1`, or `CYP3A4`, indicating low potential to alter other drugs via these enzymes. Vitamin D3 (cholecalciferol) is activated primarily by hepatic `CYP2R1` (25-hydroxylase) and renal 1α-hydroxylase, and inactivated by `CYP24A1` (Christakos et al., PMID 26681795). No evidence shows cysteamine modulates these enzymes or `VDR/RXR` signaling.
- **Absorption & gastric pH (indirect caveat):** Pure vitamin D3 is lipophilic and non-alkaline, with no documented chelation or gastric pH effect on cysteamine. However, **co-prescribed alkalinizing agents** (bicarbonate or carbonate) raise gastric pH and may cause premature cysteamine release from enteric-coated PROCYSBI, increasing WBC cystine (Section 7.1). In healthy subjects (n=20), a meal 30 minutes after intact PROCYSBI reduced Cmax by 34% and AUC0–t by 32% versus a meal 2 hours post-dose (Section 12.3). Separating fat-soluble vitamin D3 into another meal avoids interfering with PROCYSBI absorption.

### 3. Pharmacodynamic Context & Human Clinical Evidence
- **No direct DDI trial:** No randomized trial tests vitamin D3 versus placebo for a PK/PD interaction with cysteamine. International consensus guidance treats vitamin D as supportive care alongside cysteamine (Hohenfellner et al., PMID 42298212; Emma et al., PMID 25165189).
- **Complementary, not proven synergy:** Cysteamine delays most systemic complications of cystinosis **except** renal Fanconi syndrome (Hohenfellner et al., PMID 31177550). Virtually all patients with classical nephropathic cystinosis develop cystinosis metabolic bone disease (CMBD). In the NIH cohort (n=30, age 5–44 y; 60% CKD G1–G4, 40% transplanted), 46% had low bone mass, 27% long-bone fractures, and 32% incidental vertebral fractures (Florenzano et al., PMID 29905968).
- **Native vs. active vitamin D:** In a multicenter study (n=103, 61% children, CKD stages 1–5D/T; Lahring et al., PMID 39049782), skeletal complications affected two-thirds of patients (5-fold higher risk in adults), and serum phosphate correlated with eGFR, combined phosphate plus active vitamin D therapy, and native vitamin D supplementation. Consistent with rickets guidance (Haffner et al., PMID 35352187), maintaining normal 25(OH)D3 does not substitute for active vitamin D plus phosphate when indicated. Haffner et al. (PMID 35011732) note that whether vitamin D improves muscle wasting and CMBD *"remains to be proven,"* supporting `NEUTRAL` rather than `SYNERGY`.
- **Background drug warning:** PROCYSBI carries a warning (Section 5.1) for Ehlers-Danlos-like skin and bone lesions requiring dose reduction, independent of vitamin D3.

### 4. Physician/Pharmacist Discussion Points
- Confirm any OTC vitamin D3 use or changes with the prescribing physician or pharmacist—especially alongside active vitamin D, phosphate, calcium, or bicarbonate.
- Routine monitoring covers `25(OH)D`, calcium, phosphate, alkaline phosphatase, PTH, and urinary calcium (PMID 31177550; PMID 35352187).
- Observe the labeled PROCYSBI fasting window (≥2 h before, ≥30 min after) and take before or 1 hour after bicarbonate- or carbonate-containing medications per labeling; take vitamin D3 with a separate meal if preferred.

```json
{
  "id": "vitamin_d3_plus_cysteamine_bitartrate",
  "pair_a": "Vitamin D3",
  "pair_b": "Cysteamine Bitartrate",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Bitartrate de cystéamine",
  "name_en": "Vitamin D3 + Cysteamine Bitartrate",
  "subtitle_fr": "Aucune interaction directe documentée ; co-administration autorisée dans les notices FDA, avec suivi minéral et horaire adapté.",
  "subtitle_en": "No direct interaction documented; coadministration permitted in FDA labels, with mineral monitoring and formulation timing.",
  "verdict_fr": "Compatibilité clinique (aucune interaction directe connue, sévérité 1/4). Aucune interaction pharmacocinétique ou pharmacodynamique défavorable n'est documentée entre la vitamine D3 (cholécalciférol) et le bitartrate de cystéamine. Les notices officielles FDA de PROCYSBI (libération retardée) et CYSTAGON (libération immédiate) autorisent explicitement leur administration conjointe dans la cystinose néphropathique. La vitamine D3 soutient le statut en 25(OH)D mais ne potentialise pas directement la déplétion en cystine et ne remplace pas la vitamine D active lorsqu'elle est indiquée.",
  "verdict_en": "Clinically compatible (no direct interaction known, severity 1/4). No adverse pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and cysteamine bitartrate. Official FDA prescribing labels for PROCYSBI (delayed-release) and CYSTAGON (immediate-release) explicitly permit coadministration in nephropathic cystinosis. Vitamin D3 supports 25(OH)D status without directly potentiating lysosomal cystine depletion or replacing active vitamin D when clinically required.",
  "mechanism_fr": "Les voies métaboliques sont distinctes. Selon la notice FDA de PROCYSBI, le bitartrate de cystéamine n'inhibe pas in vitro les principaux cytochromes P450 testés (CYP1A2, CYP2A6, CYP2B6, CYP2C8, CYP2C9, CYP2C19, CYP2D6, CYP2E1 et CYP3A4), indiquant un faible risque d'interaction métabolique. La vitamine D3 est activée par la 25-hydroxylase hépatique (CYP2R1) puis la 1α-hydroxylase rénale, et catabolisée par CYP24A1. Aucun mécanisme connu d'inhibition de ces enzymes ou de chélation par la vitamine D3 seule n'est décrit. En revanche, les sels alcalinisants (bicarbonate/carbonate) souvent co-prescrits augmentent le pH gastrique et peuvent provoquer une libération prématurée de PROCYSBI.",
  "mechanism_en": "Metabolic pathways are largely distinct. Per the FDA PROCYSBI label, cysteamine bitartrate does not inhibit major CYP enzymes in vitro (CYP1A2, CYP2A6, CYP2B6, CYP2C8, CYP2C9, CYP2C19, CYP2D6, CYP2E1, and CYP3A4), indicating low potential for CYP-mediated drug interactions. Vitamin D3 undergoes hepatic 25-hydroxylation (CYP2R1) and renal 1α-hydroxylation, with catabolism via CYP24A1; no direct inhibition of these enzymes or chelation by vitamin D3 alone is documented. However, co-prescribed alkalinizing agents (bicarbonate/carbonate) elevate gastric pH and can trigger premature cysteamine release from delayed-release PROCYSBI.",
  "clinical_evidence_fr": "Aucun essai dédié n'a testé une interaction vitamine D3–cystéamine ; les preuves reposent sur les notices FDA et les cohortes/consensus cliniques en cystinose. Les notices PROCYSBI et CYSTAGON confirment la co-administration avec la vitamine D et les minéraux du syndrome de Fanconi. La cystéamine ne prévient pas le syndrome de Fanconi rénal, qui entraîne une maladie osseuse métabolique (CMBD) : dans la cohorte NIH (n=30), 46 % présentaient une faible masse osseuse et 32 % des fractures vertébrales fortuites (PMID 29905968). Dans une étude multicentrique (n=103, PMID 39049782), la phosphatémie était associée à la supplémentation en vitamine D native et au traitement combiné phosphate/vitamine D active. L'effet propre de la vitamine D sur la myopathie de la cystinose reste à démontrer (PMID 35011732).",
  "clinical_evidence_en": "No dedicated DDI trial has evaluated vitamin D3 plus cysteamine; evidence derives from FDA labels and cystinosis cohorts and consensus guidelines. Both PROCYSBI and CYSTAGON labels explicitly allow coadministration with vitamin D and Fanconi syndrome replacements. Cysteamine does not prevent renal Fanconi syndrome, driving cystinosis metabolic bone disease (CMBD): in the NIH cohort (n=30), 46% had low bone mass and 32% had incidental vertebral fractures (PMID 29905968). In a multicenter study (n=103, PMID 39049782), serum phosphate was associated with native vitamin D supplementation and combined phosphate plus active vitamin D therapy. Whether vitamin D improves cystinosis-related muscle wasting remains to be proven (PMID 35011732).",
  "guidance_fr": "Toute prise ou modification de vitamine D3 en vente libre doit être discutée avec le médecin prescripteur ou le pharmacien (ne jamais adapter soi-même le traitement). En cas de cystinose, de syndrome de Fanconi ou d'insuffisance rénale chronique, un suivi biologique est habituel : 25(OH)D, calcium, phosphate, phosphatases alcalines, PTH et calciurie, notamment si de la vitamine D active ou du phosphate sont co-prescrits. Côté timing avec PROCYSBI (libération retardée), éviter de manger 2 h avant et 30 min après la prise (un repas à 30 min réduit la Cmax de 34 % et l'ASC de 32 %), donc prendre la vitamine D3 lors d'un repas séparé ; suivre aussi la notice pour les médicaments à base de bicarbonate ou carbonate (avant ou 1 h après). Signaler toute lésion cutanée ou osseuse inhabituelle sous cystéamine (syndrome pseudo-Ehlers-Danlos).",
  "guidance_en": "Discuss starting or adjusting OTC vitamin D3 with the prescribing physician or pharmacist before making any changes. In cystinosis, Fanconi syndrome, or chronic kidney disease, clinicians typically monitor 25(OH)D, calcium, phosphate, alkaline phosphatase, PTH, and urinary calcium—especially when active vitamin D or phosphate salts are co-prescribed. For delayed-release PROCYSBI, maintain the fasting window (2 hours before and 30 minutes after dosing; a meal 30 minutes post-dose lowered Cmax by 34% and AUC by 32%), so take fat-soluble vitamin D3 with a separate meal. Separate PROCYSBI from bicarbonate- or carbonate-containing medications (before or 1 hour after per labeling), and promptly report skin or bone lesions under cysteamine (Ehlers-Danlos-like syndrome warning).",
  "pmids": [
    "42298212",
    "39049782",
    "35011732",
    "31177550",
    "29905968",
    "25165189",
    "26681795",
    "35352187"
  ],
  "refs": [
    {
      "label": "FDA DailyMed - PROCYSBI (cysteamine bitartrate delayed-release) prescribing information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d3a3ec28-f746-463a-bb92-3bc8826db09e"
    },
    {
      "label": "FDA DailyMed - CYSTAGON (cysteamine bitartrate immediate-release) prescribing information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=f495b76d-96c6-48e5-8fa3-30a4336628eb"
    },
    {
      "label": "Hohenfellner et al., Nat Rev Nephrol 2026 - Cystinosis practice recommendations (PMID 42298212)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42298212/"
    },
    {
      "label": "Lahring et al., J Clin Endocrinol Metab 2025 - CMBD across CKD stages (PMID 39049782)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39049782/"
    },
    {
      "label": "Haffner et al., Cells 2022 - Muscle and bone impairment in cystinosis (PMID 35011732)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35011732/"
    },
    {
      "label": "Hohenfellner et al., J Inherit Metab Dis 2019 - Bone disease statement (PMID 31177550)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31177550/"
    }
  ]
}
```