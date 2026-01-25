# Document d'Analyse - Institut Caryamil

## 1. Introduction

### 1.1 Présentation du projet

Institut Caryamil est une plateforme web de gestion scolaire conçue pour faciliter la communication et le partage d'informations entre les enseignants et les parents d'élèves. Le système permet de gérer les classes, les élèves, les discussions privées et les communications de groupe via des canaux dédiés à chaque classe.

### 1.2 Objectifs

- Centraliser la communication entre enseignants et parents
- Faciliter le partage de photos et d'informations concernant les élèves
- Offrir un espace de discussion privé pour chaque élève
- Permettre une communication de groupe par classe
- Simplifier la gestion administrative des utilisateurs, classes et élèves

---

<<<<<<< HEAD
## 2. Liste des Fonctionnalités (Livrables)

### 2.1 Gestion des Utilisateurs
=======
## 2. Scénarios d'utilisation

### 2.1 Scénario 1 : Connexion et configuration du profil

**Acteur** : Enseignant ou Parent

**Description** : Un utilisateur souhaite accéder à la plateforme pour la première fois.

**Étapes** :
1. L'administrateur crée un compte utilisateur avec un rôle (enseignant ou parent)
2. L'utilisateur reçoit ses identifiants de connexion
3. L'utilisateur se connecte via la page de login
4. Le système affiche un message de bienvenue personnalisé
5. L'utilisateur accède au tableau de bord correspondant à son rôle

**Résultat** : L'utilisateur peut accéder aux fonctionnalités autorisées selon son rôle.

---

### 2.2 Scénario 2 : Création et gestion des classes (Enseignant)

**Acteur** : Administrateur

**Description** : L'administrateur souhaite créer une nouvelle classe et y affecter un enseignant.

**Étapes** :
1. L'administrateur accède au panneau d'administration
2. Il remplit le formulaire de création de classe (nom, niveau, enseignant)
3. Le système crée automatiquement un canal de communication pour la classe
4. La classe est visible dans la liste des classes
5. L'enseignant affecté peut maintenant voir la classe dans son tableau de bord

**Résultat** : Une nouvelle classe est créée avec son canal de communication associé.

---

### 2.3 Scénario 3 : Ajout d'un élève et liaison aux parents

**Acteur** : Administrateur

**Description** : L'administrateur souhaite ajouter un nouvel élève et le lier à ses parents.

**Étapes** :
1. L'administrateur accède au formulaire de création d'élève
2. Il saisit les informations de l'élève (prénom, nom, date de naissance)
3. Il sélectionne la classe de l'élève
4. Il associe un ou plusieurs parents déjà créés
5. Le système enregistre l'élève et les relations parent-enfant

**Résultat** : L'élève est créé et ses parents peuvent maintenant voir les informations le concernant.

---

### 2.4 Scénario 4 : Communication via canal de classe

**Acteur** : Enseignant ou Parent

**Description** : Un enseignant souhaite partager des informations avec tous les parents de sa classe.

**Étapes** :
1. L'enseignant accède à la liste des canaux
2. Il sélectionne le canal correspondant à sa classe
3. Il rédige un message avec possibilité d'ajouter des images
4. Il publie le message
5. Tous les parents d'élèves de cette classe reçoivent la notification (visuelle sur la plateforme)
6. Les parents peuvent consulter le message et les images partagées

**Résultat** : Tous les parents de la classe sont informés simultanément.

---

### 2.5 Scénario 5 : Discussion privée concernant un élève

**Acteur** : Enseignant et Parent

**Description** : Un enseignant souhaite discuter en privé avec les parents d'un élève spécifique.

**Étapes** :
1. L'enseignant crée une nouvelle discussion privée
2. Il saisit le titre de la discussion
3. Il sélectionne l'élève concerné
4. Le système ajoute automatiquement les parents de l'élève comme participants
5. L'enseignant rédige son premier message
6. Les parents peuvent répondre dans cette discussion privée
7. Tous les messages sont horodatés et conservés dans l'historique

**Résultat** : Une discussion privée est établie entre l'enseignant et les parents de l'élève.

---

