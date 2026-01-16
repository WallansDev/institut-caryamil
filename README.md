# Plateforme Scolaire - Application de Communication École-Parents

Application Django permettant aux écoles de transmettre des photos aux parents d'élèves et de faciliter la communication entre enseignants et parents.

## Fonctionnalités

### Pour les Enseignants
- **Upload de photos** : Uploader des photos d'élèves ou de classe
- **Discussions privées** : Créer des discussions privées en sélectionnant des participants (les parents sont automatiquement ajoutés si un élève est sélectionné)
- **Canaux de classe** : Créer un canal de communication pour chaque classe
- **Gestion des classes** : Gérer les classes et les élèves

### Pour les Parents
- **Visualisation des photos** : Voir toutes les photos de leurs enfants
- **Discussions** : Participer aux discussions privées initiées par les enseignants
- **Canaux de classe** : Accéder aux canaux de communication des classes de leurs enfants
- **Notifications** : Être automatiquement ajoutés aux discussions concernant leurs enfants

## Installation

### Prérequis
- Python 3.8 ou supérieur
- pip

### Étapes d'installation

1. **Cloner ou télécharger le projet**

2. **Créer un environnement virtuel (recommandé)**
```bash
python -m venv venv
```

3. **Activer l'environnement virtuel**
- Sur Windows:
```bash
venv\Scripts\activate
```
- Sur Linux/Mac:
```bash
source venv/bin/activate
```

4. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

5. **Créer les migrations**
```bash
python manage.py makemigrations
```

6. **Appliquer les migrations**
```bash
python manage.py migrate
```

7. **Créer un superutilisateur**
```bash
python manage.py createsuperuser
```

8. **Lancer le serveur de développement**
```bash
python manage.py runserver
```

9. **Accéder à l'application**
- Application: http://127.0.0.1:8000/
- Administration: http://127.0.0.1:8000/admin/

## Configuration initiale

### 1. Créer des utilisateurs

Via l'interface d'administration Django (`/admin/`), créez des utilisateurs pour:
- Les enseignants
- Les parents

### 2. Configurer les profils

Lors de la première connexion, chaque utilisateur doit disposer d'un profil créé par l'administrateur:
- L'administrateur choisit le rôle (Enseignant ou Parent) lors de la création du compte.

### 3. Créer les classes

Dans l'administration:
1. Créer des classes (nom, niveau)
2. Assigner un enseignant à chaque classe

### 4. Créer les élèves

Dans l'administration:
1. Créer des élèves (prénom, nom, date de naissance)
2. Assigner chaque élève à une classe
3. Associer les parents à chaque élève

### 5. Utiliser l'application

- **Enseignants** : Peuvent uploader des photos, créer des discussions et des canaux
- **Parents** : Peuvent voir les photos de leurs enfants et participer aux discussions/canaux

## Structure de la base de données

Voir le fichier `DATABASE_SCHEMA.md` pour un schéma détaillé de la base de données.

## Modèles principaux

- **Profile** : Extension du modèle User Django pour gérer les rôles (enseignant/parent)
- **Class** : Classes scolaires avec leur enseignant
- **Student** : Élèves avec leurs parents associés
- **Photo** : Photos uploadées par les enseignants
- **Discussion** : Discussions privées entre enseignants et parents
- **Channel** : Canaux de communication pour chaque classe
- **Message** : Messages dans les discussions et canaux

## Sécurité

- Seuls les enseignants peuvent uploader des photos
- Seuls les enseignants peuvent créer des discussions et canaux
- Les parents ne voient que les photos de leurs enfants
- Les discussions et canaux sont accessibles uniquement aux participants autorisés

## Développement

### Structure du projet
```
app-python/
├── config/          # Configuration Django
├── school/          # Application principale
│   ├── models.py    # Modèles de base de données
│   ├── views.py     # Vues de l'application
│   ├── forms.py     # Formulaires
│   ├── urls.py      # URLs de l'application
│   └── templates/   # Templates HTML
├── media/           # Fichiers uploadés (créé automatiquement)
└── manage.py        # Script de gestion Django
```

## Notes importantes

- Les photos sont stockées dans le dossier `media/photos/`
- En production, configurez correctement `MEDIA_ROOT` et `STATIC_ROOT`
- Changez `SECRET_KEY` et `DEBUG = False` en production
- Configurez une base de données appropriée (PostgreSQL recommandé) pour la production

## Support

Pour toute question ou problème, consultez la documentation Django: https://docs.djangoproject.com/

