# Module 4 : Le MVP et le développement produit

**Durée : 2 h 30** · Semaine 3 · Axe R6.01 : positionnement et potentiel commercial (traduction en produit)

## Objectifs pédagogiques

À la fin du module, l'étudiant est capable de :

1. Distinguer quatre types de MVP (landing page, concierge, Wizard of Oz, prototype) et choisir celui qui teste le mieux une hypothèse donnée.
2. Rédiger des user stories au format « En tant que... je veux... afin de... ».
3. Écrire des critères d'acceptation testables en Gherkin (Étant donné / Quand / Alors).
4. Prioriser un backlog avec la méthode MoSCoW et délimiter un MVP de 5 fonctionnalités maximum.
5. Définir des métriques produit (activation, rétention, North Star) et reconnaître les vanity metrics.

## Déroulé (2 h 30)

| Étape | Durée |
|---|---|
| Capsules vidéo (4) | 30 min |
| Lecture : fiche synthèse | 20 min |
| Activité en binôme | 85 min |
| Quiz | 15 min |

Ce module est celui où les étudiants de BUT 3 sont le plus à l'aise : ils connaissent les user stories depuis les SAÉ. L'enjeu est de les relier aux **hypothèses** du module 3, pas de produire un cahier des charges complet.

## Capsules vidéo

Cliquez sur une vignette pour ouvrir la vidéo. Le code d'intégration pour la plateforme de cours (Moodle) est sous chaque vidéo YouTube.

> **À faire par l'enseignant avant publication** : visionner chaque vidéo, noter sa durée exacte et vérifier qu'elle est toujours en ligne et intégrable. Ces vidéos ont été identifiées par leur titre et leur description ; elles n'ont pas encore été visionnées.

### Capsule 4.1 : Qu'est-ce qu'un MVP ?