### 2.6 Scénario 6 : Consultation des photos par les parents

**Acteur** : Parent

**Description** : Un parent souhaite consulter les photos partagées concernant son enfant.

**Étapes** :
1. Le parent se connecte et accède au tableau de bord
2. Il clique sur "Galerie de photos"
3. Le système affiche toutes les photos partagées dans :
   - Les canaux des classes de ses enfants
   - Les discussions privées auxquelles il participe
4. Le parent peut voir les photos avec leur contexte (date, auteur, description)

**Résultat** : Le parent visualise toutes les photos pertinentes pour ses enfants.

---

### 2.7 Scénario 7 : Gestion des utilisateurs (Administrateur)

**Acteur** : Administrateur

**Description** : L'administrateur souhaite gérer les comptes utilisateurs.

**Étapes** :
1. L'administrateur accède au panneau d'administration
2. Il peut :
   - Créer de nouveaux utilisateurs (enseignants ou parents)
   - Modifier les informations d'un utilisateur existant
   - Changer le rôle d'un utilisateur
   - Supprimer un compte utilisateur
3. Les modifications sont appliquées immédiatement

**Résultat** : Les comptes utilisateurs sont gérés de manière centralisée.

---

### 2.8 Scénario 8 : Ajout d'enseignants invités à un canal

**Acteur** : Enseignant principal de la classe

**Description** : L'enseignant principal souhaite ajouter un autre enseignant (ex: professeur de sport) au canal de sa classe.

**Étapes** :
1. L'enseignant accède au canal de sa classe
2. Il consulte la liste des enseignants disponibles
3. Il sélectionne un enseignant à ajouter comme participant supplémentaire
4. L'enseignant invité peut maintenant participer au canal
5. L'enseignant principal peut également retirer un enseignant invité

**Résultat** : Un enseignant supplémentaire peut communiquer avec les parents de la classe.

---

## 3. Liste des Fonctionnalités (Livrables)

### 3.1 Gestion des Utilisateurs
>>>>>>> bcecce55de3f9762a78c78686682c7dd18ad85c8

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F1.1 | Authentification | Système de connexion sécurisé avec username et mot de passe | **Haute** |
| F1.2 | Gestion des profils | Profils utilisateurs avec rôles (Administrateur, Enseignant, Parent) | **Haute** |
| F1.3 | Création d'utilisateurs | Interface d'administration pour créer des comptes | **Haute** |
| F1.4 | Modification d'utilisateurs | Modification des informations et rôles des utilisateurs | **Moyenne** |
| F1.5 | Suppression d'utilisateurs | Suppression de comptes avec gestion des dépendances | **Moyenne** |
| F1.6 | Messages de bienvenue | Affichage de messages personnalisés à la connexion | **Basse** |

<<<<<<< HEAD
### 2.2 Gestion des Classes
=======
### 3.2 Gestion des Classes
>>>>>>> bcecce55de3f9762a78c78686682c7dd18ad85c8

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F2.1 | Création de classes | Création de classes avec nom, niveau et enseignant | **Haute** |
| F2.2 | Modification de classes | Modification des informations d'une classe | **Moyenne** |
| F2.3 | Suppression de classes | Suppression de classes avec gestion des élèves et canaux | **Moyenne** |
| F2.4 | Affectation d'enseignants | Attribution d'un enseignant responsable par classe | **Haute** |
| F2.5 | Création automatique de canal | Création automatique d'un canal de communication à la création d'une classe | **Haute** |

<<<<<<< HEAD
### 2.3 Gestion des Élèves
=======
### 3.3 Gestion des Élèves
>>>>>>> bcecce55de3f9762a78c78686682c7dd18ad85c8

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F3.1 | Création d'élèves | Ajout d'élèves avec informations personnelles | **Haute** |
| F3.2 | Modification d'élèves | Modification des informations d'un élève | **Moyenne** |
| F3.3 | Suppression d'élèves | Suppression d'élèves avec gestion des relations | **Moyenne** |
| F3.4 | Association parents-élèves | Liaison Many-to-Many entre élèves et parents | **Haute** |
| F3.5 | Affectation à une classe | Attribution d'un élève à une classe spécifique | **Haute** |

