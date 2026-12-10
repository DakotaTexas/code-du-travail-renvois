# Renvois cassés dans le Code du travail

**283 renvois du Code du travail en vigueur pointent vers un article qui n'existe plus.** Ils se trouvent dans 228 articles, dont 80 dans la partie législative. Chaque cas est vérifié sur la base officielle LEGI de la DILA et prouvé par un théorème [Lean 4](https://lean-lang.org).

Date de référence : 3 décembre 2026. Inspiré de [dvns-law](https://github.com/dg996/dvns-law) (droit italien) et de [Lexifina](https://github.com/lexifina/lean-us-law) (droit américain).

> **Expérience.** Ce n'est ni un avis juridique ni une liste officielle. Aucun juriste n'a encore relu ces cas.

| Renvois cassés | Articles touchés | Partie législative | Ancienneté médiane |
|---:|---:|---:|---:|
| **283** | **228** | **80** | **8,9 ans** (max. 42) |

## Ce qui est cassé

| Article cité | Nombre |
|---|---:|
| Code du travail | 215 |
| Autres codes (sécurité sociale, action sociale, construction, etc.) | 45 |
| Lois, décrets et ordonnances | 23 |

| Statut de l'article cité | Nombre |
|---|---:|
| Abrogé | 229 |
| Numéro qui n'existe pas | 27 |
| Transféré sous un autre numéro | 19 |
| Jamais entré en vigueur | 6 |
| Autre (périmé, plus en vigueur) | 2 |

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

283 cross-references in the French Labour Code (in force on 3 December 2026) point to provisions that are repealed, transferred or never existed. They sit in 228 articles, 80 of them in the statutory part. Every case is checked against the official LEGI database (DILA open data) and proved by a Lean 4 theorem. Main cause: the 2017 works-council reform. Inspired by dvns-law (Italy) and Lexifina (US).
