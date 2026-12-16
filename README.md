# Renvois cassés dans le Code du travail

## La campagne

[Lisez les 10 histoires de « Beau comme du Kafka » et votez pour la plus absurde.](https://kafkacode.pages.dev)

1. La clope au bureau, verbalisée avec une adresse périmée — article L8112-2.
2. Mise en demeure : 1 mois pour obéir à une règle morte — article R4721-5.
3. Un dossier complet pour une exonération rayée de la loi — article L7232-1-1.
4. Même la Cour de cassation cite l'article mort — article R2331-3.
5. Le droit d'être entendu, à une adresse qui n'existe plus — article R5323-13.
6. Déclarer ses salariés pour un remboursement fantôme — article R3232-5.
7. Amiante : le chantier bloqué par une pièce supprimée — article R4412-133.
8. La facture de l'article fantôme — article D3323-14.
9. Envoyé au mauvais tribunal par un article supprimé — article R3326-1.
10. Contester devant un tribunal qui n'existe plus — article R2331-3.

**324 renvois du Code du travail en vigueur pointent vers un article, ou une subdivision d'article (« 2° », « II »), qui n'existe plus.** Ils se trouvent dans 261 articles distincts : 68 articles législatifs (L) et 193 articles réglementaires (R ou D). Les renvois se répartissent en 86 dans la partie législative et 238 dans la partie réglementaire : 283 cas publiés le 3 décembre, 31 ajoutés le 15 décembre et 10 ajoutés le 16 décembre. Chaque cas est vérifié sur la base officielle LEGI de la DILA et prouvé par un théorème [Lean 4](https://lean-lang.org).

Date de référence : 3 décembre 2026 pour les premiers lots ; les 10 renvois du 16 décembre ont aussi été contrôlés ce jour-là. Inspiré de [dvns-law](https://github.com/dg996/dvns-law) (droit italien) et de [Lexifina](https://github.com/lexifina/lean-us-law) (droit américain).

> **Expérience.** Ce n'est ni un avis juridique ni une liste officielle. Aucun juriste n'a encore relu ces cas.

| Lot | Renvois cassés | Articles touchés dans le lot | Renvois de la partie L | Ancienneté médiane |
|---|---:|---:|---:|---:|
| **Total** | **324** | **261** | **86** | — |
| Campagne initiale (3 déc.) | 283 | 228 | 80 | 8,9 ans (max. 42) |
| Mise à jour (15 déc.) | 31 | 30 | 4 | — |
| Mise à jour (16 déc.) | 10 | 9 | 2 | — |

## Ce qui est cassé

| Article cité | Nombre |
|---|---:|
| Code du travail | 243 |
| Autres codes (sécurité sociale, action sociale, construction, etc.) | 55 |
| Lois, décrets et ordonnances | 26 |

| Statut de l'article cité | Nombre |
|---|---:|
| Abrogé | 242 |
| Numéro qui n'existe pas | 29 |
| Transféré sous un autre numéro | 19 |
| Jamais entré en vigueur | 6 |
| Subdivision absente | 19 |
| Subdivision abrogée | 6 |
| Autre (périmé, plus en vigueur, supprimé) | 3 |

**La cause principale : la réforme du CSE en 2017.** Le comité d'entreprise et le CHSCT ont été remplacés par le comité social et économique. Beaucoup d'articles renvoient encore à leurs anciennes règles. Textes abrogeants les plus fréquents, selon LEGI :

- ordonnance n° 2017-1386 du 22 septembre 2017 : 47 renvois ;
- décret n° 2017-1819 du 29 décembre 2017 : 24 ;
- loi n° 2018-771 du 5 septembre 2018 (« Avenir professionnel ») : 21 ;
- ordonnance n° 2021-1574 du 24 novembre 2021 (code général de la fonction publique) : 14.

## Exemples

| Article | Renvoie à | Problème |
|---|---|---|
| [L. 1155-2](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000026268420) (sanctions du harcèlement) | L. 1153-3 | abrogé le 1/09/2022 (loi n° 2022-401) |
| L. 1233-23 (licenciement économique) | L. 2323-2 | abrogé le 1/01/2018 (ordonnance n° 2017-1386) |
| L. 3261-1 (frais de transport) | article 2 de la loi n° 86-33 | abrogé le 1/01/2025 (ordonnance n° 2021-1574) |
| L. 8114-2 (obstacle à l'inspection du travail) | « L. 433-3 du code pénal » | le code pénal n'a pas d'article « L. 433-3 » (le bon numéro est 433-3) |
| R. 7345-24 | R. 7545-21 | n'existe pas ; faute de frappe probable pour R. 7345-21 |

La liste complète est dans [resultats/renvois.csv](resultats/renvois.csv) et [resultats/renvois.json](resultats/renvois.json).

## Mise à jour du 15 décembre 2026

Une vérification indépendante ajoute **31 renvois** : **6 vers un article absent ou abrogé** et **25 vers une subdivision absente ou abrogée**. Les 283 cas de la campagne initiale restent dans [renvois.csv](resultats/renvois.csv). Les nouveaux cas figurent dans [renvois-v2.csv](resultats/renvois-v2.csv) et [renvois-v2.json](resultats/renvois-v2.json).

### Articles

| Article qui cite | Renvoi | Ce qui manque | Source Légifrance |
|---|---|---|---|
| R7122-16 | R4622-1 | numéro inexistant | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000049816490) |
| R5523-15-43 | R5132-18-1 | numéro inexistant | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000050742418) |
| R4524-1 | 104-8 (Code minier) | abrogé | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018529642) |
| R1457-1 | 355 (Code de procédure civile) | abrogé | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018535948) |
| L3253-23 | 89 (Code du domaine public fluvial et de la navigation intérieure) | abrogé | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000044073381) |
| R7122-16 | R312-4 (Code de la sécurité sociale) | abrogé | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000049816490) |

