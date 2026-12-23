<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL114849 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL114849` (`CHEMBL114849`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_SAFETY_BLOCK`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL114849` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `381608` | **Synonyms:** Neuro_000399, BDBM50470028, NSC668421, 4(1H)-Quinolinone, 6-(1-pyrrolidinyl)- 2-[3-(trifluoromethoxy)phenyl]-
- **InChIKey:** `IXOPCLABJYZIEL-UHFFFAOYSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits on synonym retry (primary query failed/retried)
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `374.36` Da | **ALogP:** `5.11` | **TPSA:** `45.59` A^2
- **HBD / HBA / RotB:** `1` / `4` / `3`
- **Lipinski Ro5 Violations:** `1` | **QED:** `0.6923`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** None (0)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Tubulin (bovine/purified) | IC50 | `=` | 720.0 nM | 6.14 | PMID:7932568 |
| Tubulin polymerization | Inhibition | `=` | 58.0 % | N/A | PMID:7932568 |
| NCI-60 Tumor Cell Panel (58 GI50 records; e.g., HL-60, K562, MDA-N, OVCAR-3, U-251, SR) | GI50 | `=` | 0.1 nM (min) to 26302.68 nM (max); SN12C 0.4102 nM, SF-539 0.1469 nM | N/A | ChEMBL1201862 |

## 4. PK Reachability & Safety Assessment
SAFETY BLOCK: Preclinical 2-phenyl-4-quinolone antimitotic antitumor agent (`NSC-668421` / `NSC668421`, CID 381608) reported in PMID:7932568. ChEMBL records 60 bioactivities: direct Tubulin inhibition (IC50 = 720.0 nM, 58.0% inhibition) and 58 NCI-60 human tumor cell line growth-inhibition (`GI50`) measurements reaching sub-nanomolar pan-cytotoxicity (`GI50 = 0.1 nM` in HL-60, K562, MDA-MB-435, MDA-N, OVCAR-3, U-251, SR; `0.1135 nM` in Malme-3M; `0.1469 nM` in SF-539; `0.4102 nM` in SN12C). Zero human clinical trials (ClinicalTrials.gov: 0), zero FDA drug labels (OpenFDA: 0), and zero human PK/Cmax/fu/%F data. Also violates Lipinski Ro5 (ALogP = 5.11 > 5, MW 374.36, TPSA 45.59 A^2, QED 0.6923). Potent sub-nanomolar antimicrotubule cytotoxicity precludes chronic systemic 15-PGDH dosing.