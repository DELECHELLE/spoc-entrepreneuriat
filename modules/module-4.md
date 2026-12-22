# Module 4 : Le produit minimum (MVP)

**Durée : 1 h 30** · Semaine 3 · Axe R6.01 : positionnement et potentiel commercial (traduction en produit)

## Objectifs pédagogiques

À la fin du module, l'étudiant est capable de :

1. Expliquer qu'un produit minimum (MVP) sert à tester une hypothèse au moindre coût, et choisir entre trois types (page d'atterrissage, concierge, prototype).
2. Rédiger des user stories et les prioriser avec MoSCoW pour délimiter un MVP de 3 « Must » au maximum.
3. Formuler un critère de réussite mesurable (une métrique, un seuil, une durée).

## Déroulé (1 h 30)

| Étape | Durée |
|---|---|
| Capsules vidéo (3) | 20 min |
| Lecture : fiche synthèse | 10 min |
| Activité en binôme | 50 min |
| Quiz | 10 min |

Vous êtes en terrain connu : les user stories et MoSCoW ont été vus en R5.01 et dans les SAÉ. L'enjeu est de les relier à l'**hypothèse** du module 3, pas de produire un cahier des charges complet.

## Capsules vidéo

Vidéos françaises courtes, toutes testées en lecture intégrée (décembre 2026), sauf mention contraire. Cliquez sur une vignette pour ouvrir la vidéo ; le code d'intégration pour EPREL (Moodle) est sous chaque vidéo.

### Capsule 4.1 : Qu'est-ce qu'un MVP ?

[![C'est quoi un MVP (Minimum Viable Product) ? Définition](https://img.youtube.com/vi/BZHAomtm4Qw/mqdefault.jpg)](https://www.youtube.com/watch?v=BZHAomtm4Qw)

**C'est quoi un MVP (Minimum Viable Product) ? Définition** · Kemil parle Start-Up · 3:53 · [voir sur YouTube](https://www.youtube.com/watch?v=BZHAomtm4Qw)

<details><summary>Code d'intégration (EPREL / Moodle)</summary>

```html
<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/BZHAomtm4Qw" title="C'est quoi un MVP (Minimum Viable Product) ? Définition" frameborder="0" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe>
```

</details>

### Capsule 4.2 : Rédiger des user stories

[![La création de user stories avec la méthode INVEST](https://img.youtube.com/vi/0bRq1zVQ0WY/mqdefault.jpg)](https://www.youtube.com/watch?v=0bRq1zVQ0WY)

**La création de user stories avec la méthode INVEST** · Scrum League · 1:58 · [voir sur YouTube](https://www.youtube.com/watch?v=0bRq1zVQ0WY)

<details><summary>Code d'intégration (EPREL / Moodle)</summary>

```html
<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/0bRq1zVQ0WY" title="La création de user stories avec la méthode INVEST" frameborder="0" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe>
```

</details>

### Capsule 4.3 : Prioriser avec MoSCoW

[![Prioriser avec la méthode MoSCoW](https://img.youtube.com/vi/VHCanLQqj-I/mqdefault.jpg)](https://www.youtube.com/watch?v=VHCanLQqj-I)

**Prioriser avec la méthode MoSCoW** · La gestion de projet facile · 1:59 · [voir sur YouTube](https://www.youtube.com/watch?v=VHCanLQqj-I)

<details><summary>Code d'intégration (EPREL / Moodle)</summary>

```html
<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/VHCanLQqj-I" title="Prioriser avec la méthode MoSCoW" frameborder="0" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe>
```

</details>

## Fiche synthèse

### Trois types de MVP

Le produit minimum (MVP, Minimum Viable Product) n'est pas une « version 1 bâclée » : c'est **le moyen le moins coûteux de tester l'hypothèse** du module 3.

| Type | Principe | Teste surtout | Exemple suivi : appli d'échéances pour alternants |
|---|---|---|---|
| Page d'atterrissage (landing page) | Une page qui décrit le produit et mesure l'intérêt (inscription, précommande) | L'intérêt pour le produit | Page « bientôt disponible » avec inscription par e-mail |
| Concierge | Le service est rendu **manuellement et ouvertement** à quelques clients | La valeur réelle du service | Envoyer à la main chaque lundi un récapitulatif des échéances à 5 alternants |
| Prototype | Maquette cliquable ou version réduite fonctionnelle | L'utilisabilité | Maquette Figma ou Penpot du calendrier fusionné |

> **Variante parcours C** : pour un produit data (alerte de résiliation pour salles de sport), le concierge consiste à analyser à la main l'export Excel d'une salle, et le prototype est un notebook ou un tableau de bord sur des données synthétiques.

### User stories

Format :

> **En tant que** [persona], **je veux** [action] **afin de** [bénéfice].

Exemple : « En tant qu'alternante, je veux voir mes échéances d'école et d'entreprise dans un seul calendrier afin de ne plus rater un rendu. »

Une bonne user story décrit un besoin de l'utilisateur, pas une tâche technique (« ajouter une base PostgreSQL » n'en est pas une).

### Priorisation MoSCoW

| Catégorie | Signification | Règle pratique pour le MVP |
|---|---|---|
| **Must** | Sans elle, le test de l'hypothèse est impossible | 3 fonctionnalités au maximum |
| **Should** | Importante mais contournable | Après le MVP |
| **Could** | Confort | Plus tard, peut-être |
| **Won't (this time)** | Explicitement exclue de cette version | À écrire noir sur blanc : c'est ce qui protège le périmètre |

### Le critère de réussite

Avant de construire, décidez ce qui prouvera que le test a réussi : **une métrique, un seuil, une durée**.

- Bien formulé : « 40 % des inscrits importent leurs deux calendriers dans les 48 h, sur 30 inscrits, en 2 semaines. »
- Mal formulé : « Les utilisateurs aiment le produit. »

## Activité en binôme : spécification du MVP

**Livrable (dossier noté, critère « Produit minimum ») : la page 3 du gabarit du dossier de projet (fichier Word `gabarit-dossier.docx`), qui contient :**

1. **Hypothèse testée** : reprise de l'hypothèse à risque du module 3.
2. **Type de MVP** choisi, justifié en 2 lignes.
3. **5 user stories** au format « En tant que... je veux... afin de... ».
4. **Tableau MoSCoW** des 5 stories : **3 « Must » au maximum**, et les « Won't » écrits explicitement.
5. **Critère de réussite mesurable** : une métrique, un seuil, une durée.

**Étapes** :

| Temps | Tâche |
|---|---|
| 10 min | Reprendre l'hypothèse et choisir le type de MVP |
| 20 min | Écrire les 5 user stories |
| 10 min | MoSCoW : 3 « Must » au maximum, « Won't » explicites |
| 10 min | Critère de réussite |

**Lien avec la SAÉ de S6** : si le projet fil rouge sert de support à une SAÉ, cette page devient le backlog initial du sprint 1 (voir `guide-enseignant.md`).

## Quiz auto-corrigé (5 questions)

**Q1.** Le but premier d'un MVP est :
- a) de livrer une version 1 complète au plus vite
- b) de tester une hypothèse au moindre coût
- c) d'impressionner les investisseurs
- d) de choisir l'architecture technique

**Q2.** Vous rendez manuellement le service à 5 clients qui savent que c'est fait à la main. C'est un MVP :
- a) page d'atterrissage
- b) concierge
- c) prototype
- d) version 1 complète

