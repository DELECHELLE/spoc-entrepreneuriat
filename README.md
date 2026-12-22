# SPOC « Initiation à l'entrepreneuriat »

**BUT Informatique, 3e année, semestre 6, parcours A (Réalisation d'applications : conception, développement, validation) et C (Administration, gestion et exploitation des données)**

IUT Créteil-Vitry, Université Paris-Est Créteil (UPEC)

---

## Présentation

Ce SPOC (Small Private Online Course) accompagne les étudiants de BUT 3 pendant les **4 semaines de cours qui précèdent le départ en stage**. Il se suit à distance, en autonomie, en **binôme**, sans soutenance orale ni entretien avec des personnes extérieures.

Chaque binôme construit, du début à la fin, **son propre projet de startup tech** (le « fil rouge »). Chaque module ajoute une brique au projet : problème validé, modèle économique, produit minimum (MVP), budget et statut, puis pitch vidéo.

C'est une **initiation** : les étudiants n'ont jamais rencontré ces questions. Chaque module suit donc la même règle : **une idée, un outil, une page à rendre**. Un seul exemple (une appli de suivi d'échéances pour alternants) est suivi du début à la fin, et les notions plus avancées sont regroupées dans une rubrique facultative « Pour aller plus loin ».

| | |
|---|---|
| Public | BUT Informatique 3e année, parcours A et C uniquement |
| Durée | 6 modules, 10 h de travail étudiant (9 à 11 h selon les binômes) |
| Calendrier | 4 semaines, 2 à 3 h par semaine, terminé avant le départ en stage |
| Modalité | 100 % asynchrone, en binôme |
| Évaluation | Dossier de projet de 5 pages (60 %) + pitch vidéo de 2 min et deck (40 %) |
| Prérequis | R1.08, R1.09, R3.11, R5.01 (voir plus bas) |

## Vue d'ensemble des modules

| # | Module | Durée | Livrable du binôme | Compte dans |
|---|---|---|---|---|
| 1 | [L'entrepreneuriat et l'écosystème startup tech](modules/module-1.md) | 1 h 30 | 10 problèmes vécus, 1 choisi, 2 structures repérées | Formatif, portfolio |
| 2 | [De l'idée à l'opportunité](modules/module-2.md) | 2 h | Énoncé du problème + persona + 3 preuves | Dossier, page 1 |
| 3 | [Le modèle économique](modules/module-3.md) | 1 h 30 | Canevas en 5 cases + 1 hypothèse à risque et son test | Dossier, page 2 |
| 4 | [Le produit minimum (MVP)](modules/module-4.md) | 1 h 30 | 5 user stories + 3 « Must » au plus + critère de réussite | Dossier, page 3 |
| 5 | [Financer, protéger et structurer](modules/module-5.md) | 1 h 30 | Mini-budget et seuil de rentabilité + statut + 1 démarche PI ou RGPD | Dossier, page 4 |
| 6 | [Pitcher et lancer](modules/module-6.md) | 2 h | Deck de 5 diapos + pitch vidéo de 2 min + réponse à 1 objection | Pitch, page 5 |
| | **Total** | **10 h** | | |

Chaque module contient : 3 objectifs au plus, 2 ou 3 capsules vidéo existantes (1 à 8 min), une fiche synthèse courte, une activité en binôme avec une page à rendre, un quiz auto-corrigé de 5 questions avec corrigé, et une rubrique facultative « Pour aller plus loin ».

Les binômes remplissent un document unique, le [gabarit de dossier](gabarit-dossier.docx) au format Word, une page par module. Le fichier [gabarit-dossier.md](gabarit-dossier.md) en est la source.

## Organisation du dépôt

```
spoc-entrepreneuriat/
├── README.md              ce fichier
├── modules/
│   ├── module-1.md ... module-6.md
├── introduction.md        à lire d'abord : le contexte et l'intérêt du cours pour l'étudiant
├── gabarit-dossier.docx   le dossier de 5 pages que chaque binôme remplit (Word)
├── gabarit-dossier.md     la source du gabarit
├── evaluation.md          modalités, grille de 5 critères notés sur 4
├── ressources.md          glossaire, médiathèque vidéo, livres, outils, institutions
├── guide-enseignant.md    calendrier sur 4 semaines, conseils, SAÉ, portfolio, accessibilité
└── moodle/                kit d'installation sur EPREL (Moodle UPEC)
    ├── GUIDE-EPREL.md     installation pas à pas
    ├── gift/              quiz des 6 modules au format GIFT (import banque de questions)
    └── pages/             contenu HTML des Pages Moodle
```

## Ancrage dans le programme national

### Ressource R6.01 « Initiation à l'entrepreneuriat »

Le SPOC implémente la ressource **R6.01** du programme national du BUT Informatique (arrêté du 15 avril 2022, BO spécial n° 4 du 26 mai 2022, annexe 15 ; version mise à jour publiée par le MESR en 2023).

Dans la version mise à jour du PN, la fiche R6.01 des parcours A et C indique :

- **Compétence ciblée** : C6, « Travailler dans une équipe informatique » (acquérir, développer et exploiter les aptitudes nécessaires pour travailler efficacement dans une équipe informatique).
- **Apprentissages critiques** : AC36.01 (organiser et partager une veille technologique et informationnelle), AC36.02 (identifier les enjeux de l'économie de l'innovation numérique), AC36.03 (guider la conduite du changement informatique au sein d'une organisation).
- **Mots-clés** : jeu et simulation d'entreprise, créativité, innovation, stratégie, statut juridique, plan de financement.
- **Volume** : 8 h définies nationalement (le reste relève de l'adaptation locale).

### Les trois axes de la ressource et leur couverture

| Axe | Modules | Ce qui est produit |
|---|---|---|
| Démarche entrepreneuriale et diagnostic | 1, 2 | Problèmes vécus, structures d'accompagnement, diagnostic du problème, validation |
| Positionnement et potentiel commercial | 2, 3, 6 | Persona, proposition de valeur, premiers utilisateurs |
| Business plan et business model | 3, 5 | Canevas en 5 cases, modèle de revenus, mini-budget, seuil de rentabilité, sources de financement |

### Couverture des apprentissages critiques et des mots-clés

| Élément du PN | Où il est travaillé |
|---|---|
| AC36.01 veille | Module 1 (repérage des structures d'accompagnement), module 2 (recherche de preuves : avis en ligne, données publiques) |
| AC36.02 économie de l'innovation numérique | Modules 1, 3 (modèles de revenus du numérique), 5 (financement de l'innovation) |
| AC36.03 conduite du changement | Module 6 et page 5 du dossier (« comment faites-vous adopter l'outil par vos 10 premiers utilisateurs ? ») |
| Créativité, innovation | Modules 2 et 4 |
| Stratégie | Modules 3 et 6 |
| Statut juridique, plan de financement | Module 5 |
| Jeu et simulation d'entreprise | Le projet fil rouge joue ce rôle de simulation (voir le guide enseignant pour un complément ludique facultatif) |

### Articulation avec les autres ressources

- **R6.02 « Droit du numérique et de la propriété intellectuelle »** : peut être mutualisée avec le module 5 (PI du logiciel, RGPD dès la conception).
- **R6.04 « Projet personnel et professionnel »** et le **portfolio** se nourrissent des modules 1 (profil de l'entrepreneur tech, écosystème) et 6 (pitch, projection dans un lancement pendant ou après les études).
- **Prérequis naturels** :
  - R1.08 « Introduction à la gestion des organisations »
  - R1.09 « Introduction à l'économie durable et numérique »
  - R3.11 « Droit des contrats et du numérique »
  - R5.01 « Initiation au management d'une équipe de projet informatique »
- **SAÉ de S6** : la fiche R6.01 ne désigne aucune SAÉ. Le lien est donc un choix local : le projet fil rouge peut servir de support à une SAÉ de développement (parcours A) ou à une SAÉ données (parcours C). Voir `guide-enseignant.md`.

## Public : deux parcours, un même projet

Le corps de chaque module suit un seul exemple (une appli, proche du parcours A). Un encadré « Variante parcours C » donne l'équivalent pour un produit data. Le tableau ci-dessous aide les binômes à se situer.

| | Parcours A | Parcours C |
|---|---|---|
| Type de startup typique | Application web ou mobile, SaaS, outil pour développeurs | Produit data : tableau de bord, analytics, qualité de données, open data |
| Client typique | Grand public (B2C) ou PME (B2B) | Souvent B2B : services financiers, collectivités, PME sans data analyst |
| MVP typique | Prototype cliquable, landing page, appli en version réduite | Rapport automatisé, tableau de bord concierge, notebook partagé |
| Métriques typiques | Activation, rétention, conversion freemium | Fréquence de consultation du tableau de bord, fraîcheur et qualité des données |
| Point juridique saillant | Droit d'auteur du logiciel, licences open source | RGPD (minimisation, base légale, sous-traitance), droit des bases de données |

Un binôme mixte A + C est encouragé quand l'effectif le permet : il couvre naturellement le produit et la donnée.

## Licence

À définir par l'équipe pédagogique (suggestion : CC BY-NC-SA 4.0 pour les textes de ce dépôt). Les vidéos référencées restent la propriété de leurs auteurs : elles sont liées ou intégrées, jamais copiées (voir `ressources.md`).
