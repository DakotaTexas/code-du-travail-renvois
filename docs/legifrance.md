# Corrections proposées à Légifrance (liens hypertextes)

Dans ces deux articles, **le texte de loi est juste, mais le lien Légifrance pointe vers un autre article**. C'est une erreur de métadonnées, pas une erreur de droit. La correction ne demande aucun texte nouveau.

| Article | Ce que dit le texte | Où pointe le lien aujourd'hui | Lien correct proposé |
|---|---|---|---|
| [Code du travail, L. 6522-5](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000046781718) | « Pour l'application de l'article **L. 6235-1** … » | ancien article L. 235-1 (`LEGIARTI000006647554`), abrogé le 1/05/2008 | [L. 6235-1](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045205481) (`LEGIARTI000045205481`) |
| [Code du travail, R. 5142-3](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018526195) | « … du sixième alinéa de l'article **R. 242-1 de ce code** » (code de la sécurité sociale) | ancien article R. 242-1 du **code du travail** (`LEGIARTI000018510017`), abrogé le 1/05/2008 | [Code de la sécurité sociale, R. 242-1](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053220338) (`LEGIARTI000053220338`) |

## Comment ils ont été trouvés

Le script `scripts/verifier.py` lit chaque lien de chaque article en vigueur. Il compare le numéro écrit dans le texte du lien avec le numéro de l'article visé dans la base LEGI. Si les numéros diffèrent, ou si le texte nomme un autre code juste après le lien, le cas est mis de côté puis relu à la main.

## Message proposé (formulaire de contact Légifrance / DILA)

> Bonjour,
> Dans le Code du travail, deux liens hypertextes pointent vers un article abrogé alors que le texte cite un article en vigueur :
> 1. Art. L. 6522-5 : le lien « L. 6235-1 » ouvre l'ancien article L. 235-1 (LEGIARTI000006647554). Cible attendue : LEGIARTI000045205481.
> 2. Art. R. 5142-3 : le lien « R. 242-1 » ouvre l'ancien article R. 242-1 du code du travail (LEGIARTI000018510017). Le texte vise le code de la sécurité sociale. Cible attendue : LEGIARTI000053220338.
> Détection automatique sur la base LEGI ouverte, relue à la main. Détails : https://github.com/DakotaTexas/code-du-travail-renvois/blob/main/docs/legifrance.md
> Cordialement
