<!-- task_key=pk_cmax_audit:nlrp3_OTCC_11524866 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical Pharmacokinetics Audit: Erinacerin A (`nlrp3_OTCC_11524866`)

### 1. Candidate & Physicochemical Profile
- **Compound**: Erinacerin A (CAS `870193-54-7`, PubChem CID `11524866`, InChIKey `VSETXQQLPHMGQF-UHFFFAOYSA-N`)
- **Structure / Class**: Racemic geranyl-derived isoindolin-1-one (phthalimidine) alkaloid isolated from *Hericium erinaceus* (Lion's Mane mushroom) fruiting bodies (PMID `16141599`, `24833262`, `25288148`, `28557446`).
- **Properties (PubChem)**: Formula `C27H31NO4`, MW `433.5 g/mol`, `XLogP = 4.6`, `TPSA = 55.8 Å²`, `HBD = 0`, `HBA = 4`, `RotatableBonds = 7`.
- **Regulatory & Database Status**: No FDA/EMA drug label; no ChEMBL compound record (`0` matches by InChIKey); `0` PubChem BioAssays.

---

### 2. Human Oral Dosing, Bioavailability (%F), Plasma Cmax & BBB Penetration
| PK Parameter | Verified Data for Erinacerin A | Context / Closest Analogue |
| :--- | :--- | :--- |
| **Approved / Clinical Oral Dose** | **None / N/A** (not dosed as an isolated entity; only present as an unstandardized minor constituent in OTC *Hericium erinaceus* mushroom products) | OTC Lion's Mane trials dose whole mycelium/fruiting body extracts (e.g., `NCT04065061` for 49 weeks) |
| **Oral Bioavailability (`%F`)** | **Unknown / Not determined** in humans or animals | Structurally distinct diterpenoid *erinacine A* has rat `%F ≈ 24.39%` (PMID `34361662`); not directly transferable to isoindolinone Erinacerin A |
| **Plasma Protein Binding (`fu`)** | **Unknown / Not determined** | High lipophilicity (`XLogP 4.6`) predicts high plasma protein binding (`low fu`) |
| **Human Peak Plasma `Cmax` (Total & Unbound)** | **Unknown / Unmeasured** (no human or animal PK studies exist for Erinacerin A) | Trace natural abundance in fruiting bodies precludes achieving high systemic `Cmax` via standard OTC dietary intake |
| **Half-life (`t1/2`)** | **Unknown / Not determined** | Erinacine A (cyathin analogue) clears rapidly in pigs (`T1/2β ≈ 20.85 min`) |
| **BBB Penetration** | **Unmeasured in vivo** | Physicochemical properties (`MW 433.5`, `TPSA 55.8 Å²`, `HBD 0`, `XLogP 4.6`) are compatible with passive membrane/BBB permeability, though extensive plasma protein binding and first-pass metabolism would limit unbound brain concentration (`Cbrain,u`) |

---

### 3. Target Potency Comparison & ClinicalTrials.gov Review
- **NLRP3 Potency Gap**: Although consensus docking yielded `-9.409 kcal/mol` against NLRP3 (`NACHT, LRR and PYD domains-containing protein 3`), there is **no experimentally measured IC50, Ki, or Kd** for Erinacerin A on NLRP3 in PubMed, ChEMBL, or PubChem BioAssays. Related isoindolin-1-ones from *H. erinaceus* (erinacerins C–L) exhibit only micromolar in vitro activity on unrelated targets (e.g., α-glucosidase IC50 `5.3–145.1 μM`, PMID `25565282`).
- **PK/PD Feasibility**: Without a standardized isolated dose, measured `%F`, or quantified unbound human plasma `Cmax`, chronic NLRP3 engagement in humans cannot be verified and is plausibly unattainable from trace OTC mushroom intake.
- **ClinicalTrials.gov (`clinical_trials_count = 0` for Erinacerin A)**: No trials evaluate isolated Erinacerin A. Whole *Hericium erinaceus* supplement trials relevant to aging/neurocognition exist (`NCT04065061`: Erinacine A-enriched *H. erinaceus* mycelia in adults ≥50 years with cognition disorders in old age, n=68, completed; `NCT04428983`: Parkinson's disease non-motor symptoms; `NCT07405632`: cognitive functioning, completed), but none quantify Erinacerin A plasma levels or NLRP3 biomarkers.

---

### 4. Conclusion
**Verdict: `PK_LOW_EXPOSURE`**  
Erinacerin A has **no human (or animal) pharmacokinetic characterization** (`dose`, `%F`, `fu`, `Cmax`, and `t1/2` are all unknown), no experimentally validated NLRP3 IC50, and is only ingested at unstandardized trace levels within OTC *Hericium erinaceus* supplements. While no compound-specific human safety block is documented, systemic unbound exposure is unquantified and unlikely to sustain meaningful chronic NLRP3 target coverage.