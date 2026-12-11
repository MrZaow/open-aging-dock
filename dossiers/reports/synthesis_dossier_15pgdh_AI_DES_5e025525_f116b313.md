<!-- task_key=synthesis_dossier:15pgdh_AI_DES_5e025525 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Retrosynthesis & Wet-Lab Assay Dossier — `AI_DES_5e025525` (`PIP-AMIDE-ACID`)
### 1. Concise 2-Step Synthesis (All Commercial Building Blocks)
- **Verified Building Blocks**:
  - `3-(piperidin-2-yl)benzonitrile` (`CID 55251465`, **`CAS 1203798-00-8`**)
  - `2-(4-(methoxycarbonyl)phenyl)acetic acid` (`CID 10797879`, **`CAS 22744-12-3`**; or `4-(carboxymethyl)benzoic acid` `CAS 501-89-3` mono-esterified)
- **Route**:
  1. **Amide Coupling**: Couple `3-(piperidin-2-yl)benzonitrile` (`CAS 1203798-00-8`, 1.0 eq) + `2-(4-(methoxycarbonyl)phenyl)acetic acid` (`CAS 22744-12-3`, 1.05 eq) with `HATU` (1.2 eq), `DIPEA` (2.5 eq) in `DMF` (RT, 3 h).
  2. **Chemoselective Hydrolysis**: Hydrolyze the methyl ester with `LiOH*H2O` (2.5 eq) in `THF/H2O` at 0–20 C (keep mild to preserve the aryl nitrile `-CN`), acidify to pH 3, and resolve `(R)/(S)` enantiomers by chiral SFC if potent -> **`PIP-AMIDE-ACID`**.

### 2. Biochemical 15-PGDH Assay Protocol
- **Assay**: Recombinant human 15-PGDH (`3 nM`), `1 mM NAD+`, `20 uM PGE2` (`Ex 340 / Em 460 nm`) vs **`SW033291`**; run both enantiomers plus `AKR1C3` & `CYP2C9`/`UGT` checks.