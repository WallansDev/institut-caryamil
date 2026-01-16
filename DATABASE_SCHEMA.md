# Schéma de la Base de Données

## Vue d'ensemble

Cette application utilise Django ORM avec SQLite par défaut (développement) et peut être configurée pour utiliser PostgreSQL, MySQL, etc. en production.

## Modèles et Relations

### 1. Profile (Extension de User Django)

**Table**: `school_profile`

| Champ | Type | Description |
|-------|------|-------------|
| id | Integer (PK) | Identifiant unique |
| user_id | Integer (FK) | Référence vers User (OneToOne) |
| role | Char(10) | 'teacher' ou 'parent' |
| created_at | DateTime | Date de création |

**Relations**:
- `user`: OneToOne avec `auth_user`

### 2. Class (Classe Scolaire)

**Table**: `school_class`

| Champ | Type | Description |
|-------|------|-------------|
| id | Integer (PK) | Identifiant unique |
| name | Char(100) | Nom de la classe |
| grade | Char(50) | Niveau (ex: CP, CE1, etc.) |
| teacher_id | Integer (FK, nullable) | Référence vers User (enseignant) |
| created_at | DateTime | Date de création |

**Relations**:
- `teacher`: ForeignKey vers `auth_user` (limit_choices_to: role='teacher')
- `students`: Reverse relation vers `Student`
- `photos`: Reverse relation vers `Photo`
- `channel`: OneToOne vers `Channel`

### 3. Student (Élève)

**Table**: `school_student`

| Champ | Type | Description |
|-------|------|-------------|
| id | Integer (PK) | Identifiant unique |
| first_name | Char(100) | Prénom |
| last_name | Char(100) | Nom |
| date_of_birth | Date (nullable) | Date de naissance |
| class_student_id | Integer (FK, nullable) | Référence vers Class |
| created_at | DateTime | Date de création |

**Table de relation ManyToMany**: `school_student_parents`

| Champ | Type | Description |
|-------|------|-------------|
| id | Integer (PK) | Identifiant unique |
| student_id | Integer (FK) | Référence vers Student |
| user_id | Integer (FK) | Référence vers User (parent) |

**Relations**:
- `class_student`: ForeignKey vers `Class`
- `parents`: ManyToMany vers `auth_user` (limit_choices_to: role='parent')
- `photos`: ManyToMany vers `Photo`
- `discussions`: Reverse relation vers `Discussion`

### 4. Photo

**Table**: `school_photo`

| Champ | Type | Description |
|-------|------|-------------|
| id | Integer (PK) | Identifiant unique |
| title | Char(200) | Titre de la photo |
| description | Text | Description (optionnel) |
| image | ImageField | Chemin vers l'image |
| uploaded_by_id | Integer (FK) | Référence vers User (enseignant) |
| class_photo_id | Integer (FK, nullable) | Référence vers Class (optionnel) |
| created_at | DateTime | Date de création |

**Table de relation ManyToMany**: `school_photo_students`

| Champ | Type | Description |
|-------|------|-------------|
| id | Integer (PK) | Identifiant unique |
| photo_id | Integer (FK) | Référence vers Photo |
| student_id | Integer (FK) | Référence vers Student |

**Relations**:
- `uploaded_by`: ForeignKey vers `auth_user` (limit_choices_to: role='teacher')
- `students`: ManyToMany vers `Student`
- `class_photo`: ForeignKey vers `Class` (optionnel)

### 5. Discussion (Discussion Privée)

**Table**: `school_discussion`

| Champ | Type | Description |
|-------|------|-------------|
| id | Integer (PK) | Identifiant unique |
| title | Char(200) | Titre de la discussion |
| created_by_id | Integer (FK) | Référence vers User (enseignant) |
| student_id | Integer (FK, nullable) | Référence vers Student (optionnel) |
| created_at | DateTime | Date de création |
| updated_at | DateTime | Date de mise à jour |

**Table de relation ManyToMany**: `school_discussion_participants`

| Champ | Type | Description |
|-------|------|-------------|
| id | Integer (PK) | Identifiant unique |
| discussion_id | Integer (FK) | Référence vers Discussion |
| user_id | Integer (FK) | Référence vers User (participant) |

