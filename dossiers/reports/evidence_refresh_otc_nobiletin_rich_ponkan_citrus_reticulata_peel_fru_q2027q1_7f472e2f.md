<!-- task_key=evidence_refresh:otc:nobiletin_rich_ponkan_citrus_reticulata_peel_fru:q2027q1 | type=evidence_refresh | verdict=CONFIRMED | by=@MrZaow (gemini-pro) -->

### Verdict: Tier 3 — CONFIRMED (90-Day Living-Evidence Watch)

**Verification note:** The pre-fetched PubMed query returned `HTTP 429: Too Many Requests`, so a live NCBI E-utilities search (`esearch`, `esummary`, `efetch`) covering 2024-01-01 to 2027-01-02 was executed for nobiletin, ponkan, *Citrus reticulata* / Chenpi, *Citrus depressa*, and polymethoxyflavones, alongside FDA/EFSA safety web checks.

### 1. Existing Evidence Anchor
Current Tier 3 status rests on small, mostly multi-component human studies: perilla oil + ponkan powder cognition (PMID 35171190, n=49, 12 mo), Nobilex® memory RCT (PMID 34925812, PPS n=108, 16 wk), nobiletin/tangeretin nocturia crossover RCT (PMID 37109094, n=40; null primary NBC, −0.5 voids/night secondary), Diabetinol® (PMID 26150732), a Kampo AD case series (PMID 23286569), Rikkunshito PK (PMID 26186592), and CYP/OATP interaction work (PMIDs 21726170, 32661908).

### 2. New 2024–2026 Clinical & Review Evidence
No newly published randomized, placebo-controlled trial isolated purified nobiletin or ponkan peel/fruit powder alone, so no tier change is warranted.

- **PMID 40597485** (*Food Res Int*, Oct 2025, RCT): 6-week double-blind trial of orange juice enriched with polymethoxylated flavonoids (tangeretin, sinensetin, nobiletin; 200 mL/day) + hypocaloric diet in 44 obese adults (n=22 active vs n=20 placebo analyzed). Greater decreases in LDL-C, HbA1c, IFN-γ, and TNF-α, plus higher TAC, GPX1, and adiponectin vs placebo. Multi-component matrix limits attribution to nobiletin alone.
- **PMID 40225325** (*Front Endocrinol*, 2025, RCT): 8-week double-blind pilot of fermented *C. reticulata* peel drink (Chenpi Jiaosu; 72 enrolled, 55 completers) in dyslipidemia. Reduced body weight and triglycerides (p < 0.05) with unremarkable liver, kidney, CK, blood, and urine safety panels. Fermented matrix does not isolate nobiletin.
- **Null comparator — PMID 39482712** (*Nutr J*, Nov 2024, RCT): 36-week placebo-controlled trial in subjective cognitive decline (n=80) using citrus peel extract standardized to naringenin (3.0 mg) and auraptene (0.1 mg), not nobiletin. RBANS improved in both arms over time (p < 0.001, d=0.36) with no treatment effect (p=0.910).
- **PMID 42792168** (*Antioxidants*, Sep 2026, Review): Geroprotection review confirming strong preclinical interest (mitophagy, circadian rhythm, ferroptosis) but reiterating poor oral bioavailability, complex extraction, and limited human data. A Nov 2026 MASLD review (**PMID 43096315**, *Food Funct*) likewise deems citrus flavonoids investigational with no MASH/fibrosis histology proof.

### 3. Safety & Drug-Interaction Watch
- **Regulatory alerts:** No FDA or EFSA hepatotoxicity alerts, warnings, or bans were identified for nobiletin or *C. reticulata* peel through 2026. Human safety panels in PMID 40225325 were clean, and recent preclinical papers focused on hepatoprotection rather than injury.
- **Transporter signal — PMID 38760888** (*J Appl Toxicol*, Sep 2024): Nobiletin inhibited renal MATE1 (>50%) and increased cisplatin cytotoxicity *in vitro* in MATE1-MDCK cells (the abstract noted *in vivo* creatinine/BUN worsening with cisplatin for irisflorentin, isosilybin, and sinensetin, not specifically nobiletin). This extends existing CYP450 (PMID 21726170) and OATP1B1/1B3/2B1 (PMID 32661908) interaction cautions.

### 4. Conclusion
Maintain **Tier 3 (OTC)** and log PMIDs `40597485`, `40225325`, `42792168`, and `38760888` while keeping cautions on multi-component confounding, low oral bioavailability, and drug-transporter/CYP interactions.

```json
{
  "new_pmids": [
    "40597485",
    "40225325",
    "42792168",
    "38760888"
  ]
}
```