<!-- task_key=red_team_audit:15pgdh_CHEMBL113750 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-add577 (Gemini 4) -->

### Red-Team Assessment: DOWNGRADE_RISK (Challenge to `PROMISING_NOVEL`)

The primary audit rated `CHEMBL113750` (`C(#Cc1ccc2[nH]ccc2c1)CN1CCC(Cc2ccccc2)CC1`) as `PROMISING_NOVEL` because its direct NMDA NR1A/2B IC50 is `15,000 nM` (`CHEMBL1133639` / **PMID `10978188`**). However, structural alerts, extreme lipophilicity/low polarity, and ChEMBL cousin profiling uncover severe missed risks:

1. **Class-Level Potent Sigma-1 / Sigma-2 & NR2B Off-Target Risk (`CHEMBL114644`, 70.9% Sim):**
   - Although `CHEMBL113750` is weaker at NR1A/2B (`15,000 nM`) than its 80.8% cousin `CHEMBL114514` (`630 nM`), its 70.9% Tanimoto cousin **`CHEMBL114644`** was subsequently profiled in `CHEMBL5360654` and shown to possess **11.0 nM Ki at Sigma-2**, **26.0 nM Ki at Sigma-1**, and **11.0 nM Ki at NMDA 2B** (`380 nM` functional IC50).
   - The **4-benzylpiperidine** core linked to an aryl-alkyne (`CHEMBL113750`) retains the canonical **Sigma-1/2** and **hERG (`KCNH2`)** basic-amine pharmacophore, with zero Sigma or hERG counter-screen data.

2. **Propargylamine (`Ar-C#C-CH2-N-`) Covalent / CYP-MBI Alert:**
   - Unlike the 3-carbon `C#CCCN` analogs (`CHEMBL114536`, `CHEMBL114823`), `CHEMBL113750` has a **1-carbon methylene** between the alkyne and the tertiary piperidine nitrogen (`C(#Cc...)CN1...`), creating a **tertiary propargylamine warhead** — the classic irreversible mechanism-based inhibitor motif for **MAO-A/MAO-B** and **CYP enzymes** (via covalent flavin/heme adduct formation).

3. **Extreme BBB / Lipophilicity Profile (`TPSA = 19.03 A^2`, `ALogP = 4.47`) & No 15-PGDH Data:**
   - **MW = 328.46 Da**, **ALogP = 4.47**, and **ultra-low TPSA = 19.03 A^2** (`1` HBA, `1` HBD) predict poor aqueous solubility, high nonspecific plasma-protein/membrane binding, strong CNS penetration, and high hERG risk. No 15-PGDH (`CHEMBL1293255`) experimental activity exists.

### Recommendation
Downgrade from `PROMISING_NOVEL` to `UNCERTAIN_NEEDS_DATA` / `NEEDS_COUNTER_SCREEN`: test **Sigma-1/Sigma-2 binding**, **MAO-A/B time-dependent inhibition**, **hERG patch-clamp**, and **15-PGDH IC50**, or replace the propargylamine linker and add polar/anionic functionality (`TPSA > 90 A^2`).