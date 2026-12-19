# Installer le SPOC sur EPREL (Moodle UPEC)

Ce dossier contient tout ce qu'il faut pour monter le SPOC dans un espace de cours EPREL, sans rien ressaisir.

| Fichier | Usage dans Moodle |
|---|---|
| `gift/quiz-module-1.gift` à `quiz-module-6.gift` | Import dans la **banque de questions** (58 questions avec rétroaction) |
| `pages/module-1.html` à `module-6.html` | Contenu des ressources **Page** (objectifs, vidéos, fiche synthèse, activité) |
| `pages/evaluation.html` | Page « Modalités d'évaluation » |
| `pages/ressources.html` | Page « Ressources » (médiathèque, livres, outils, institutions) |

Temps d'installation estimé : 2 h à 2 h 30 la première fois.

## État de l'installation (19 décembre 2026)

Cours EPREL id 25821, « R6.01 Initiation à l'entrepreneuriat (SPOC) - BUT Info S6 parcours A et C », catégorie IUT Créteil Vitry / BUT.

- [x] Étape 0 : espace de cours créé
- [x] Sections : Vue d'ensemble + 6 modules (avec semaine) + « Évaluation finale », toutes nommées
- [x] Étape 3 : 8 pages en ligne (modules 1 à 6, « Modalités d'évaluation » dans la dernière section, « Ressources » dans Vue d'ensemble)
- [ ] Étape 4 : import des 6 fichiers GIFT, puis 6 tests
- [ ] Étape 2 : groupes et groupement « Binômes SPOC »
- [ ] Étapes 5 et 6 : devoirs intermédiaires et devoir final avec grille
- [ ] Étapes 7 à 9 : carnet de notes, calendrier, vue étudiant

Ordre conseillé pour finir : étape 4, étape 2, étapes 5 et 6, puis 7 à 9 (environ 1 h).

> Les noms de menus ci-dessous sont ceux de Moodle 4.x en français. Ils peuvent légèrement varier selon la version et le thème d'EPREL.

## Étape 0 : obtenir l'espace de cours

Demander à l'équipe qui gère EPREL à l'UPEC la création d'un espace de cours (par exemple « R6.01 Initiation à l'entrepreneuriat, BUT Info S6 A et C »), avec vous comme enseignant éditeur, et l'inscription des étudiants de S6 parcours A et C (cohortes ou inscription manuelle).

## Étape 1 : paramètres du cours

**Paramètres** du cours :
- Format : **Thématique** (ou « Sections personnalisées » selon la version).
- Nombre de sections : **8**.
- Suivi d'achèvement : **Oui**.
- Mode de groupe : **Groupes séparés**, imposé : **Non**.

Renommer les sections :

