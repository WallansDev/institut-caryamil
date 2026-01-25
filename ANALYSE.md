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

## 2. Liste des Fonctionnalités (Livrables)

### 2.1 Gestion des Utilisateurs

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F1.1 | Authentification | Système de connexion sécurisé avec username et mot de passe | **Haute** |
| F1.2 | Gestion des profils | Profils utilisateurs avec rôles (Administrateur, Enseignant, Parent) | **Haute** |
| F1.3 | Création d'utilisateurs | Interface d'administration pour créer des comptes | **Haute** |
| F1.4 | Modification d'utilisateurs | Modification des informations et rôles des utilisateurs | **Moyenne** |
| F1.5 | Suppression d'utilisateurs | Suppression de comptes avec gestion des dépendances | **Moyenne** |
| F1.6 | Messages de bienvenue | Affichage de messages personnalisés à la connexion | **Basse** |

### 2.2 Gestion des Classes

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F2.1 | Création de classes | Création de classes avec nom, niveau et enseignant | **Haute** |
| F2.2 | Modification de classes | Modification des informations d'une classe | **Moyenne** |
| F2.3 | Suppression de classes | Suppression de classes avec gestion des élèves et canaux | **Moyenne** |
| F2.4 | Affectation d'enseignants | Attribution d'un enseignant responsable par classe | **Haute** |
| F2.5 | Création automatique de canal | Création automatique d'un canal de communication à la création d'une classe | **Haute** |

### 2.3 Gestion des Élèves

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F3.1 | Création d'élèves | Ajout d'élèves avec informations personnelles | **Haute** |
| F3.2 | Modification d'élèves | Modification des informations d'un élève | **Moyenne** |
| F3.3 | Suppression d'élèves | Suppression d'élèves avec gestion des relations | **Moyenne** |
| F3.4 | Association parents-élèves | Liaison Many-to-Many entre élèves et parents | **Haute** |
| F3.5 | Affectation à une classe | Attribution d'un élève à une classe spécifique | **Haute** |

### 2.4 Communication - Discussions Privées

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F4.1 | Création de discussions | Création de discussions privées par les enseignants | **Haute** |
| F4.2 | Association élève-discussion | Lien d'une discussion à un élève spécifique | **Haute** |
| F4.3 | Ajout automatique des parents | Ajout automatique des parents comme participants | **Haute** |
| F4.4 | Envoi de messages | Interface d'envoi de messages texte | **Haute** |
| F4.5 | Partage d'images | Upload multiple d'images dans les messages | **Moyenne** |
| F4.6 | Historique des messages | Conservation et affichage chronologique des messages | **Haute** |
| F4.7 | Horodatage | Date et heure de création/modification des messages | **Moyenne** |

### 2.5 Communication - Canaux de Classe

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F5.1 | Canaux automatiques | Création automatique d'un canal par classe | **Haute** |
| F5.2 | Accès enseignant | Accès automatique pour l'enseignant de la classe | **Haute** |
| F5.3 | Accès parents | Accès automatique pour tous les parents d'élèves de la classe | **Haute** |
| F5.4 | Messages de groupe | Envoi de messages visibles par tous les participants | **Haute** |
| F5.5 | Partage d'images de groupe | Upload d'images visibles par tous | **Moyenne** |
| F5.6 | Ajout d'enseignants invités | Ajout manuel d'autres enseignants au canal | **Moyenne** |
| F5.7 | Retrait d'enseignants invités | Suppression d'enseignants invités du canal | **Basse** |

### 2.6 Gestion des Photos/Médias

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F6.1 | Upload d'images | Upload multiple d'images (via messages) | **Haute** |
| F6.2 | Stockage organisé | Organisation des images par date | **Moyenne** |
| F6.3 | Galerie unifiée | Vue centralisée de toutes les photos accessibles | **Moyenne** |
| F6.4 | Pagination | Pagination des photos (20 par page) | **Basse** |
| F6.5 | Métadonnées | Affichage du contexte (auteur, date, discussion/canal) | **Basse** |

### 2.7 Tableaux de Bord

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F7.1 | Tableau de bord admin | Vue statistiques globales pour l'administrateur | **Haute** |
| F7.2 | Tableau de bord enseignant | Vue classes, discussions et canaux pour l'enseignant | **Haute** |
| F7.3 | Tableau de bord parent | Vue enfants, photos et discussions pour le parent | **Haute** |
| F7.4 | Statistiques | Affichage de compteurs (classes, élèves, messages, etc.) | **Moyenne** |
| F7.5 | Contenus récents | Affichage des dernières photos et discussions | **Moyenne** |

### 2.8 Interface d'Administration

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F8.1 | Panneau d'administration | Interface centralisée de gestion | **Haute** |
| F8.2 | Gestion multi-entités | Gestion de tous les utilisateurs, classes et élèves | **Haute** |
| F8.3 | Formulaires CRUD | Création, lecture, modification et suppression | **Haute** |
| F8.4 | Validation des formulaires | Contrôles de saisie et messages d'erreur | **Moyenne** |
| F8.5 | Messages de confirmation | Feedback utilisateur pour toutes les actions | **Moyenne** |

### 2.9 Sécurité et Permissions

| ID | Fonctionnalité | Description | Priorité |
|----|----------------|-------------|----------|
| F9.1 | Authentification requise | Protection de toutes les pages par login | **Haute** |
| F9.2 | Contrôle d'accès basé sur les rôles | Restrictions selon le type d'utilisateur | **Haute** |
| F9.3 | Isolation des données | Les parents ne voient que leurs enfants | **Haute** |
| F9.4 | Sécurité des discussions | Accès limité aux participants | **Haute** |
| F9.5 | Sécurité des canaux | Accès limité aux membres de la classe | **Haute** |
| F9.6 | Protection CSRF | Protection contre les attaques CSRF | **Haute** |

### 2.10 Fonctionnalités Techniques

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

---