### Subdivisions

| Article qui cite | Renvoi | Ce qui manque | Source Légifrance |
|---|---|---|---|
| D1251-33 | 3° de D1251-33 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018537312) |
| D8233-2 | 4° de D8233-1 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018520666) |
| L2254-2 | 1° du I de L2253-1 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000037385300) |
| D3335-3 | 2° de L3323-2 | subdivision abrogée | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018533050) |
| D3324-34 | 2° de L3323-2 | subdivision abrogée | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000027799506) |
| D3324-43 | 2° de L3323-2 | subdivision abrogée | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018533194) |
| R4741-1-1 | 2° du V de L4161-1 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000031818112) |
| L4162-5 | 1° du I de L4162-4 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000037385292) |
| R5123-12 | 2° de L5123-2 | subdivision abrogée | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018527010) |
| D5213-91 | IV de L5213-2-1 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000033730551) |
| R5522-66 | 1° de L5522-23 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018524438) |
| R5522-71 | 2° de L5522-23 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018524426) |
| R5522-80 | 2° de L5522-23 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018524408) |
| R6211-6 | 3° de L6123-1 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038060882) |
| D6241-27 | 1° du II de L6131-4 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000047851979) |
| R6331-46 | 5° de L6331-6 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018522864) |
| R1233-9 | 1° de R1233-6 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000036483247) |
| R2312-50 | 1° de R2312-51 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000036413336) |
| R4451-58 | I de R4451-64 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053220713) |
| R4451-111 | I de R4451-64 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000047715574) |
| D4163-30-3 | 3° de R6123-25 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000047960220) |
| R8242-2 | 4° de R8242-1 | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018520650) |
| R3261-13-1 | III de L224-7 (Code de l'environnement) | subdivision abrogée | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000044338432) |
| R3423-12 | III de L224-7 (Code de l'environnement) | subdivision abrogée | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000044338426) |
| L6241-1 | II de L422-4 (Code de la construction et de l'habitation) | subdivision absente | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053564455) |

Le script [`verifier_v2.py`](scripts/verifier_v2.py) compare les renvois écrits et les liens du corpus aux versions LEGI en vigueur au 3 décembre 2026. La relecture des phrases sources et des subdivisions cibles a retenu 31 des 53 nouveaux candidats ; 21 ont été rejetés et 1 reste douteux.

Parmi les 31 cas ajoutés, **16** recoupent les signalements du projet [anonyme2704/legi-milei-V3](https://github.com/anonyme2704/legi-milei-V3), qui a aidé à orienter la recherche.

Les 41 cas ajoutés ont chacun un théorème dans [`RenvoisV2.lean`](LeanRenvois/LeanRenvois/RenvoisV2.lean). Le modèle distingue la version cible en vigueur, ses subdivisions et celles marquées « Abrogé ».

Pour régénérer ces théorèmes : `python3 scripts/gen_lean_v2.py legi.db resultats/renvois-v2.json LeanRenvois/LeanRenvois/RenvoisV2.lean`, puis `cd LeanRenvois && lake build`.

## Mise à jour du 16 décembre 2026

Dix renvois supplémentaires ont été repérés dans les liens de citation Légifrance. Les articles sources sont en vigueur. Aucune version des articles cités n'est en vigueur dans LEGI au 16 décembre 2026.

| Article qui cite | Renvoi | Statut | Source Légifrance |
|---|---|---|---|
| L1233-58 | L2325-35 (Code du travail) | abrogé depuis le 2018-01-01 | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000036261741) |
| L1233-58 | L4614-12-1 (Code du travail) | abrogé depuis le 2018-01-01 | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000036261741) |
| D5213-91 | L323-8-6-1 (Code du travail) | abrogé depuis le 2020-01-01 | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000033730551) |
| R5212-2-3 | L5212-5-1 (Code du travail) | abrogé depuis le 2020-01-01 | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000033310292) |
| R5213-9 | D526 (Code des pensions militaires d'invalidité et des victimes de guerre) | abrogé depuis le 2017-01-01 | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000041541598) |
| R5221-3 | L313-17 (CESEDA) | abrogé depuis le 2021-05-01 | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043325451) |
| R5423-3 | L524-5 (Code de la sécurité sociale) | abrogé depuis le 2009-06-01 | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045920175) |
| R8124-15 | 25 bis (loi n° 83-634 du 13 juillet 1983) | abrogé depuis le 2022-03-01 | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000034423193) |
| R8124-16 | 25 ter (même loi) | abrogé depuis le 2022-03-01 | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000034423229) |
| R8124-17 | 25 septies (même loi) | sans version en vigueur depuis le 2022-03-01 | [texte](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000034423243) |