<<<<<<< HEAD
### 2.4 Communication - Discussions Privées
=======
### 3.4 Communication - Discussions Privées
>>>>>>> bcecce55de3f9762a78c78686682c7dd18ad85c8

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F4.1 | Création de discussions | Création de discussions privées par les enseignants | **Haute** |
| F4.2 | Association élève-discussion | Lien d'une discussion à un élève spécifique | **Haute** |
| F4.3 | Ajout automatique des parents | Ajout automatique des parents comme participants | **Haute** |
| F4.4 | Envoi de messages | Interface d'envoi de messages texte | **Haute** |
| F4.5 | Partage d'images | Upload multiple d'images dans les messages | **Moyenne** |
| F4.6 | Historique des messages | Conservation et affichage chronologique des messages | **Haute** |
| F4.7 | Horodatage | Date et heure de création/modification des messages | **Moyenne** |

<<<<<<< HEAD
### 2.5 Communication - Canaux de Classe
=======
### 3.5 Communication - Canaux de Classe
>>>>>>> bcecce55de3f9762a78c78686682c7dd18ad85c8

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F5.1 | Canaux automatiques | Création automatique d'un canal par classe | **Haute** |
| F5.2 | Accès enseignant | Accès automatique pour l'enseignant de la classe | **Haute** |
| F5.3 | Accès parents | Accès automatique pour tous les parents d'élèves de la classe | **Haute** |
| F5.4 | Messages de groupe | Envoi de messages visibles par tous les participants | **Haute** |
| F5.5 | Partage d'images de groupe | Upload d'images visibles par tous | **Moyenne** |
| F5.6 | Ajout d'enseignants invités | Ajout manuel d'autres enseignants au canal | **Moyenne** |
| F5.7 | Retrait d'enseignants invités | Suppression d'enseignants invités du canal | **Basse** |

<<<<<<< HEAD
### 2.6 Gestion des Photos/Médias
=======
### 3.6 Gestion des Photos/Médias
>>>>>>> bcecce55de3f9762a78c78686682c7dd18ad85c8

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F6.1 | Upload d'images | Upload multiple d'images (via messages) | **Haute** |
| F6.2 | Stockage organisé | Organisation des images par date | **Moyenne** |
| F6.3 | Galerie unifiée | Vue centralisée de toutes les photos accessibles | **Moyenne** |
| F6.4 | Pagination | Pagination des photos (20 par page) | **Basse** |
| F6.5 | Métadonnées | Affichage du contexte (auteur, date, discussion/canal) | **Basse** |

<<<<<<< HEAD
### 2.7 Tableaux de Bord
=======
### 3.7 Tableaux de Bord
>>>>>>> bcecce55de3f9762a78c78686682c7dd18ad85c8

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F7.1 | Tableau de bord admin | Vue statistiques globales pour l'administrateur | **Haute** |
| F7.2 | Tableau de bord enseignant | Vue classes, discussions et canaux pour l'enseignant | **Haute** |
| F7.3 | Tableau de bord parent | Vue enfants, photos et discussions pour le parent | **Haute** |
| F7.4 | Statistiques | Affichage de compteurs (classes, élèves, messages, etc.) | **Moyenne** |
| F7.5 | Contenus récents | Affichage des dernières photos et discussions | **Moyenne** |

<<<<<<< HEAD
### 2.8 Interface d'Administration
=======
### 3.8 Interface d'Administration
>>>>>>> bcecce55de3f9762a78c78686682c7dd18ad85c8

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F8.1 | Panneau d'administration | Interface centralisée de gestion | **Haute** |
| F8.2 | Gestion multi-entités | Gestion de tous les utilisateurs, classes et élèves | **Haute** |
| F8.3 | Formulaires CRUD | Création, lecture, modification et suppression | **Haute** |
| F8.4 | Validation des formulaires | Contrôles de saisie et messages d'erreur | **Moyenne** |
| F8.5 | Messages de confirmation | Feedback utilisateur pour toutes les actions | **Moyenne** |

