# Évaluation

L'évaluation est **entièrement asynchrone** : pas de soutenance orale, pas d'entretien externe. Elle se compose de deux livrables remis par binôme avant le départ en stage.

| Livrable | Poids | Contenu | Échéance |
|---|---|---|---|
| **Dossier de projet** | 60 % | Compilation des livrables des modules 2 à 5 | Fin de semaine 4 |
| **Pitch vidéo + deck** | 40 % | Vidéo de 3 min, deck de 10 diapositives, réponses aux 3 objections | Fin de semaine 4, avant le départ en stage |

Les quiz et la carte de l'écosystème (module 1) sont **formatifs** : ils ne comptent pas dans la note mais leur réalisation peut être exigée (par exemple : quiz terminés comme condition de dépôt du dossier).

## Le dossier de projet (60 %)

Un dossier unique (PDF ou dépôt Git du binôme), structuré ainsi :

```
dossier-<nom-du-projet>/
├── 00-synthese.md            1 page : le projet en 10 lignes, ce qui a été appris, ce qui a changé
├── 01-probleme.md            module 2 : problem statement, critères, persona(s), preuves
├── 02-business-model.md      module 3 : BMC, modèle de revenus, CAC/LTV, 2 hypothèses et tests
├── 03-mvp.md                 module 4 : 8 user stories, Gherkin, MoSCoW, périmètre, critère de réussite
├── 04-financement-juridique.md  module 5 : budget, runway, point mort, statut, PI/RGPD
├── 04-budget.ods             tableur du budget 12 mois
└── 05-journal-binome.md      répartition du travail, décisions, difficultés
```

Le **journal de binôme** (1 page) sert au critère 6 : qui a fait quoi, trois décisions importantes prises ensemble, une difficulté et comment elle a été résolue.

Les livrables peuvent être **améliorés** entre leur remise intermédiaire et le dossier final, en tenant compte des retours. C'est même attendu : indiquez les changements dans `00-synthese.md`.

## Le pitch vidéo et le deck (40 %)

- Vidéo de **3 minutes** (tolérance 10 s), les deux membres s'expriment, sous-titrée.
- Deck de **10 diapositives** au format PDF.
- `objections.md` : réponses aux trois objections et go-to-market (module 6).
- **Questions écrites possibles en retour** : après visionnage, l'enseignant peut poser jusqu'à 3 questions écrites sur la plateforme. Le binôme répond sous 7 jours, même en stage (réponse courte, 10 lignes par question). Les réponses peuvent faire évoluer la note du critère 5 d'un point au plus, dans un sens ou dans l'autre.

## Grille de notation : 6 critères notés sur 5

### Pondération proposée

Le cahier des charges impose 6 critères notés sur 5 **et** une répartition 60/40. Six critères de même poids ne donneraient que 1/6 (17 %) au pitch. Pour respecter la répartition 60/40, chaque critère reçoit un coefficient :

| # | Critère | Livrable | Coefficient | Poids dans la note finale |
|---|---|---|---|---|
| 1 | Problème validé | Dossier | 3 | 15 % |
| 2 | Cohérence du BMC | Dossier | 3 | 15 % |
| 3 | Périmètre MVP | Dossier | 3 | 15 % |
| 4 | Réalisme du budget | Dossier | 3 | 15 % |
| 5 | Qualité du pitch | Pitch + deck | 6 | 30 % |
| 6 | Travail en binôme | Pitch + journal | 2 | 10 % |
| | **Total** | | **20** | **100 %** |

**Note sur 20** = somme (note du critère sur 5 × coefficient) ÷ 5.

Exemple : 4, 3, 4, 3, 4, 5 → (12 + 9 + 12 + 9 + 24 + 10) ÷ 5 = 76 ÷ 5 = **15,2/20**.

### Descripteurs

Chaque critère est noté de 0 à 5. Les niveaux intermédiaires (2 et 4) s'utilisent quand le travail se situe entre deux descripteurs.

#### Critère 1 : Problème validé (module 2)

| Note | Descripteur |
|---|---|
| 5 | Problem statement précis et chiffré ; persona(s) fondé(s) sur les données collectées ; méthode de validation rigoureuse ; 5 preuves sourcées ; conclusion honnête, y compris si le problème est nuancé ou infirmé |
| 3 | Problème clair, persona plausible, validation réalisée mais preuves peu exploitées ou partiellement sourcées |
| 1 | Problème vague (« les gens ont du mal à... »), pas de validation réelle, ou validation réduite à des avis d'amis sur la solution |
| 0 | Absent |

#### Critère 2 : Cohérence du BMC (module 3)

