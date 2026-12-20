<!-- task_key=pk_cmax_audit:rock2_GRAS_31410 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Vat Green 1 (`GRAS_31410`) -> ROCK2 (`rock2_GRAS_31410`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Chemical Identity, Regulatory Status, and Human PK Gaps
- **Compound Identity**: Despite its `OTC/Nutra` label (`GRAS_31410`), PubChem (`CID 31410`, InChIKey `JXUKQCUPTNLTCS-UHFFFAOYSA-N`) identifies `16,17-Dimethoxydinaphtho[1,2,3-cd:3',2',1'-lm]perylene-5,10-dione` as **Vat Green 1** (*Caledon Jade Green*, *Dimethoxyviolanthrone*)—an industrial textile anthraquinone vat dye, not a human nutraceutical or drug.
- **Regulatory & Clinical Status**: **OpenFDA returned not found** across all queried synonyms; **ClinicalTrials.gov returned `0` trials** (`ctgov_all=0`).
- **Human PK (`%F`, `Cmax`, `fu`, BBB)**: **Zero human or mammalian pharmacokinetic, oral `%F`, plasma `Cmax`, protein binding (`fu`), or BBB/CSF data** exist in EuropePMC. All `17` EuropePMC hits for `"Vat Green 1" OR "Caledon Jade Green"` address wastewater dye remediation (`PMID:37064274`, `PMID:37156159`, `PMID:24362989`) or aquatic ecotoxicity (`PMID:31840123`, `PMID:38179002`).
- **Physicochemical Profile**: PubChem reports `MW 516.5`, **`XLogP = 8`**, `TPSA = 52.6 Å²`, `HBD = 0`, `HBA = 4` (ChEMBL `CHEMBL136987` lists `MW 488.50`, `ALogP 7.57`, `PSA 74.60 Å²`, `1` Ro5 violation, **`QED 0.17`**), consistent with a practically water-insoluble vat pigment incapable of achieving meaningful oral unbound systemic exposure.

## 2. ChEMBL Bioactivity and Safety Context
- **ChEMBL (`CHEMBL136987`)**: `max_phase=null`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`. Only `1` bioactivity record exists (`Bcl-2` HL-60 Bak-Bh3 assay: *Inactive*). Zero `ROCK2` bioactivity; docking `-11.22 kcal/mol` (`md_verdict: null`).
- **Safety**: Textile effluent containing untreated dyes caused oxidative stress and hematological/hepatic/gill histopathology in freshwater fish (`PMID:38179002`), and anthraquinone vat dyes are poorly biodegradable environmental pollutants (`PMID:37064274`, `PMID:31840123`).

## 3. Audit Conclusion
- Industrial vat dye with extreme lipophilicity (`XLogP 8.0`), zero clinical development, zero human PK, and zero ROCK2 potency; classified as `PK_LOW_EXPOSURE`.