<<<<<<< HEAD
### 2.9 Sécurité et Permissions
=======
### 3.9 Sécurité et Permissions
>>>>>>> bcecce55de3f9762a78c78686682c7dd18ad85c8

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F9.1 | Authentification requise | Protection de toutes les pages par login | **Haute** |
| F9.2 | Contrôle d'accès basé sur les rôles | Restrictions selon le type d'utilisateur | **Haute** |
| F9.3 | Isolation des données | Les parents ne voient que leurs enfants | **Haute** |
| F9.4 | Sécurité des discussions | Accès limité aux participants | **Haute** |
| F9.5 | Sécurité des canaux | Accès limité aux membres de la classe | **Haute** |
| F9.6 | Protection CSRF | Protection contre les attaques CSRF | **Haute** |

<<<<<<< HEAD
### 2.10 Fonctionnalités Techniques
=======
### 3.10 Fonctionnalités Techniques
>>>>>>> bcecce55de3f9762a78c78686682c7dd18ad85c8

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F10.1 | Base de données relationnelle | Modèle de données avec SQLite/PostgreSQL | **Haute** |
| F10.2 | ORM Django | Utilisation de l'ORM pour la gestion des données | **Haute** |
| F10.3 | Templates Django | Système de templates pour les vues | **Haute** |
| F10.4 | Gestion des fichiers média | Stockage et récupération des images | **Haute** |
| F10.5 | Signaux Django | Création automatique de canaux via signals | **Moyenne** |
| F10.6 | Formulaires Django | Validation côté serveur | **Haute** |
| F10.7 | Internationalisation | Interface en français (fr-fr) | **Moyenne** |
| F10.8 | Responsive design | Interface Bootstrap adaptative | **Basse** |

<<<<<<< HEAD
---
=======
---

## 4. Diagramme de Cas d'Utilisation

### 4.1 Diagramme complet

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle

actor Administrateur as admin
actor Enseignant as teacher
actor Parent as parent

rectangle "Système Institut Caryamil" {
  
  rectangle "Gestion des Utilisateurs" as user_mgmt {
    usecase "Créer un utilisateur" as UC1
    usecase "Modifier un utilisateur" as UC2
    usecase "Supprimer un utilisateur" as UC3
    usecase "Se connecter" as UC4
    usecase "Se déconnecter" as UC5
  }
  
  rectangle "Gestion des Classes" as class_mgmt {
    usecase "Créer une classe" as UC6
    usecase "Modifier une classe" as UC7
    usecase "Supprimer une classe" as UC8
    usecase "Consulter ses classes" as UC9
  }
  
  rectangle "Gestion des Élèves" as student_mgmt {
    usecase "Créer un élève" as UC10
    usecase "Modifier un élève" as UC11
    usecase "Supprimer un élève" as UC12
    usecase "Associer parents-élève" as UC13
    usecase "Consulter ses enfants" as UC14
  }
  
  rectangle "Communication - Discussions" as discussions {
    usecase "Créer une discussion" as UC15
    usecase "Envoyer un message privé" as UC16
    usecase "Consulter discussions" as UC17
    usecase "Partager des images" as UC18
  }
  
  rectangle "Communication - Canaux" as channels {
    usecase "Accéder au canal de classe" as UC19
    usecase "Envoyer message de groupe" as UC20
    usecase "Ajouter enseignant invité" as UC21
    usecase "Retirer enseignant invité" as UC22
  }
  
  rectangle "Gestion des Médias" as media {
    usecase "Consulter galerie photos" as UC23
    usecase "Uploader des images" as UC24
  }
  
  rectangle "Tableaux de Bord" as dashboards {
    usecase "Consulter dashboard admin" as UC25
    usecase "Consulter dashboard enseignant" as UC26
    usecase "Consulter dashboard parent" as UC27
  }
}

' Relations Administrateur
admin --> UC1
admin --> UC2
admin --> UC3
admin --> UC4
admin --> UC5
admin --> UC6
admin --> UC7
admin --> UC8
admin --> UC10
admin --> UC11
admin --> UC12
admin --> UC13
admin --> UC25

