# Installer le SPOC sur EPREL (Moodle UPEC)

Ce dossier contient tout ce qu'il faut pour monter le SPOC dans un espace de cours EPREL, sans rien ressaisir.

| Fichier | Usage dans Moodle |
|---|---|
| `gift/quiz-module-1.gift` à `quiz-module-6.gift` | Import dans la **banque de questions** (30 questions avec rétroaction, 5 par module) |
| `pages/module-1.html` à `module-6.html` | Contenu des ressources **Page** (objectifs, vidéos, fiche synthèse, activité) |
| `pages/introduction.html` | Page « À lire d'abord : pourquoi ce cours ? », en tête de la section 0 (en ligne depuis le 22 décembre 2026) |
| `pages/evaluation.html` | Page « Modalités d'évaluation » |
| `pages/ressources.html` | Page « Ressources » (médiathèque, livres, outils, institutions) |
| `../gabarit-dossier.docx` | Fichier Word à déposer dans la section 0 : le gabarit du dossier de projet (5 pages) que les binômes remplissent |

Temps d'installation estimé : 2 h à 2 h 30 la première fois.

## Version simplifiée (22 décembre 2026)

Le SPOC a été allégé : environ 10 h au lieu de 14 h, une page à rendre par module, quiz de 5 questions, grille de 5 critères sur 4. Conséquences pour l'installation :

- [x] les 8 pages en ligne ont été remplacées par la version simplifiée, tableaux stylés (22 décembre 2026) ;
- [x] les sections 3 et 4 sont renommées (« Le modèle économique », « Le produit minimum (MVP) ») ;
- [x] `gabarit-dossier.docx` est déposé dans « Vue d'ensemble » (ressource « Gabarit du dossier de projet ») ;
- [x] la page « À lire d'abord : pourquoi ce cours ? » est en tête de « Vue d'ensemble », annoncée par un encadré « Commencez ici » (résumé de la section 0), et **les sections des modules 1 à 6 et de l'évaluation finale sont verrouillées tant que l'étudiant ne l'a pas ouverte** (restriction d'accès par achèvement, posée sur chaque section) ;
- le reste de la liste ci-dessous est inchangé (quiz, groupes, devoirs, carnet de notes, vue étudiant).

Après toute modification d'une page : relancer `py -3.12 moodle/style_tableaux.py` avant de la recoller, sinon les tableaux s'affichent sans bordures. La page « Ressources » en ligne ne contient pas les trois rubriques réservées à l'enseignant (vérification des références, critères de remplacement, bonnes pratiques d'intégration).

## Deux promos, deux rythmes : FI et FA (22 décembre 2026)

Effectif 2026-2027 : 39 étudiants inscrits en formation initiale (FI) et 25 alternants (FA), répartis dans les groupes FI et FA le 22 décembre 2026, parcours A ou C. Les alternants ne sont en formation qu'une semaine sur deux environ : même contenu, mais calendrier distinct et binômes séparés.

- [x] deux groupes promo **FA** et **FI** (à remplir à l'inscription des étudiants : c'est ce qui donne accès au bon choix de binôme) ;
- [x] 20 groupes « FI · Binôme 01 à 20 » et 13 groupes « FA · Binôme 01 à 13 », tous dans le groupement « Binômes SPOC » (les devoirs n'ont donc pas changé) ;
- [x] deux activités « Choix du binôme (FI) » et « Choix du binôme (FA) », chacune réservée à sa promo et invisible pour l'autre ;
- [x] dates 2026-2027 posées le 22 décembre 2026 : chaque devoir porte la date des FI, et une dérogation de groupe (groupe FA) donne leur date aux alternants.

| Échéance (23 h 59) | FI3 | FA3 |
|---|---|---|
| Clôture du choix du binôme | ven. 5 février 2027 | ven. 5 février 2027 |
| Devoir du module 1 | dim. 7 février | dim. 7 février |
| Dossier, pages 1 et 2 | dim. 14 février | dim. 28 février |
| Dossier, pages 3 et 4 | dim. 21 février | dim. 14 mars |
| Dossier final et pitch | ven. 5 mars (stage le 8 mars) | dim. 21 mars |

FI3 : S6 du 1er février (semaine 5) au départ en stage le 8 mars ; 4 semaines de SPOC et une semaine de marge. FA3 : ils démarrent le SPOC en même temps que les FI, le 1er février (décision du responsable du cours, 22 décembre 2026). Leurs échéances suivent leurs semaines de formation des 1er février, 22 février, 8 mars et 15 mars ; aucune ne tombe pendant une période en entreprise. Pour les modifier : Devoir > Plus > Dérogations > Dérogations de groupe.

## État de l'installation (19 décembre 2026)

Cours EPREL id 25821, « R6.01 Initiation à l'entrepreneuriat (SPOC) - BUT Info S6 parcours A et C », catégorie IUT Créteil Vitry / BUT.

- [x] Étape 0 : espace de cours créé
- [x] Sections : Vue d'ensemble + 6 modules (avec semaine) + « Évaluation finale », toutes nommées
- [x] Étape 3 : 8 pages en ligne (modules 1 à 6, « Modalités d'évaluation » dans la dernière section, « Ressources » dans Vue d'ensemble)
- [x] Étape 4 : 30 questions importées (6 catégories « SPOC entrepreneuriat / Module N ») et 6 tests « Quiz module N » créés le 22 décembre 2026 (tentatives illimitées, note la plus haute, feedback immédiat, réponses mélangées, sans limite de temps, note sur 5). Restent à régler : l'achèvement des tests et leur coefficient 0 dans le carnet de notes (étape 7)
- [x] Étape 2 : 30 groupes vides « Binôme 01 » à « Binôme 30 », groupement « Binômes SPOC » et activité « Choix du binôme » dans Vue d'ensemble (2 places par binôme, changement autorisé, résultats nominatifs), créés le 22 décembre 2026. **Reste à fixer la date de clôture du choix** (fin de semaine 1), puis à affecter à la main les étudiants restés seuls (trinôme si l'effectif est impair) et à supprimer les groupes vides. Les quiz ont leur achèvement (« recevoir une note ») et un coefficient 0 dans le carnet
- [x] Étapes 5 et 6 : 5 devoirs intermédiaires non notés (sections 1 à 5) et devoir final sur 20 (section 7) créés le 22 décembre 2026, tous en remise de groupe sur « Binômes SPOC » (groupe obligatoire pour déposer), fichiers + texte en ligne, achèvement à la remise. Devoir final : grille « 5 critères notés sur 4 » prête à l'usage, accès conditionné aux 6 quiz terminés. **Aucune date limite n'est posée** : à fixer quand le calendrier sera connu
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
| 1 | Semaine 1 · Module 1 : écosystème startup | Page, Test, Devoir (problèmes vécus et structures repérées) |
| 2 | Semaine 1 · Module 2 : de l'idée à l'opportunité | Page, Test, Devoir (fiche problème) |
| 3 | Semaine 2 · Module 3 : le modèle économique | Page, Test, Devoir (page 2 du dossier) |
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