**Q3.** Laquelle de ces user stories est correctement formulée ?
- a) « Ajouter une base PostgreSQL »
- b) « En tant qu'alternante, je veux voir mes échéances d'école et d'entreprise dans un seul calendrier afin de ne plus rater un rendu »
- c) « Le système doit être rapide »
- d) « En tant que développeur, je veux utiliser React »

**Q4.** Votre MVP comporte 12 fonctionnalités « indispensables ». Que faire ?
- a) Rien, c'est normal
- b) Revenir à l'hypothèse testée et ne garder que ce qui est nécessaire pour la tester (3 « Must » au maximum)
- c) Recruter un troisième développeur
- d) Repousser la date du test de six mois

**Q5.** Un critère de réussite bien formulé contient :
- a) une intention (« que les utilisateurs aiment le produit »)
- b) une métrique, un seuil et une durée
- c) une liste de fonctionnalités
- d) un budget

### Corrigé

| Q | Réponse | Explication |
|---|---|---|
| 1 | b | Apprendre vite et à bas coût. |
| 2 | b | Service manuel et assumé. |
| 3 | b | Persona, action, bénéfice ; les autres sont des tâches ou exigences techniques. |
| 4 | b | Le périmètre se déduit de l'hypothèse. |
| 5 | b | Mesurable et daté. |

## Pour aller plus loin (facultatif, non évalué)

- **Wizard of Oz** (Magicien d'Oz) : quatrième type de MVP, où l'utilisateur croit utiliser un produit automatique alors qu'un humain opère en coulisse. Ne jamais tromper sur ce qui engage la personne (paiement, données sensibles) et informer les testeurs à la fin du test.
- **Critères INVEST** d'une user story : Indépendante, Négociable, de Valeur, Estimable, Suffisamment petite (Small), Testable.
- **Gherkin** : écrire les critères d'acceptation sous la forme Étant donné / Quand / Alors, pour qu'ils soient testables.

<details><summary>Exemple de critère d'acceptation en Gherkin</summary>

```gherkin
Fonctionnalité: Alerte de conflit d'échéances

  Scénario: Un rendu IUT tombe un jour de présence en entreprise
    Étant donné que Léa a importé son calendrier IUT et son calendrier entreprise
    Et qu'un rendu IUT est prévu le jeudi 12 à 18 h
    Et que Léa est en entreprise le jeudi 12
    Quand le calendrier est synchronisé
    Alors Léa reçoit une notification la veille à 18 h
    Et le rendu apparaît en rouge dans la vue semaine
```

</details>

- **Activation et rétention** : part des inscrits qui vivent la première expérience de valeur, puis part des utilisateurs encore actifs après 1, 4, 12 semaines.
- **North Star Metric** : l'indicateur unique qui reflète la valeur délivrée au client (pour l'appli d'échéances : nombre de conflits signalés à temps par semaine).
- **Vanity metrics** : chiffres flatteurs qui ne guident aucune décision (nombre de téléchargements, de visites, de « likes »).
- Types de MVP (concierge, Magicien d'Oz) : chapitre OpenClassrooms dans `ressources.md`.
- Vidéo complémentaire : [Construire son NSM (North Star Metric) pour piloter l'entreprise](https://www.youtube.com/watch?v=l02mqVIAIYs) (Xerfi Canal, 7:39)