**Relations**:
- `created_by`: ForeignKey vers `auth_user` (limit_choices_to: role='teacher')
- `participants`: ManyToMany vers `auth_user`
- `student`: ForeignKey vers `Student` (optionnel)
- `messages`: Reverse relation vers `Message`

**Logique métier**:
- Si un élève est sélectionné lors de la création, ses parents sont automatiquement ajoutés comme participants

### 6. Channel (Canal de Classe)

**Table**: `school_channel`

| Champ | Type | Description |
|-------|------|-------------|
| id | Integer (PK) | Identifiant unique |
| name | Char(200) | Nom du canal |
| description | Text | Description (optionnel) |
| class_channel_id | Integer (FK) | Référence vers Class (OneToOne) |
| created_by_id | Integer (FK, nullable) | Référence vers User (enseignant) |
| created_at | DateTime | Date de création |

**Relations**:
- `class_channel`: OneToOne vers `Class`
- `created_by`: ForeignKey vers `auth_user` (limit_choices_to: role='teacher')
- `messages`: Reverse relation vers `Message`

**Logique métier**:
- Un canal est automatiquement accessible à l'enseignant de la classe et aux parents des élèves de cette classe

### 7. Message

**Table**: `school_message`

| Champ | Type | Description |
|-------|------|-------------|
| id | Integer (PK) | Identifiant unique |
| content | Text | Contenu du message |
| author_id | Integer (FK) | Référence vers User (auteur) |
| discussion_id | Integer (FK, nullable) | Référence vers Discussion (optionnel) |
| channel_id | Integer (FK, nullable) | Référence vers Channel (optionnel) |
| created_at | DateTime | Date de création |
| updated_at | DateTime | Date de mise à jour |

**Relations**:
- `author`: ForeignKey vers `auth_user`
- `discussion`: ForeignKey vers `Discussion` (optionnel)
- `channel`: ForeignKey vers `Channel` (optionnel)

**Contraintes**:
- Un message doit être associé soit à une discussion, soit à un canal (pas les deux)

## Diagramme de Relations

```
User (Django)
  ├── Profile (OneToOne)
  │     └── role: 'teacher' | 'parent'
  │
  ├── Class.teacher (ForeignKey) [si teacher]
  ├── Student.parents (ManyToMany) [si parent]
  ├── Photo.uploaded_by (ForeignKey) [si teacher]
  ├── Discussion.created_by (ForeignKey) [si teacher]
  ├── Discussion.participants (ManyToMany)
  ├── Channel.created_by (ForeignKey) [si teacher]
  └── Message.author (ForeignKey)

Class
  ├── teacher → User
  ├── students → Student (reverse)
  ├── photos → Photo (reverse)
  └── channel → Channel (OneToOne)

Student
  ├── class_student → Class
  ├── parents → User (ManyToMany, role='parent')
  ├── photos → Photo (ManyToMany)
  └── discussions → Discussion (reverse)

Photo
  ├── uploaded_by → User (role='teacher')
  ├── students → Student (ManyToMany)
  └── class_photo → Class

Discussion
  ├── created_by → User (role='teacher')
  ├── participants → User (ManyToMany)
  ├── student → Student
  └── messages → Message (reverse)

Channel
  ├── class_channel → Class (OneToOne)
  ├── created_by → User (role='teacher')
  └── messages → Message (reverse)

Message
  ├── author → User
  ├── discussion → Discussion (optionnel)
  └── channel → Channel (optionnel)
```

## Index et Optimisations

Les index suivants sont créés automatiquement par Django:
- Clés primaires (id)
- Clés étrangères (FK)
- Champs avec `db_index=True` (si spécifié)

## Contraintes d'Intégrité

1. **Profile**: Un utilisateur ne peut avoir qu'un seul profil
2. **Channel**: Une classe ne peut avoir qu'un seul canal
3. **Message**: Un message doit être associé à une discussion OU un canal (pas les deux)
4. **Photo**: Seuls les enseignants peuvent uploader des photos
5. **Discussion**: Seuls les enseignants peuvent créer des discussions
6. **Channel**: Seuls les enseignants peuvent créer des canaux

## Stockage des Fichiers

Les photos sont stockées dans:
- Chemin relatif: `media/photos/YYYY/MM/DD/`
- Configuration: `MEDIA_ROOT` dans `settings.py`

