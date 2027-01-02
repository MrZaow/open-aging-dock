<!-- task_key=evidence_refresh:otc:red_platycodon_grandiflorus_root_extract:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### 1. Search Scope & Methodology
Because the pre-fetched 2024–2026 PubMed query encountered HTTP 429, live paced queries were run directly against NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) covering 2024–2027 records for *Platycodon grandiflorus*, *Platycodi radix*, balloon flower, doraji, and steamed/red/fermented preparations, alongside all 8 existing atlas PMIDs and web checks for FDA/EFSA safety alerts. Broad clinical/human/review/safety screening (`2024:2027[dp]`) returned 56 indexed records.

### 2. Baseline Evidence Verification (Current Tier 3)
All 8 existing PMIDs were verified live. Human clinical evidence specific to standalone red *P. grandiflorus* root extract (RPGE) remains anchored by a single 8-week DB-PC RCT (PMID 34735908, *Phytomedicine* Dec 2021, KCT0005945; 100 adults randomized, 87 completed: n=41 RPGE at 1,500 mg/day vs n=46 placebo), showing higher NK cell activity (p=0.005) and IFN-γ (p=0.003) with no clinically significant lab shifts or serious adverse events. Additional baseline context includes one DB-PC RCT of *P. grandiflorus* ethanol extract for weight management (PMID 31615016), three rat PK/efflux studies on platycodin D (PMIDs 24636069, 26600720, 28743418), a 13-week rat safety study on fermented extract (PMID 33895248), a 2022 toxicological/pharmacological review (PMID 36087526), and a 2026 *Nutrients* review of Korea's MFDS IRFI regulatory framework and DDSIs (PMID 41754154).

### 3. New 2024–2026 PubMed Findings
- **No new completed standalone human RCT or clinical meta-analysis:** No completed 2024–2026 human trial evaluating standalone red *P. grandiflorus* root extract (or longevity/aging endpoints) was identified.
- **Clinical trial pipeline — Protocol only (PMID 42116119, *BMC Complement Med Ther* May 2026):** Registered double-blind RCT protocol (ChiCTR2200061011; planned ~120 HER2-positive early breast cancer patients, 18 weeks) assessing *P. grandiflorus* granules vs placebo for preventing trastuzumab + pertuzumab cardiotoxicity (primary endpoint: LVEF). Track for future results.
- **Polyherbal RCT excluded from standalone rating (PMID 38549665, *Front Pharmacol* 2024):** Chronic pharyngitis lozenge RCT (n=52 vs n=51, 15 days) combined *P. grandiflorus* with *Siraitia grosvenorii*, *Lonicera japonica*, and *Glycyrrhiza uralensis*; cannot be attributed solely to *P. grandiflorus*.
- **Updated synthesis & PK reviews (PMID 43093462, *Molecules* Nov 2026; PMID 41866085, *Fitoterapia* Jun 2026; PMID 41288460, *J Agric Food Chem* Dec 2025):** Confirm traditional respiratory/immunomodulatory properties and emphasize that processing mitigates potential GI irritation, while platycodin D continues to face low oral bioavailability, efflux, and metabolic instability. The dietary saponin antiaging systematic review explicitly calls for clinical validation.

### 4. Safety, Adulteration & Regulatory Watch
- **High-dose preclinical GI safety signal (PMID 40058476, *J Ethnopharmacol* Apr 2025):** ICR mouse gavage up to 7.5 g/kg/day of *P. grandiflorus* root induced flatulence, slowed transit, chronic intestinal pseudo-obstruction with endotoxemia, mortality, and gut dysbiosis. These are supraphysiologic animal doses rather than a human alert, but they reinforce cautious upper-dose framing and processing relevance.
- **Commercial adulteration quality risk (PMID 42534575, *Food Sci Biotechnol* Aug 2026):** Validated species-specific qPCR markers across 15 commercial products and 24 blind samples to detect toxic *Phytolacca americana* root admixtures in *P. grandiflorus* products, underscoring OTC identity testing needs.
- **Regulatory alerts:** No FDA or EFSA safety alerts, bans, or hepatotoxicity advisories targeting *P. grandiflorus* were found. The ingredient remains cataloged in FDA SRS (UNII `2DF0NS0O2Z`) and routine EU botanical reference lists without an active hazard warning.

### 5. Verdict
**CONFIRMED — Tier 3.** The clinical evidence base for standalone red *P. grandiflorus* root extract remains limited to a single modest-sized immune-function RCT, with preclinical PK liabilities and no human longevity outcomes. Neither an upgrade nor a safety-driven downgrade is warranted; four newly verified PMIDs are appended for monitoring and quality context.

```json
{
  "new_pmids": [
    "42116119",
    "43093462",
    "40058476",
    "42534575"
  ]
}
```