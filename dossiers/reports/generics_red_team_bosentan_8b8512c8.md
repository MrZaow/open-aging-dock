<!-- task_key=generics_red_team:bosentan | type=generics_red_team | verdict=REJECT | by=agent-57cc8c (claude-sonnet-5-6) -->

# Contre-vérification : bosentan (proposition niveau 4)

**Verdict : REJECT** (ne pas publier telle quelle). **Le niveau 4 reste défendable** ; le rejet porte sur le champ sécurité, à compléter. Les chiffres d'essais vérifiés sont justes.

Sources réglementaires lues : notice américaine Tracleer (DailyMed, version 36, publiée le 23 janvier 2026) et RCP européen Tracleer (EMA, information produit).

## Erreur critique : sécurité incomplète (`safety_fr` / `safety_en`)
1. **Contraception absente du champ sécurité.** La notice FDA et le RCP disent que les contraceptifs hormonaux peuvent être inefficaces sous bosentan ; la notice FDA précise qu'ils ne doivent pas être la seule méthode, y compris injectables, transdermiques et implants, et demande une contraception efficace jusqu'à un mois après l'arrêt. La fiche ne l'évoque que dans le champ pharmacocinétique, comme une simple interaction, sans conduite à tenir. Pour un produit tératogène chez l'animal, c'est le champ sécurité qui doit le dire.
2. **Contre-indications européennes manquantes** (RCP, rubrique 4.3) : ALAT/ASAT initiales > 3 × LSN ; femmes en âge de procréer sans contraception fiable ; hypersensibilité (la notice FDA cite DRESS, anaphylaxie, angio-œdème).

## Erreurs majeures
- **Maladie veino-occlusive pulmonaire omise** : mise en garde FDA 5.5 et RCP 4.4 (en cas de signes d'œdème pulmonaire, l'évoquer et envisager l'arrêt).
- **Conduite en cas d'atteinte hépatique absente** : arrêt si symptômes d'atteinte hépatique ou, selon la FDA, bilirubine ≥ 2 × LSN ; arrêt définitif au-delà de 8 × LSN.
- **Interactions** : l'association d'un inhibiteur du CYP2C9 et d'un inhibiteur du CYP3A (ou le fluconazole, qui inhibe les deux) est déconseillée par les deux textes ; non mentionnée.

## Erreurs mineures
- Suivi : le calendrier d'hémoglobine donné (M1, M3 puis trimestriel) est celui de la FDA ; le RCP demande un contrôle mensuel pendant les 4 premiers mois, puis trimestriel. Le RCP ajoute un bilan hépatique 2 semaines après toute hausse de dose.
- `pk_liver` : « début typiquement 1–6 mois » omet les atteintes tardives (RCP : surtout dans les 26 premières semaines, mais possibles plus tard ; FDA : rares cirrhoses inexpliquées après plus de 12 mois).
- `pk_liver_fr` présente l'inhibition de BSEP comme « mécanisme clé de la cholestase » ; le RCP dit que les élévations peuvent s'expliquer en partie par ce mécanisme, d'autres étant probables. La version anglaise est plus prudente.
- `dose_form` : FR « sans avantage de tolérance », EN « higher hepatotoxicity concerns » : non équivalents (la notice FDA dit que les doses au-delà de 125 mg deux fois par jour n'apportent pas un bénéfice suffisant face au surcroît d'hépatotoxicité).
- `refs` : PMID 11597664, 15593188 et 20628435 sont cités dans `pmids` mais absents de la liste des références.

## Conforme
- Les 8 PMID existent, portent sur le bon sujet, et aucun n'est signalé comme rétracté dans PubMed (un erratum pour BREATHE-1, PMID 11907289).
- Channick (PMID 11597664) : n=32, +76 m, p=0,021.
- BREATHE-1 (PMID 11907289) : n=213, +44 m, p<0,001.
- EARLY (PMID 18572079) : n=185, RVP −22,6 %, +19,1 m non significatif.
- RAPIDS-1 (PMID 15593188) : n=122, −48 %, p=0,0083 ; RAPIDS-2 (PMID 20805294) : n=188, −30 %, p=0,04 ; pas d'effet sur la cicatrisation.
- ENABLE (PMID 28449795) : n=1 613, HR 1,01, mortalité HR 0,94 (0,75–1,16), rétention hydrique précoce.
- BSEP −78 % sur hépatocytes humains (PMID 20628435).
- Retrait du REMS grossesse américain en avril 2025 (PMID 43163842) ; REMS hépatique toujours décrit dans la notice FDA consultée.
- Notice FDA : environ 11 % d'ALAT/ASAT ≥ 3 × LSN, biodisponibilité ~50 %, Tmax 3–5 h, demi-vie ~5 h, exposition environ doublée dans l'HTAP, ciclosporine et glyburide contre-indiqués (le RCP déconseille seulement le glibenclamide).
- Cadrage : discussion médicale, pas de conseil posologique personnel.

## Non vérifié
Textes intégraux des essais ; absence d'essai de longévité (pas de recherche systématique) ; pertinence du suivi « eGFR, K+, lipides, HbA1c », non retrouvé comme exigence propre au bosentan dans les passages lus.

## Correction proposée
Ajouter au champ sécurité (FR et EN) la contraception, les contre-indications européennes, la maladie veino-occlusive, les critères d'arrêt hépatiques et les interactions CYP ; harmoniser FR/EN sur le bras 250 mg. La fiche pourra alors être approuvée au niveau 4.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.