' Relations Enseignant
teacher --> UC4
teacher --> UC5
teacher --> UC9
teacher --> UC15
teacher --> UC16
teacher --> UC17
teacher --> UC18
teacher --> UC19
teacher --> UC20
teacher --> UC21
teacher --> UC22
teacher --> UC23
teacher --> UC24
teacher --> UC26

' Relations Parent
parent --> UC4
parent --> UC5
parent --> UC14
parent --> UC16
parent --> UC17
parent --> UC18
parent --> UC19
parent --> UC20
parent --> UC23
parent --> UC27

' Extensions et inclusions
UC6 ..> UC19 : <<include>>\nCrée automatiquement\nun canal
UC15 ..> UC13 : <<include>>\nAjoute automatiquement\nles parents
UC16 ..> UC18 : <<extend>>\nPeut inclure\ndes images
UC20 ..> UC24 : <<extend>>\nPeut inclure\ndes images

@enduml
```

### 4.2 Légende

- **Administrateur** : Gère l'ensemble du système (utilisateurs, classes, élèves)
- **Enseignant** : Gère ses classes, communique avec les parents
- **Parent** : Consulte les informations de ses enfants, communique avec les enseignants

### 4.3 Relations importantes

- La création d'une classe **inclut automatiquement** la création d'un canal
- La création d'une discussion avec un élève **inclut automatiquement** l'ajout des parents comme participants
- L'envoi de messages **peut étendre** le partage d'images
- Les trois acteurs ont accès à des tableaux de bord différents selon leur rôle

---

## 5. Règles Métier

### 5.1 Règles de Sécurité

1. **Authentification obligatoire** : Toutes les pages nécessitent une authentification
2. **Isolation des données** : Chaque utilisateur ne peut accéder qu'aux données pertinentes selon son rôle
3. **Contrôle des permissions** :
   - Seuls les administrateurs peuvent créer/modifier/supprimer des utilisateurs
   - Seuls les enseignants peuvent créer des discussions
   - Les parents ne peuvent participer qu'aux discussions concernant leurs enfants

### 5.2 Règles de Gestion

1. **Un canal par classe** : Chaque classe a exactement un canal de communication (relation OneToOne)
2. **Création automatique** : Un canal est automatiquement créé lors de la création d'une classe
3. **Parents automatiques** : Les parents d'un élève sont automatiquement ajoutés comme participants d'une discussion concernant leur enfant
4. **Enseignant responsable** : Chaque classe peut avoir un enseignant principal
5. **Enseignants invités** : D'autres enseignants peuvent être ajoutés manuellement à un canal

### 5.3 Règles de Communication

1. **Messages dans discussions OU canaux** : Un message appartient soit à une discussion privée, soit à un canal de classe (pas les deux)
2. **Horodatage** : Tous les messages sont horodatés (création et modification)
3. **Images multiples** : Un message peut contenir plusieurs images
4. **Historique conservé** : Tous les messages sont conservés et ordonnés chronologiquement

### 5.4 Règles de Visibilité

1. **Parents-enfants** :
   - Un parent ne voit que ses propres enfants
   - Un parent a accès aux canaux des classes de ses enfants
   - Un parent peut participer aux discussions concernant ses enfants

2. **Enseignants-classes** :
   - Un enseignant a accès à ses propres classes
   - Un enseignant peut créer des discussions avec les parents de ses élèves
   - Un enseignant peut voir toutes les photos partagées dans ses canaux et discussions

3. **Administrateur** :
   - L'administrateur a une vue globale sur toutes les données
   - L'administrateur peut gérer tous les utilisateurs, classes et élèves

---

## 6. Exigences Non Fonctionnelles

### 6.1 Performance

- Temps de réponse < 2 secondes pour les pages standard
- Pagination des listes longues (20 éléments par page)
- Optimisation des requêtes avec `select_related` et `prefetch_related`

### 6.2 Sécurité

- Hachage des mots de passe avec les algorithmes Django
- Protection CSRF sur tous les formulaires
- Contrôle d'accès basé sur les rôles (RBAC)
- Validation côté serveur de toutes les entrées

### 6.3 Compatibilité

- Compatible avec les navigateurs modernes (Chrome, Firefox, Safari, Edge)
- Responsive design pour une utilisation sur mobile et tablette
- Support des formats d'images courants (JPEG, PNG, GIF, WebP)

### 6.4 Maintenabilité

- Code structuré selon les bonnes pratiques Django
- Séparation claire des responsabilités (MVT)
- Documentation du code
- Utilisation de l'ORM Django pour la portabilité

### 6.5 Évolutivité

- Architecture modulaire permettant l'ajout de nouvelles fonctionnalités
- Base de données relationnelle scalable (SQLite pour dev, PostgreSQL pour prod)
- Possibilité d'ajouter des notifications en temps réel (WebSocket)
- Possibilité d'ajouter un système de messagerie par email

---

## 7. Contraintes Techniques

### 7.1 Technologies Imposées

- **Framework** : Django 6.0.1+
- **Base de données** : SQLite (développement) / PostgreSQL (production recommandé)
- **Langage** : Python 3.x
- **Frontend** : Templates Django + Bootstrap
- **Gestion d'images** : Pillow 10.0.0+

### 7.2 Environnement

- Développement sous Windows/Linux/macOS
- Déploiement possible sur serveurs web standards (Nginx, Apache)
- Support WSGI pour le déploiement en production

---

## 8. Évolutions Futures Possibles

### 8.1 Notifications

- Notifications par email lors de nouveaux messages
- Notifications push pour les applications mobiles
- Système de notifications en temps réel dans l'application

### 8.2 Fonctionnalités Avancées

- Calendrier partagé avec événements de classe
- Gestion des devoirs et suivi des progressions
- Système d'évaluation et de bulletins
- Messagerie vidéo ou visioconférence
- Application mobile native (iOS/Android)

### 8.3 Administration

- Tableau de bord analytics avec graphiques
- Export des données (CSV, PDF)
- Sauvegarde automatique de la base de données
- Système de logs d'audit

### 8.4 Communication

- Réactions aux messages (emoji)
- Lecture des messages (statut "lu/non lu")
- Recherche avancée dans les messages
- Archivage des discussions anciennes

---

## 9. Glossaire

| Terme | Définition |
|-------|------------|
| **Administrateur** | Utilisateur avec tous les droits, gérant l'ensemble du système |
| **Enseignant** | Utilisateur responsable d'une ou plusieurs classes, communiquant avec les parents |
| **Parent** | Utilisateur lié à un ou plusieurs élèves, consultant les informations et communiquant avec les enseignants |
| **Profil** | Extension du modèle User Django contenant le rôle de l'utilisateur |
| **Classe** | Groupe d'élèves avec un niveau et un enseignant responsable |
| **Élève** | Enfant inscrit dans une classe, lié à un ou plusieurs parents |
| **Discussion** | Conversation privée entre un enseignant et les parents d'un élève spécifique |
| **Canal** | Espace de communication de groupe associé à une classe, accessible à l'enseignant et aux parents d'élèves |
| **Message** | Contenu textuel posté dans une discussion ou un canal, pouvant contenir des images |
| **Dashboard** | Tableau de bord personnalisé selon le rôle de l'utilisateur |
| **CRUD** | Create, Read, Update, Delete - opérations de base sur les données |
| **ORM** | Object-Relational Mapping - système de mapping objet-relationnel de Django |

---

## 10. Conclusion

Ce document d'analyse présente l'ensemble des fonctionnalités et scénarios du système Institut Caryamil. Le système offre une solution complète de gestion scolaire et de communication entre enseignants et parents, avec une architecture robuste et évolutive basée sur Django.

Les fonctionnalités décrites couvrent tous les besoins identifiés, depuis la gestion administrative jusqu'à la communication quotidienne, en passant par le partage de médias. Le système respecte les principes de sécurité et d'isolation des données, garantissant que chaque utilisateur n'accède qu'aux informations pertinentes selon son rôle.

La plateforme est conçue pour être facile à utiliser tout en offrant des fonctionnalités avancées pour les différents types d'utilisateurs (administrateur, enseignant, parent).
>>>>>>> bcecce55de3f9762a78c78686682c7dd18ad85c8
