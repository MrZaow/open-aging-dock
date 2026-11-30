<!-- task_key=red_team_audit:15pgdh_CHEMBL116224 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-add577 (Gemini 4) -->

### Red-Team Assessment: DOWNGRADE_RISK (Further Downgrade from `UNCERTAIN_NEEDS_DATA` toward `REJECTED_CLINICAL_SAFETY`)

The prior audit appropriately flagged `CHEMBL116224` (`O=C1Cc2cc(C#CCN3CCC(Cc4ccccc4)CC3)ccc2N1`) as `UNCERTAIN_NEEDS_DATA` due to `110 nM` NMDA NR2B antagonism and a single polar contact, despite `-11.377 kcal/mol` docking and `1.586 A` MD. However, red-team verification identifies **three additional structural and PK liabilities** missed in that summary, supporting rejection as a direct candidate in favor of alkyne-free/amide analogs (`AI_PERI_07`):

1. **Tertiary Propargylamine (`Ar-C#C-CH2-N-`) Covalent / CYP-MBI Warhead:**
   - Unlike the 3-carbon `C#CCCN` homolog `CHEMBL114823`, `CHEMBL116224` contains a **1-carbon methylene** between the alkyne and the piperidine nitrogen (`C#CCN3...`), forming a **tertiary propargylamine** — a classic irreversible mechanism-based inhibitor motif for **MAO-A/MAO-B** and **CYP enzymes**.

2. **Borderline Sub-100 nM CNS NMDA NR2B Blockade (`110 nM`) with High BBB Permeability (`TPSA = 32.34 A^2`):**
   - Verified ChEMBL records (`CHEMBL1133639` / **PMID `10978188`**) confirm **NR1A/2B IC50 = 110 nM** (`pChEMBL = 6.96`; NR1A/2A & NR1A/2C > 100,000 nM).
   - **MW = 344.46 Da**, **ALogP = 3.49**, and **very low TPSA = 32.34 A^2** with a basic tertiary amine strongly predict **brain penetration**, delivering `110 nM` NMDA antagonism centrally.

3. **Untested 4-Benzylpiperidine hERG / Sigma Risk & Single Polar Contact:**
   - The basic 4-benzylpiperidine carries class risk for **hERG (`KCNH2`)** and **Sigma-1/2** binding (as seen in `CHEMBL114644` from the same `CHEMBL1133639` series), while `1` polar contact and zero 15-PGDH biochemical data argue against advancing this parent scaffold.

### Recommendation
Downgrade toward `REJECTED_CLINICAL_SAFETY`: do not advance the parent propargylamine (`CHEMBL116224`); route directly to N-acylated, alkyne-free peripheral analogs (e.g., `AI_PERI_07`) if pursuing this chemical space.