Chaque fichier crée automatiquement sa catégorie « SPOC entrepreneuriat / Module N ». Vérifier dans la banque : 5 questions par module.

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
| Achèvement | Recevoir une note, ou note de passage 3/5 si vous voulez l'exiger |
| Temps | Pas de limite (accessibilité) |

Puis **Questions > Ajouter > depuis la banque de questions**, choisir la catégorie du module, tout sélectionner.

## Étape 5 : les devoirs intermédiaires (livrables des modules 1 à 5)

**Ajouter une activité > Devoir** dans les sections 1 à 5 :

| Section | Nom du devoir | Fichiers attendus | Date limite |
|---|---|---|---|
| 1 | Problèmes vécus et structures repérées | Texte en ligne ou PDF (une demi-page) | Fin de semaine 1 |
| 2 | Dossier, page 1 : le problème | PDF ou Word | Fin de semaine 2 |
| 3 | Dossier, page 2 : le modèle économique | PDF ou Word | Fin de semaine 2 |
| 4 | Dossier, page 3 : le produit minimum | PDF ou Word | Fin de semaine 3 |
| 5 | Dossier, page 4 : l'argent et le droit | PDF ou Word | Fin de semaine 3 |

Réglages communs :
- Consignes : copier la section « Activité en binôme » de la page du module.
- Types de remise : **Remises de fichiers** (et texte en ligne pour le commentaire).
- **Réglages de remise en groupe** : « Les étudiants remettent leur travail en groupe » = **Oui** ; « Groupement pour les groupes d'étudiants » = **Binômes SPOC**.
- Note : **Aucune** ou « Échelle » non incluse dans la note finale (ces devoirs sont formatifs, avec un retour écrit) ; le dossier final reprendra les livrables améliorés.
- Feedback : **Commentaires** activés.

## Étape 6 : l'évaluation finale

Dans la section 7, un **Devoir** « Évaluation finale : dossier de projet et pitch vidéo » :
- Remise en groupe : Oui, groupement Binômes SPOC.
- Fichiers acceptés : PDF, Word, MP4. **Taille du pitch vidéo** : une vidéo de 2 min pèse souvent 30 à 200 Mo. Si la limite d'EPREL est plus basse, demander aux étudiants de déposer la vidéo sur la plateforme vidéo de l'université (ou en lien non répertorié) et de coller le lien en texte en ligne.
- Date limite : la veille du départ en stage.
- Méthode d'évaluation avancée : **Grille d'évaluation critériée** (« Rubric »).

### Grille critériée à saisir

Cinq critères notés de 0 à 4, sans coefficient : Moodle additionne les points, le total est directement sur 20.

| Critère | Niveau 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 1. Problème validé | 0 | 1 | 2 | 3 | 4 |
| 2. Modèle économique et budget | 0 | 1 | 2 | 3 | 4 |
| 3. Produit minimum | 0 | 1 | 2 | 3 | 4 |
| 4. Clarté du récit | 0 | 1 | 2 | 3 | 4 |
| 5. Forme et travail à deux | 0 | 1 | 2 | 3 | 4 |

Note maximale du devoir : **20**. Le texte de chaque niveau est dans `evaluation.md` (descripteurs 0, 2 et 4 ; les niveaux 1 et 3 sont intermédiaires).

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
