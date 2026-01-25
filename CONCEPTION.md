# Document de Conception - Institut Caryamil

## 1. Introduction

### 1.1 Objectif du document

Ce document présente l'architecture technique et la conception détaillée du système Institut Caryamil. Il décrit la structure des données, les relations entre les entités et l'organisation générale de l'application.

### 1.2 Architecture Générale

Le système est développé selon l'architecture MVT (Model-View-Template) de Django :

- **Models** : Définition des modèles de données et logique métier
- **Views** : Logique de traitement des requêtes et préparation des données
- **Templates** : Présentation et interface utilisateur

L'application est organisée en deux applications Django principales :
- **accounts** : Gestion de l'authentification et des profils utilisateurs
- **school** : Gestion complète du système scolaire (classes, élèves, communication)

---

## 2. Description Détaillée des Modèles

### 2.1 User (Django Auth)

Modèle utilisateur standard de Django, utilisé pour l'authentification.

**Attributs** :
- `id` : Identifiant unique auto-incrémenté
- `username` : Nom d'utilisateur unique pour la connexion
- `first_name` : Prénom de l'utilisateur
- `last_name` : Nom de famille de l'utilisateur
- `email` : Adresse email
- `password` : Mot de passe haché
- `is_superuser` : Indique si l'utilisateur est administrateur
- `is_active` : Indique si le compte est actif
- `date_joined` : Date de création du compte

**Méthodes importantes** :
- `get_full_name()` : Retourne le nom complet (prénom + nom)
- `set_password(password)` : Définit le mot de passe en le hachant

