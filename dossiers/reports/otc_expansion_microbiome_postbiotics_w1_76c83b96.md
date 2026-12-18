<!-- task_key=otc_expansion:microbiome_postbiotics:w1 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

### OTC Atlas Expansion — `microbiome_postbiotics` (Wave 1)

**Theme:** Human gut microbiome postbiotics, urolithins, short-chain/indole metabolites & bile-acid derivatives

- **Verified Count:** 14 / 12-15 target
- **Constraints Verified (PubChem PUG-REST + RDKit):** `must_be_edible_or_otc=true`, `MW in [180, 560]` (observed 189.21-499.71), `RotB <= 9` (observed 0-7), `PAINS = 0` (`FilterCatalogParams.FilterCatalogs.PAINS`), single neutral non-salt SMILES.

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| Urolithin A | 5488186 | `C1=CC2=C(C=C1O)C(=O)OC3=C2C=CC(=C3)O` | 228.20 | 0 | 0 | Pomegranate/walnut ellagitannin gut microbial metabolite (Gordonibacter) | High oral bioavailability via enterohepatic recirculation; extensive phase II glucuronidation/sulfation. |
| Urolithin B | 5380406 | `C1=CC=C2C(=C1)C3=C(C=C(C=C3)O)OC2=O` | 212.20 | 0 | 0 | Ellagitannin-derived gut microbial postbiotic | Rapidly absorbed in colon; circulates predominantly as urolithin B glucuronide. |
| Isourolithin A | 10376459 | `C1=CC2=C(C=C1O)C3=C(C=C(C=C3)O)OC2=O` | 228.20 | 0 | 0 | Alternative ellagitannin gut microbial postbiotic | Absorbed in distal gut; circulates as phase II glucuronide and sulfate conjugates. |
| Ursodeoxycholic acid | 31401 | `C[C@H](CCC(=O)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2[C@H](C[C@H]4[C@@]3(CC[C@H](C4)O)C)O)C` | 392.58 | 4 | 0 | Secondary gut microbial bile acid / OTC hepatoprotectant | Well absorbed in small intestine (~90% at therapeutic doses); undergoes taurine/glycine conjugation. |
| Tauroursodeoxycholic acid | 9848818 | `C[C@H](CCC(=O)NCCS(=O)(=O)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2[C@H](C[C@H]4[C@@]3(CC[C@H](C4)O)C)O)C` | 499.71 | 7 | 0 | Taurine-conjugated secondary bile acid supplement (TUDCA) | Actively absorbed via ASBT in terminal ileum; high systemic and hepatic exposure. |
| Glycoursodeoxycholic acid | 12310288 | `C[C@H](CCC(=O)NCC(=O)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2[C@H](C[C@H]4[C@@]3(CC[C@H](C4)O)C)O)C` | 449.63 | 6 | 0 | Glycine-conjugated ursodeoxycholic acid postbiotic | Absorbed in ileum via bile acid transporters; undergoes enterohepatic cycling. |
| Chenodeoxycholic acid | 10133 | `C[C@H](CCC(=O)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2[C@@H](C[C@H]4[C@@]3(CC[C@H](C4)O)C)O)C` | 392.58 | 4 | 0 | Primary/microbiome-modulated human bile acid | Nearly complete intestinal absorption; undergoes extensive hepatic conjugation. |
| Hyodeoxycholic acid | 5283820 | `C[C@H](CCC(=O)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2C[C@@H]([C@H]4[C@@]3(CC[C@H](C4)O)C)O)C` | 392.58 | 4 | 0 | Gut microbial 6-alpha-hydroxylated secondary bile acid | Well absorbed in small intestine; undergoes glucuronidation and sulfation. |
| Cholic acid | 221493 | `C[C@H](CCC(=O)O)[C@H]1CC[C@@H]2[C@@]1([C@H](C[C@H]3[C@H]2[C@@H](C[C@H]4[C@@]3(CC[C@H](C4)O)C)O)O)C` | 408.58 | 4 | 0 | Primary bile acid modulated by gut microbiota | Efficiently absorbed via passive diffusion and ASBT-mediated ileal transport. |
| Deoxycholic acid | 222528 | `C[C@H](CCC(=O)O)[C@H]1CC[C@@H]2[C@@]1([C@H](C[C@H]3[C@H]2CC[C@H]4[C@@]3(CC[C@H](C4)O)C)O)C` | 392.58 | 4 | 0 | 7-alpha-dehydroxylated microbial secondary bile acid | Absorbed primarily in colon and distal ileum via passive diffusion. |
| Indole-3-propionic acid | 3744 | `C1=CC=C2C(=C1)C(=CN2)CCC(=O)O` | 189.21 | 3 | 0 | Clostridium sporogenes tryptophan postbiotic | Readily absorbed from gut; crosses blood-brain barrier and circulates bound to albumin. |
| Indole-3-lactic acid | 92904 | `C1=CC=C2C(=C1)C(=CN2)CC(C(=O)O)O` | 205.21 | 3 | 0 | Bifidobacterium infantis tryptophan postbiotic | Absorbed in small intestine; measurable in human plasma and CSF. |
| Equol | 91469 | `C1[C@H](COC2=C1C=CC(=C2)O)C3=CC=C(C=C3)O` | 242.27 | 1 | 0 | Slackia isoflavonigenicons soy daidzein postbiotic | High oral bioavailability (~60-80%); circulates predominantly as S-equol glucuronide. |
| Enterolactone | 114739 | `C1[C@H]([C@@H](C(=O)O1)CC2=CC(=CC=C2)O)CC3=CC(=CC=C3)O` | 298.34 | 4 | 0 | Gut microbial lignan postbiotic from flaxseed | Absorbed in colon; undergoes enterohepatic recirculation as glucuronide conjugate. |