[![MVP : lance ton produit en 2 semaines au lieu de 6 mois](https://img.youtube.com/vi/C0L2esDlJk0/mqdefault.jpg)](https://www.youtube.com/watch?v=C0L2esDlJk0)

**MVP : lance ton produit en 2 semaines au lieu de 6 mois** · YouTube · [voir sur YouTube](https://www.youtube.com/watch?v=C0L2esDlJk0)

_À compléter par le chapitre OpenClassrooms sur les types de MVP (lien dans ressources.md)._

<details><summary>Code d'intégration (Moodle, page HTML)</summary>

```html
<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/C0L2esDlJk0" title="MVP : lance ton produit en 2 semaines au lieu de 6 mois" frameborder="0" allow="accelerometer; encrypted-media; picture-in-picture" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
```

</details>

### Capsule 4.2 : Rédiger des user stories

[![User stories : comment les créer (La Minute Agile Scrum #41)](https://img.youtube.com/vi/552ktnzHaDg/mqdefault.jpg)](https://www.youtube.com/watch?v=552ktnzHaDg)

**User stories : comment les créer (La Minute Agile Scrum #41)** · La Minute Agile Scrum · [voir sur YouTube](https://www.youtube.com/watch?v=552ktnzHaDg)

_Format court. Critères d'acceptation : chapitre OpenClassrooms (lien dans ressources.md)._

<details><summary>Code d'intégration (Moodle, page HTML)</summary>

```html
<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/552ktnzHaDg" title="User stories : comment les créer (La Minute Agile Scrum #41)" frameborder="0" allow="accelerometer; encrypted-media; picture-in-picture" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
```

</details>

### Capsule 4.3 : Prioriser avec MoSCoW

[![Prioriser avec la méthode MoSCoW](https://img.youtube.com/vi/VHCanLQqj-I/mqdefault.jpg)](https://www.youtube.com/watch?v=VHCanLQqj-I)

**Prioriser avec la méthode MoSCoW** · YouTube · [voir sur YouTube](https://www.youtube.com/watch?v=VHCanLQqj-I)

<details><summary>Code d'intégration (Moodle, page HTML)</summary>

```html
<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/VHCanLQqj-I" title="Prioriser avec la méthode MoSCoW" frameborder="0" allow="accelerometer; encrypted-media; picture-in-picture" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
```

</details>

### Capsule 4.4 : La North Star Metric

[![Piloter l'entreprise avec la North Star Metric (Isabelle Barth)](https://img.youtube.com/vi/oVQLty1nH0o/mqdefault.jpg)](https://www.youtube.com/watch?v=oVQLty1nH0o)

**Piloter l'entreprise avec la North Star Metric (Isabelle Barth)** · Xerfi Canal · [voir sur YouTube](https://www.youtube.com/watch?v=oVQLty1nH0o)

<details><summary>Code d'intégration (Moodle, page HTML)</summary>

```html
<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/oVQLty1nH0o" title="Piloter l'entreprise avec la North Star Metric (Isabelle Barth)" frameborder="0" allow="accelerometer; encrypted-media; picture-in-picture" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
```

</details>

## Fiche synthèse

### Les types de MVP

Le MVP n'est pas une « version 1 bâclée » : c'est **le moyen le moins coûteux de tester une hypothèse**.

| Type | Principe | Teste surtout | Exemple A | Exemple C |
|---|---|---|---|---|
| Landing page | Une page qui décrit le produit et mesure l'intérêt (inscription, précommande) | Désirabilité | Page « bientôt disponible » de l'appli d'échéances | Page qui propose un « rapport de risque de résiliation gratuit » |
| Concierge | Le service est rendu **manuellement et ouvertement** à quelques clients | Valeur réelle du service | Envoyer à la main chaque lundi un récapitulatif des échéances à 5 alternants | Analyser à la main l'export Excel d'une salle et lui envoyer la liste des abonnés à risque |
| Wizard of Oz | L'utilisateur croit utiliser un produit automatique ; un humain opère en coulisse | Usage et attentes | Interface d'alerte dont les notifications sont déclenchées à la main | Tableau de bord dont les « prédictions » sont calculées à la main dans un notebook |
| Prototype | Maquette cliquable ou version réduite fonctionnelle | Utilisabilité, faisabilité | Maquette Figma ou Penpot | Notebook partagé, tableau de bord Metabase sur données synthétiques |

**Éthique du Wizard of Oz** : ne jamais tromper sur ce qui engage la personne (paiement, données sensibles). Informez les testeurs à la fin du test.

### User stories et critères d'acceptation

Format :

> **En tant que** [persona], **je veux** [action] **afin de** [bénéfice].

Critères INVEST : Indépendante, Négociable, de Valeur, Estimable, Suffisamment petite (Small), Testable.

Critère d'acceptation en **Gherkin** :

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

```gherkin
Fonctionnalité: Liste hebdomadaire des abonnés à risque

  Scénario: Un abonné ne vient plus depuis trois semaines
    Étant donné qu'un abonné venait en moyenne deux fois par semaine
    Et qu'il n'a pas badgé depuis 21 jours
    Quand le rapport du lundi est généré
    Alors l'abonné figure dans la liste « risque élevé »
    Et la liste indique sa date de dernière venue
```

### Priorisation MoSCoW

| Catégorie | Signification | Règle pratique pour le MVP |
|---|---|---|
| **Must** | Sans elle, le test de l'hypothèse est impossible | 3 à 5 fonctionnalités, pas plus |
| **Should** | Importante mais contournable | Après le MVP |
| **Could** | Confort | Plus tard, peut-être |
| **Won't (this time)** | Explicitement exclue de cette version | À écrire noir sur blanc : c'est ce qui protège le périmètre |

### Métriques produit

- **Activation** : part des inscrits qui vivent la première expérience de valeur (« moment aha »). Exemple A : a importé ses deux calendriers. Exemple C : a consulté son premier rapport.
- **Rétention** : part des utilisateurs encore actifs après 1, 4, 12 semaines. C'est la meilleure preuve de valeur.
- **North Star metric** : l'indicateur unique qui reflète la valeur délivrée au client. Exemple A : nombre de conflits signalés à temps par semaine. Exemple C : nombre d'abonnés à risque contactés par les salles.
- **Vanity metrics** : chiffres flatteurs qui ne guident aucune décision (nombre de téléchargements, de visites, de « likes »). Préférez des taux et des cohortes.

## Activité en binôme : spécification du MVP

**Livrable (dossier noté, critère « périmètre MVP ») : un fichier `mvp.md` contenant :**

1. **Hypothèse testée** : reprise de l'une des deux hypothèses à risque du module 3.
2. **Type de MVP** choisi et justification (5 lignes).
3. **8 user stories** au format « En tant que... je veux... afin de... », dont **au moins 3 avec un critère d'acceptation en Gherkin**.
4. **Tableau MoSCoW** des 8 stories.
5. **Périmètre MVP** : **5 fonctionnalités maximum** (les Must), et la liste explicite des Won't.
6. **Critère de réussite mesurable** : une métrique, un seuil, une durée. Exemple : « 40 % des inscrits activent (import des deux calendriers) dans les 48 h, sur 30 inscrits, en 2 semaines. »
7. **Métriques** : North Star retenue + une vanity metric que vous vous engagez à **ne pas** suivre.

**Étapes** :

| Temps | Tâche |
|---|---|
| 15 min | Choisir l'hypothèse et le type de MVP |
| 30 min | Écrire les 8 user stories |
| 15 min | Rédiger 3 critères Gherkin |
| 15 min | MoSCoW, périmètre, Won't |
| 10 min | Critère de réussite et métriques |

**Lien avec la SAÉ de S6** : si le projet fil rouge sert de support à une SAÉ, ce fichier devient le backlog initial du sprint 1 (voir `guide-enseignant.md`).

## Quiz auto-corrigé (10 questions)

**Q1.** Le but premier d'un MVP est :
- a) de livrer une version 1 complète au plus vite
- b) de tester une hypothèse au moindre coût
- c) d'impressionner les investisseurs
- d) de choisir l'architecture technique

**Q2.** Vous rendez manuellement le service à 5 clients qui savent que c'est fait à la main. C'est un MVP :
- a) Wizard of Oz
- b) concierge
- c) landing page
- d) prototype

**Q3.** Les utilisateurs pensent utiliser un algorithme, mais un membre de l'équipe produit les résultats en coulisse. C'est un MVP :
- a) concierge
- b) Wizard of Oz
- c) A/B test
- d) freemium