Deux candidats ont été écartés : R5142-3 → R242-1 renvoie en réalité au Code de la sécurité sociale, où l'article est en vigueur ; L3332-15 → 220 quater A du CGI est seulement périmé et reste douteux.

## Méthode

1. **Données officielles.** Le script lit le dump complet de la base [LEGI](https://www.data.gouv.fr/datasets/legi-codes-lois-et-reglements-consolides) (DILA, 8/11/2026) et ses mises à jour quotidiennes jusqu'au 3/12/2026. Il garde chaque version de chaque article : numéro, état, dates de début et de fin, texte abrogeant. Cela fait 1,84 million de versions (`scripts/index_legi.py`).
2. **Articles qui citent.** Les 11 601 articles du Code du travail en vigueur au 3/12/2026 viennent du corpus du projet [Code du travail 2.0](https://github.com/AlexMasmej/code-du-travail), lui-même tiré de LEGI.
3. **Renvois.** Pour chaque article, le script lit (`scripts/verifier.py`) :
   - les liens hypertextes : l'identifiant donne directement l'article visé ;
   - les mentions écrites (« article L. 1234-5 », « du code de la sécurité sociale », « de la loi n° 86-33 »).
4. **Contrôle.** Un renvoi est cassé si l'article visé n'a aucune version en vigueur au 3/12/2026, ou s'il n'existe pas.
5. **Exclusions.** Les cas douteux sont mis à part et ne sont pas comptés ([resultats/exclus.json](resultats/exclus.json)) :
   - citations dans une phrase qui modifie un texte (« les mots … sont supprimés ») ;
   - renvois volontaires à une ancienne rédaction ;
   - titres de textes ;
   - énumérations ambiguës.
6. **Preuve Lean.** Chaque cas devient un théorème (`LeanRenvois/LeanRenvois/Reperes.lean`), vérifié par le noyau de Lean avec `decide`.

## La preuve en Lean

Le modèle tient en 51 lignes ([Modele.lean](LeanRenvois/LeanRenvois/Modele.lean)). Un article est une liste de versions datées. Un renvoi est cassé si l'article qui cite est en vigueur à la date de référence et si l'article cité ne l'est pas.

```lean
theorem r0023_L1155_2__L1153_3 :
    Renvoi.casse ⟨{ code := "Code du travail", num := "L1155-2", versions := [...] },
                  some { code := "Code du travail", num := "L1153-3",
                         versions := [⟨20080501, 20120808, .modifie⟩, ⟨20120808, 20220901, .abroge⟩] }⟩
      dateRef = true := by decide
```

Le théorème prouve que l'erreur découle des données LEGI. Il ne prouve pas que la lecture des données est juste. Lean a déjà servi : il a refusé un cas que le script validait. C'était une citation dans une phrase modificative, à tort comptée comme renvoi.

## Corrections proposées à Légifrance

Deux liens Légifrance pointent vers un article abrogé alors que le texte de loi est juste. Correction proposée : [docs/legifrance.md](docs/legifrance.md).

## Reproduire

```bash
# 1. Base LEGI (environ 1,3 Go ; le serveur limite le débit par connexion)
aria2c -x16 https://echanges.dila.gouv.fr/OPENDATA/LEGI/Freemium_legi_global_20261108-140000.tar.gz
python3 scripts/index_legi.py legi.db Freemium_legi_global_*.tar.gz LEGI_2026*.tar.gz
# 2. Corpus du Code du travail
git clone https://github.com/AlexMasmej/code-du-travail
# 3. Vérification, puis génération des théorèmes
python3 scripts/verifier.py legi.db code-du-travail/corpus verifie.json
python3 scripts/gen_lean.py legi.db verifie.json LeanRenvois/LeanRenvois/Reperes.lean
cd LeanRenvois && lake build    # Lean 4.36.0, sans Mathlib, sans sorry
```

## Limites

- Aucun juriste n'a relu ces cas. Signalez une erreur dans une issue.
- Les renvois vagues ne sont pas détectés : « l'article précédent », « le présent chapitre ».
- Les renvois à un texte entier (« la loi n° … ») ne sont pas contrôlés, seulement les renvois à un article.
- Les renvois aux textes européens ne sont pas contrôlés.
- Un renvoi cassé ne rend pas toujours la règle inapplicable. Le juge peut lire le renvoi comme visant le nouvel article.

## Licence

- Code : MIT.
- Données : dérivées de la base LEGI (DILA), [Licence Ouverte 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/).

## English summary

324 cross-references in the French Labour Code point to provisions, or subdivisions of provisions, that are repealed, transferred or never existed. They sit in 261 distinct articles: 68 statutory (L) and 193 regulatory (R or D). The cases comprise 283 from the first release, 31 added on 15 December 2026, and 10 added on 16 December 2026. Every case is checked against the official LEGI database (DILA open data) and proved by a Lean 4 theorem. Main cause: the 2017 works-council reform. Inspired by dvns-law (Italy) and Lexifina (US).