**Relations** :
- OneToOne avec `Profile`
- OneToMany avec `Class` (en tant qu'enseignant)
- ManyToMany avec `Student` (en tant que parent)
- OneToMany avec `Discussion` (créateur)
- ManyToMany avec `Discussion` (participants)
- OneToMany avec `Channel` (créateur)
- ManyToMany avec `Channel` (participants supplémentaires)
- OneToMany avec `Message` (auteur)

---

### 2.2 Profile

Extension du modèle User pour ajouter des informations spécifiques à l'application.

**Attributs** :
- `id` : Identifiant unique auto-incrémenté
- `user` : Référence OneToOne vers User
- `role` : Rôle de l'utilisateur ('teacher' ou 'parent')
- `created_at` : Date de création du profil

**Méthodes** :
- `__str__()` : Représentation textuelle (nom complet + rôle)
- `get_role_display()` : Affichage du rôle en français

**Choix disponibles pour role** :
- `'teacher'` : Enseignant
- `'parent'` : Parent

**Contraintes** :
- Un utilisateur a exactement un profil (OneToOne)
- Le rôle est obligatoire et doit être soit 'teacher' soit 'parent'

---

### 2.3 Class

Représente une classe scolaire avec ses élèves et son enseignant.

**Attributs** :
- `id` : Identifiant unique auto-incrémenté
- `name` : Nom de la classe (ex: "CM2 A")
- `grade` : Niveau de la classe (ex: "CM2")
- `teacher` : Référence ForeignKey vers User (enseignant responsable)
- `created_at` : Date de création de la classe

**Méthodes** :
- `__str__()` : Représentation textuelle (nom - niveau)

**Relations** :
- ManyToOne avec `User` (enseignant)
- OneToMany avec `Student` (élèves)
- OneToOne avec `Channel` (canal de communication)

**Contraintes** :
- Une classe peut ne pas avoir d'enseignant (null=True, blank=True)
- Une classe a exactement un canal (créé automatiquement)
- Si l'enseignant est supprimé, le champ teacher est mis à NULL (SET_NULL)

**Signaux** :
- Un signal `post_save` crée automatiquement un `Channel` lors de la création d'une classe

---

### 2.4 Student

Représente un élève de l'établissement.

**Attributs** :
- `id` : Identifiant unique auto-incrémenté
- `first_name` : Prénom de l'élève
- `last_name` : Nom de famille de l'élève
- `date_of_birth` : Date de naissance (optionnelle)
- `class_student` : Référence ForeignKey vers Class
- `created_at` : Date de création de la fiche élève

**Propriétés calculées** :
- `full_name` : Retourne prénom + nom

**Méthodes** :
- `__str__()` : Représentation textuelle (prénom nom)

**Relations** :
- ManyToOne avec `Class`
- ManyToMany avec `User` (parents)
- OneToMany avec `Discussion` (discussions concernant cet élève)

**Contraintes** :
- Un élève peut ne pas être affecté à une classe (null=True)
- Un élève peut avoir plusieurs parents (ManyToMany)
- Si la classe est supprimée, le champ class_student est mis à NULL (SET_NULL)

---

### 2.5 Discussion

Représente une discussion privée entre un enseignant et les parents d'un élève.

**Attributs** :
- `id` : Identifiant unique auto-incrémenté
- `title` : Titre de la discussion
- `created_by` : Référence ForeignKey vers User (enseignant créateur)
- `student` : Référence ForeignKey vers Student (élève concerné, optionnel)
- `created_at` : Date de création
- `updated_at` : Date de dernière modification

**Méthodes** :
- `__str__()` : Représentation textuelle (titre)
- `add_parents_automatically()` : Ajoute automatiquement les parents de l'élève comme participants

**Relations** :
- ManyToOne avec `User` (créateur, limit_choices_to: role='teacher')
- ManyToMany avec `User` (participants)
- ManyToOne avec `Student` (élève concerné, optionnel)
- OneToMany avec `Message` (messages de la discussion)

**Contraintes** :
- Le créateur doit être un enseignant
- Si un élève est associé, ses parents sont automatiquement ajoutés comme participants
- La suppression du créateur supprime la discussion (CASCADE)

**Logique métier** :
- Lorsqu'une discussion est créée avec un élève, la méthode `add_parents_automatically()` est appelée pour ajouter les parents comme participants

---

### 2.6 Channel

Représente un canal de communication de groupe pour une classe.

**Attributs** :
- `id` : Identifiant unique auto-incrémenté
- `name` : Nom du canal
- `description` : Description du canal (optionnelle)
- `class_channel` : Référence OneToOne vers Class
- `created_by` : Référence ForeignKey vers User (enseignant créateur)
- `created_at` : Date de création

**Méthodes** :
- `__str__()` : Représentation textuelle (nom du canal - nom de la classe)
- `get_participants()` : Retourne la liste de tous les participants (enseignant + parents d'élèves)

**Relations** :
- OneToOne avec `Class`
- ManyToOne avec `User` (créateur, limit_choices_to: role='teacher')
- ManyToMany avec `User` (extra_participants, enseignants invités)
- OneToMany avec `Message` (messages du canal)

**Contraintes** :
- Une classe a exactement un canal (OneToOne)
- Si la classe est supprimée, le canal est supprimé (CASCADE)
- Si le créateur est supprimé, le champ created_by est mis à NULL (SET_NULL)

**Logique métier** :
- Les participants incluent automatiquement :
  - L'enseignant de la classe
  - Tous les parents des élèves de la classe
  - Les enseignants invités (extra_participants)

**Création automatique** :
- Un signal `post_save` sur le modèle `Class` crée automatiquement un canal lors de la création d'une classe

---

### 2.7 Message

Représente un message textuel posté dans une discussion ou un canal.

**Attributs** :
- `id` : Identifiant unique auto-incrémenté
- `content` : Contenu textuel du message
- `author` : Référence ForeignKey vers User (auteur du message)
- `discussion` : Référence ForeignKey vers Discussion (optionnelle)
- `channel` : Référence ForeignKey vers Channel (optionnelle)
- `created_at` : Date de création
- `updated_at` : Date de dernière modification

**Méthodes** :
- `__str__()` : Représentation textuelle (auteur - date)

**Relations** :
- ManyToOne avec `User` (auteur)
- ManyToOne avec `Discussion` (optionnelle)
- ManyToOne avec `Channel` (optionnelle)
- OneToMany avec `MessageImage` (images attachées)

**Contraintes** :
- Un message doit appartenir soit à une discussion, soit à un canal (pas les deux)
- Au moins un des champs `discussion` ou `channel` doit être renseigné
- La suppression de l'auteur supprime le message (CASCADE)
- La suppression de la discussion/canal supprime les messages associés (CASCADE)

**Logique métier** :
- Un message peut contenir du texte seul ou être accompagné d'images
- Les messages sont ordonnés chronologiquement (ordering = ['created_at'])

---

### 2.8 MessageImage

Représente une image attachée à un message.

**Attributs** :
- `id` : Identifiant unique auto-incrémenté
- `message` : Référence ForeignKey vers Message
- `image` : Fichier image (ImageField)

**Relations** :
- ManyToOne avec `Message`

**Contraintes** :
- Une image est obligatoirement liée à un message
- Si le message est supprimé, l'image est supprimée (CASCADE)

**Stockage** :
- Les images sont stockées dans le dossier `media/message_images/`
- Le chemin complet est géré par Django

---

## 3. Relations et Cardinalités

### 3.1 Tableau récapitulatif des relations

| Modèle Source | Relation | Modèle Cible | Cardinalité | Nom de la relation |
|---------------|----------|--------------|-------------|-------------------|
| User | OneToOne | Profile | 1:1 | profile |
| User | OneToMany | Class | 1:N | taught_classes |
| User | ManyToMany | Student | N:M | children (parents) |
| User | OneToMany | Discussion | 1:N | created_discussions |
| User | ManyToMany | Discussion | N:M | discussions (participants) |
| User | OneToMany | Channel | 1:N | created_channels |
| User | ManyToMany | Channel | N:M | joined_channels (extra_participants) |
| User | OneToMany | Message | 1:N | messages |
| Class | OneToMany | Student | 1:N | students |
| Class | OneToOne | Channel | 1:1 | channel |
| Student | ManyToOne | Class | N:1 | class_student |
| Student | OneToMany | Discussion | 1:N | discussions |
| Discussion | ManyToOne | User | N:1 | created_by |
| Discussion | ManyToOne | Student | N:1 | student |
| Discussion | OneToMany | Message | 1:N | messages |
| Channel | ManyToOne | Class | N:1 | class_channel |
| Channel | OneToMany | Message | 1:N | messages |
| Message | ManyToOne | User | N:1 | author |
| Message | ManyToOne | Discussion | N:1 | discussion |
| Message | ManyToOne | Channel | N:1 | channel |
| Message | OneToMany | MessageImage | 1:N | images |

---

## 4. Logique de Permissions

### 4.1 Contrôle d'accès par rôle

**Administrateur (superuser)** :
- Accès complet à toutes les fonctionnalités
- Gestion des utilisateurs (création, modification, suppression)
- Gestion des classes
- Gestion des élèves
- Vue statistiques globales

**Enseignant** :
- Accès à ses propres classes
- Création et gestion de discussions avec les parents de ses élèves
- Accès aux canaux de ses classes
- Envoi de messages et partage d'images
- Ajout/retrait d'enseignants invités dans ses canaux

**Parent** :
- Accès aux informations de ses propres enfants
- Participation aux discussions concernant ses enfants
- Accès aux canaux des classes de ses enfants
- Envoi de messages et partage d'images
- Consultation de la galerie de photos

### 4.2 Règles d'isolation des données

**Isolation des discussions** :
- Un utilisateur ne peut accéder qu'aux discussions où il est participant ou créateur
- Les parents n'ont accès qu'aux discussions concernant leurs enfants

**Isolation des canaux** :
- Un enseignant a accès aux canaux de ses classes
- Un parent a accès aux canaux des classes de ses enfants
- Un enseignant invité a accès aux canaux où il a été ajouté

**Isolation des photos** :
- Un utilisateur ne voit que les photos partagées dans les discussions et canaux auxquels il a accès