**Q4.** Laquelle de ces user stories est correctement formulée ?
- a) « Ajouter une base PostgreSQL »
- b) « En tant que gérant de salle, je veux recevoir chaque lundi la liste des abonnés à risque afin de les relancer avant qu'ils ne résilient »
- c) « Le système doit être rapide »
- d) « En tant que développeur, je veux utiliser React »

**Q5.** Dans un scénario Gherkin, le mot-clé « Quand » introduit :
- a) le contexte initial
- b) l'action ou l'événement déclencheur
- c) le résultat attendu
- d) le nom de la fonctionnalité

**Q6.** Dans MoSCoW, la catégorie « Won't » signifie :
- a) la fonctionnalité ne sera jamais développée
- b) la fonctionnalité est explicitement exclue de cette version
- c) la fonctionnalité est optionnelle
- d) la fonctionnalité est trop difficile

**Q7.** Laquelle est une vanity metric ?
- a) Taux de rétention à 4 semaines
- b) Nombre total de téléchargements depuis le lancement
- c) Taux d'activation à 48 h
- d) Part des utilisateurs qui passent en offre payante

**Q8.** La North Star metric doit :
- a) être le chiffre d'affaires
- b) refléter la valeur réellement délivrée au client
- c) toujours être le nombre d'utilisateurs
- d) changer chaque semaine

**Q9.** Un critère de réussite bien formulé contient :
- a) une intention (« que les utilisateurs aiment le produit »)
- b) une métrique, un seuil et une durée
- c) une liste de fonctionnalités
- d) un budget

**Q10.** Votre MVP comporte 12 fonctionnalités « indispensables ». Que faire ?
- a) Rien, c'est normal
- b) Revenir à l'hypothèse testée et ne garder que ce qui est nécessaire pour la tester (5 maximum)
- c) Recruter un troisième développeur
- d) Repousser la date du test de six mois

### Corrigé

| Q | Réponse | Explication |
|---|---|---|
| 1 | b | Apprendre vite et à bas coût. |
| 2 | b | Service manuel et assumé. |
| 3 | b | Automatisation simulée. |
| 4 | b | Persona, action, bénéfice ; les autres sont des tâches ou exigences techniques. |
| 5 | b | Étant donné = contexte, Quand = action, Alors = résultat. |
| 6 | b | Exclue cette fois, pas forcément pour toujours. |
| 7 | b | Cumul flatteur qui ne dit rien de l'usage. |
| 8 | b | Indicateur de valeur client. |
| 9 | b | Mesurable et daté. |
| 10 | b | Le périmètre se déduit de l'hypothèse. |