| Section | Titre | Contenu à créer |
|---|---|---|
| 0 | Présentation | Forum Annonces (existe déjà), forum « Questions sur le SPOC », Page « Modalités d'évaluation », Page « Ressources » |
| 1 | Semaine 1 · Module 1 : écosystème startup | Page, Test, Devoir (carte de l'écosystème) |
| 2 | Semaine 1 · Module 2 : de l'idée à l'opportunité | Page, Test, Devoir (fiche problème) |
| 3 | Semaine 2 · Module 3 : business model | Page, Test, Devoir (BMC) |
| 4 | Semaine 3 · Module 4 : MVP | Page, Test, Devoir (spécification MVP) |
| 5 | Semaine 3 · Module 5 : financer, protéger, structurer | Page, Test, Devoir (budget et statut) |
| 6 | Semaine 4 · Module 6 : pitcher et lancer | Page, Test |
| 7 | Évaluation finale | Devoir « Dossier de projet + pitch vidéo », avec grille critériée |

## Étape 2 : les binômes (groupes)

**Participants > Groupes** :
1. **Créer des groupes automatiquement** : « Membres par groupe » = 2, nommage `Binôme @`. Pour laisser les étudiants choisir leur binôme : créer les groupes vides et utiliser l'activité « Choix de groupe » si elle est installée sur EPREL, sinon recueillir les binômes par un sondage puis les créer à la main.
2. Créer un **groupement** « Binômes SPOC » contenant tous ces groupes.

Les devoirs utiliseront ce groupement pour la **remise en groupe**.

## Étape 3 : les pages de contenu

Pour chaque module (sections 1 à 6) : **Ajouter une activité ou ressource > Page**.

1. Nom : le titre du module (par exemple « Module 1 : L'entrepreneuriat et l'écosystème startup tech »).
2. Dans **Contenu de la page**, ouvrir l'éditeur en mode code (bouton `< >` ou « Code source HTML »).
3. Ouvrir `pages/module-N.html` dans un éditeur de texte, **tout copier**, coller, enregistrer.

**Vidéos** : la page contient les liens YouTube. Sur Moodle, le filtre **Plugins multimédia** (activé par défaut) transforme chaque lien YouTube en lecteur intégré. Si les liens restent de simples liens :
- vérifier que le filtre « Plugins multimédia » est actif dans le cours (**Plus > Filtres**) ;
- ou remplacer le lien par le code `<iframe>` fourni dans le module correspondant du dépôt GitHub (bloc « Code d'intégration ») ; certaines plateformes Moodle retirent les iframes collées par les enseignants, auquel cas garder les liens.

Faire de même dans la section 0 avec `pages/evaluation.html` et `pages/ressources.html`.

Achèvement de chaque Page : « L'étudiant doit afficher cette activité ».

## Étape 4 : les quiz

### 4.1 Importer les questions (une seule fois)

**Plus > Banque de questions > Importer** (dans Moodle 4.3 et suivants : **Plus > Banque de questions**, puis menu déroulant **Importer**) :
1. Format : **GIFT**.
2. Fichier : `quiz-module-1.gift`, puis **Importer** et **Continuer**.
3. Recommencer pour les modules 2 à 6.

Chaque fichier crée automatiquement sa catégorie « SPOC entrepreneuriat / Module N ». Vérifier dans la banque : 10 questions par module (8 pour le module 6).

### 4.2 Créer un test par module

**Ajouter une activité > Test**, dans chaque section 1 à 6 :

| Réglage | Valeur conseillée |
|---|---|
| Nom | Quiz module N |
| Note | Formative : poids 0 dans le carnet (voir étape 7) |
| Tentatives autorisées | Illimité |
| Méthode d'évaluation | Note la plus haute |
| Comportement des questions | **Feedback immédiat** (l'étudiant voit la correction après chaque question) |
| Options de relecture | Tout cocher « Immédiatement après la tentative » |
| Mélanger les réponses | Oui |
| Achèvement | Recevoir une note, ou note de passage 6/10 si vous voulez l'exiger |
| Temps | Pas de limite (accessibilité) |

Puis **Questions > Ajouter > depuis la banque de questions**, choisir la catégorie du module, tout sélectionner.

## Étape 5 : les devoirs intermédiaires (livrables des modules 1 à 5)

**Ajouter une activité > Devoir** dans les sections 1 à 5 :

| Section | Nom du devoir | Fichiers attendus | Date limite |
|---|---|---|---|
| 1 | Carte de l'écosystème | Image ou PDF + commentaire | Fin de semaine 1 |
| 2 | Fiche problème, persona et preuves | `probleme.md` ou PDF | Fin de semaine 2 |
| 3 | Business Model Canvas et hypothèses | `business-model.md` ou PDF | Fin de semaine 2 |
| 4 | Spécification du MVP | `mvp.md` ou PDF | Fin de semaine 3 |
| 5 | Budget, statut, PI et RGPD | PDF + tableur | Fin de semaine 3 |

Réglages communs :
- Consignes : copier la section « Activité en binôme » de la page du module.
- Types de remise : **Remises de fichiers** (et texte en ligne pour le commentaire).
- **Réglages de remise en groupe** : « Les étudiants remettent leur travail en groupe » = **Oui** ; « Groupement pour les groupes d'étudiants » = **Binômes SPOC**.
- Note : **Aucune** ou « Échelle » non incluse dans la note finale (ces devoirs sont formatifs, avec un retour écrit) ; le dossier final reprendra les livrables améliorés.
- Feedback : **Commentaires** activés.

## Étape 6 : l'évaluation finale

Dans la section 7, un **Devoir** « Évaluation finale : dossier de projet et pitch vidéo » :
- Remise en groupe : Oui, groupement Binômes SPOC.
- Fichiers acceptés : PDF, tableur, MP4. **Taille du pitch vidéo** : une vidéo de 3 min pèse souvent 50 à 300 Mo. Si la limite d'EPREL est plus basse, demander aux étudiants de déposer la vidéo sur la plateforme vidéo de l'université (ou en lien non répertorié) et de coller le lien en texte en ligne.
- Date limite : la veille du départ en stage.
- Méthode d'évaluation avancée : **Grille d'évaluation critériée** (« Rubric »).

### Grille critériée à saisir

Moodle additionne les points de la grille. Pour respecter la pondération 60/40 d'`evaluation.md`, les coefficients sont intégrés dans les points (total sur 100) :

| Critère | Niveau 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 1. Problème validé (15 %) | 0 | 3 | 6 | 9 | 12 | 15 |
| 2. Cohérence du BMC (15 %) | 0 | 3 | 6 | 9 | 12 | 15 |
| 3. Périmètre MVP (15 %) | 0 | 3 | 6 | 9 | 12 | 15 |
| 4. Réalisme du budget (15 %) | 0 | 3 | 6 | 9 | 12 | 15 |
| 5. Qualité du pitch (30 %) | 0 | 6 | 12 | 18 | 24 | 30 |
| 6. Travail en binôme (10 %) | 0 | 2 | 4 | 6 | 8 | 10 |

Note maximale du devoir : **100** (Moodle convertit ensuite en /20 dans le carnet si vous le souhaitez). Le texte de chaque niveau est dans `evaluation.md` (descripteurs 0, 1, 3 et 5 ; les niveaux 2 et 4 sont intermédiaires).

Après création, **Enregistrer comme modèle** la grille pour la réutiliser l'année suivante.

**Note individuelle** : la remise en groupe permet, au moment de noter, de décocher « Appliquer la note et le feedback à tout le groupe » pour moduler la note d'un étudiant (voir `evaluation.md`).

## Étape 7 : carnet de notes

**Notes > Configuration du carnet de notes** :
- Les 6 tests : coefficient **0** (formatifs).
- Les devoirs intermédiaires : coefficient **0**.
- Évaluation finale : coefficient **1**.

## Étape 8 : calendrier et ouverture progressive

Pour guider le rythme sur 4 semaines sans bloquer personne, régler sur chaque section une **restriction d'accès par date** (ouverture le lundi de la semaine prévue), ou bien laisser tout ouvert et utiliser seulement les dates limites des devoirs. Le calendrier détaillé est dans `guide-enseignant.md`.

Option : restreindre l'accès au module N+1 à l'achèvement du quiz N. C'est déconseillé pour un parcours aussi court, car un étudiant bloqué perd une semaine.

## Étape 9 : vérifier en vue étudiant

**Changer de rôle > Étudiant** (menu du profil), puis parcourir :
- chaque Page : les vidéos s'affichent-elles en lecteur intégré ?
- un quiz complet : rétroaction après chaque question ?
- un devoir : la remise en groupe est-elle proposée ?

## Accessibilité

- Laisser les tests **sans limite de temps** ; pour les étudiants bénéficiant d'un tiers temps, utiliser les **dérogations utilisateur** des devoirs (délais).
- Les vidéos Bpifrance et Xerfi disposent généralement de sous-titres automatiques : les vérifier.
- Le texte de chaque Page est structuré par titres : lisible au lecteur d'écran.

## Mettre à jour le cours l'année suivante

Les fichiers de ce dossier sont générés depuis les fichiers `modules/*.md` du dépôt. Après une modification des modules, il suffit de recoller la Page concernée et de réimporter le fichier GIFT modifié (en supprimant d'abord les anciennes questions de la catégorie). Une fois le cours monté, faire une **Sauvegarde** de l'espace (fichier `.mbz`) : elle permet de le restaurer à l'identique l'année suivante.