| Note | Descripteur |
|---|---|
| 5 | Les 9 blocs sont remplis et cohérents entre eux et avec le problème validé ; modèle de revenus justifié ; calcul CAC/LTV explicite et interprété ; 2 hypothèses à risque pertinentes avec tests conformes (moins de 50 €, une semaine, seuil fixé à l'avance) |
| 3 | BMC complet mais certains blocs génériques ou déconnectés ; hypothèses pertinentes mais seuils flous |
| 1 | BMC incomplet ou incohérent ; hypothèses de pure faisabilité technique ; pas de seuil |
| 0 | Absent |

#### Critère 3 : Périmètre MVP (module 4)

| Note | Descripteur |
|---|---|
| 5 | MVP clairement relié à une hypothèse ; type de MVP justifié ; 8 user stories bien formées, 3 critères Gherkin testables ; MoSCoW cohérent ; 5 fonctionnalités maximum et Won't explicites ; critère de réussite mesurable (métrique, seuil, durée) |
| 3 | User stories correctes mais MVP trop large ou peu relié à l'hypothèse ; critère de réussite partiellement mesurable |
| 1 | Liste de fonctionnalités sans lien avec une hypothèse ; stories mal formées ; aucun critère mesurable |
| 0 | Absent |

#### Critère 4 : Réalisme du budget (module 5)

| Note | Descripteur |
|---|---|
| 5 | Budget 12 mois complet et plausible (pas de rentabilité magique) ; runway et point mort calculés correctement ; plan de financement adapté au stade, avec au moins une source vérifiée ; statut juridique justifié ; 2 démarches PI/RGPD concrètes et prioritaires |
| 3 | Budget présent mais lacunaire (charges oubliées, revenus optimistes) ; statut juste mais justification légère |
| 1 | Budget irréaliste ou incohérent avec le BMC ; erreurs de calcul ; statut inadapté (par exemple micro-entreprise pour deux associés) |
| 0 | Absent |

#### Critère 5 : Qualité du pitch (module 6)

| Note | Descripteur |
|---|---|
| 5 | Durée respectée ; récit clair du problème à la demande ; deck lisible (une idée par diapositive, gros caractères) ; chiffres issus des modules ; réponses aux 3 objections appuyées sur des preuves ; vidéo sous-titrée et audible |
| 3 | Pitch compréhensible mais déséquilibré (trop de produit, pas assez de problème ou de modèle) ; objections traitées superficiellement |
| 1 | Dépassement important de durée, lecture des diapositives, absence de demande ou d'objections |
| 0 | Absent |

#### Critère 6 : Travail en binôme

| Note | Descripteur |
|---|---|
| 5 | Les deux membres s'expriment de façon équilibrée dans le pitch ; journal précis ; décisions argumentées ; complémentarité visible (par exemple produit et données en binôme A + C) |
| 3 | Répartition inégale mais assumée et expliquée |
| 1 | Un seul membre visible ; journal absent ou vague |
| 0 | Absent |

## Note individuelle

La note est attribuée au binôme. Pour éviter qu'un membre peu impliqué bénéficie du travail de l'autre, l'équipe pédagogique peut **individualiser** la note :

- chaque étudiant remplit une **auto-évaluation croisée** confidentielle (répartition du travail en pourcentage) ;
- si les deux déclarations convergent vers un écart important (au-delà de 70/30), la note individuelle peut être modulée de 2 points au plus, après un échange écrit avec les deux étudiants.

Cette modalité doit être **annoncée dans les modalités de contrôle des connaissances** avant le début du SPOC.

## Calendrier des remises

| Semaine | Remise | Type |
|---|---|---|
| 1 | Quiz 1 et 2 ; binôme déclaré ; méthode de validation choisie et lancée ; carte de l'écosystème | Formatif |
| 2 | Quiz 3 ; `01-probleme.md` (preuves) ; `02-business-model.md` | Intermédiaire, avec retour |
| 3 | Quiz 4 et 5 ; `03-mvp.md` ; `04-financement-juridique.md` + budget | Intermédiaire, avec retour |
| 4 | Quiz 6 ; dossier final ; pitch vidéo, deck, objections | **Évaluation finale** |

## Intégrité et usage de l'IA

- Les verbatims et chiffres de validation doivent être **réels** et sourcés. Une donnée inventée est une fraude.
- L'usage d'outils d'IA générative est autorisé pour reformuler, structurer ou vérifier, à condition d'être **déclaré** dans `00-synthese.md` (outil, usage). Le contenu (problème, preuves, chiffres, choix) doit être celui du binôme.
