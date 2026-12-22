<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02646 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Madrasin -> 15-PGDH (`15pgdh_BROAD_02646`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Preclinical PK and Exposure Gaps
- **Clinical Status**: Strictly preclinical quinazoline-pyrimidinone tool (`DDD00107587` / `madrasin`; `CHEMBL1523019`, `max_phase=None`, `0` ClinicalTrials.gov studies, OpenFDA `404`).
- **Human & Animal PK**: **Zero human or animal plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or BBB/CSF PK** data exist in EuropePMC, PubMed, or ChEMBL (`MW 311.35`, `ALogP 2.80`, `PSA 93.05 A^2`, `HBD 2`, `0` Ro5, `QED 0.77`). In vivo testing is limited to preclinical tumor suppression in `ApcMin/+` colorectal cancer mice (`PMID:43010878`) without reported plasma PK.

## 2. ChEMBL Potency, Transcriptional Arrest, and Cytotoxicity
- **ChEMBL Bioactivity (`18` potent PubChem qHTS records)**: Active across multiple cellular/biochemical stress and screening assays (`XBP1 IC50 = 160 nM`, `NPC1 = 707.9 nM`, `Tau fibril = 891.3 nM`, `Rab-9A = 1,258.9 nM`, `miR-21 = 1,468.9 nM`, `ROR-gamma = 2,818.4 nM`, `Prelamin-A/C splicing = 7,079.5 nM`, `ALDH1A1 = 7,943.3 nM`). Zero experimental `15-PGDH` bioactivity; docking `-10.798 kcal/mol` (unverified MD).
- **Disqualifying Global Transcription & Cytotoxicity Liabilities**: Originally reported as a pre-mRNA splicing inhibitor stalling spliceosome A-complex assembly (`PMID:25281741`), `madrasin` was subsequently shown to act primarily by **globally downregulating RNA polymerase II transcription** before splicing changes (`PMID:39432454`) and reducing `POLR2A` mRNA/protein, which triggers **`p53`/`p21`-mediated cellular senescence** (`PMID:31216022`). In HeLa and HEK293 cells, madrasin causes **cell cycle arrest, subnuclear reorganization, and concentration-dependent cytotoxicity** (`PMID:25281741`), corroborated by ChEMBL cellular cytotoxicity (**`CC50 = 7,443 nM`**, colon tumor growth suppression **`EC50 = 4,688 nM`**, and `EC50 = 5,397 nM` in deleted-gene tumor screens) plus cytoplasmic stress-granule induction (`PMID:38366783`).

## 3. Audit Rationale
- **Conclusion**: Zero human PK combined with global Pol II transcriptional shutdown (`PMID:39432454`), `POLR2A`-loss senescence (`PMID:31216022`), spliceosome toxicity (`PMID:25281741`), and micromolar cytotoxicity (`CC50 = 7.44 uM`) enforces `PK_SAFETY_BLOCK`.