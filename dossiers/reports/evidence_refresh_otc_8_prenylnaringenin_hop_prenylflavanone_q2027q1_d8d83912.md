<!-- task_key=evidence_refresh:otc:8_prenylnaringenin_hop_prenylflavanone:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Evidence Refresh Summary (2024–2026 Watch)

**Verdict:** `CONFIRMED` — **Tier 3** remains appropriate for **8-Prenylnaringenin (Hop Prenylflavanone)** (OTC).

The pre-fetched 2024–2026 PubMed query hit HTTP 429, so live NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) queries were executed across 2024–2027 (plus synonym/clinical checks for `8-PN`, `Lifenol`, and `Humulus lupulus`), alongside targeted web searches for FDA, EFSA, EMA, ANSES, and BfR safety actions.

### Key New Evidence (Added to `new_pmids`)

- **PMID 43082332** (*Clin Pract*, Nov 2026 — LIBIRTY study): Prospective, single-center, **non-comparative observational** study in 33 postmenopausal women (45–65 y) given a multicomponent hop (8-PN) + *Cimicifuga* supplement (Libicare® Meno) for 12 weeks. Cervantes short-form (C-SF) score fell from 41.13 ± 20.2 to 33.70 ± 18.6 at week 12 (`p = 0.046`), mood VAS fell from 5.18 ± 2.7 to 3.30 ± 1.9 (`p < 0.001`), and plasma vitamin D rose from 26.57 ± 8.22 to 32.75 ± 5.65 ng/mL; no serious adverse events occurred (51.5% satisfied/very satisfied). Because it is open-label, uncontrolled, small, and multi-ingredient, it does not isolate 8-PN efficacy or justify a tier upgrade.
- **PMID 39793946** (*Food Chem Toxicol*, Feb 2025): Female-physiology physiologically based kinetic (PBK) model predicting low-nanomolar blood and target-tissue concentrations of 8-PN and isoxanthohumol (iXN) after realistic dietary supplementation. Serves as the foundational companion to the already-cited 2026 microbiome-competent PBK study (PMID 41807782).
- **PMID 42075987** (*Molecules*, Apr 2026, Review): Synthesizes gut-microbiota conversion of iXN into 8-PN, antioxidant/microbiome interactions, and ongoing safety and therapeutic research gaps.
- **PMID 41735208** (*Curr Med Chem*, Aug 2026, Systematic Review): Broad review of phytoestrogens (including *Humulus lupulus* L.) in age-related disorders, emphasizing potential benefits in estrogen-deficient states alongside context-dependent estrogenic risks.

### Supporting Preclinical, In Vitro & Regulatory Context

- **No new standalone human RCT** replicated or surpassed the 2023 1-year osteopenia trial already cited (PMID 37375599; +1.8 ± 0.4% total body BMD vs. baseline, +1.0 ± 0.6% vs. placebo `p = 0.08`, responder OR 2.41 for ≥1% gain `p < 0.05`).
- **Preclinical/mechanistic updates (not sufficient to shift clinical tier):**
  - *Vascular:* PMID 41571201 (*Biochem Pharmacol*, Apr 2026) — GPER-mediated eNOS/NO activation and attenuated Angiotensin II-induced endothelial dysfunction in mice.
  - *Neuroprotection:* PMID 40344590 (*Phytother Res*, May 2025) — single-dose 8-PN (1–2 mg/kg) mitigated LPS-induced behavioral deficits and lipid peroxidation in female mice (hippocampal BDNF increased at 2 mg/kg).
  - *Metabolic:* PMID 40777815 (*J Clin Biochem Nutr*, Jul 2025) — 8-PN reduced weight gain and hepatic steatosis in high-fat diet-fed male mice via adiponectin/AMPK signaling.
  - *Receptor/toxicology context:* PMID 39667420 (*Chem Biol Interact*, Jan 2025) evaluated ER-α transactivation/antagonism across flavonoids (6-PN, unlike 8-PN, displayed antagonistic activity vs. naringenin in that assay); PMID 38597376 (*Endocr Res*, 2024) noted high-concentration cytotoxicity and a tendency toward micronuclei formation in HepG2/H4IIE hepatoma cells for 8-PN, tartrazine, and 17β-estradiol; PMID 38126727 (*Int J Toxicol*, Feb 2024) flagged 8-PN as a constituent of estrogenic concern in cosmetic formulations while finding current cosmetic uses safe when non-sensitizing.
- **Regulatory/safety alerts:** No new 2024–2026 recalls, hepatotoxicity alerts, or restrictions specifically targeting 8-PN or standardized hop extracts were identified from FDA, EFSA, EMA, ANSES, or BfR.

### Conclusion

Existing **Tier 3** classification and `current_pmids` (including PMIDs 37375599 and 41807782) accurately reflect the current human clinical and toxicokinetic evidence base. Four newly verified 2025–2026 PMIDs are returned to keep the watch log current.

```json
{
  "new_pmids": [
    "43082332",
    "39793946",
    "42075987",
    "41735208"
  ]
}
```