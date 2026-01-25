# Institut Caryamil

Plateforme web de gestion scolaire pour faciliter la communication entre enseignants et parents d'élèves.

## Table des matières

- [Description](#description)
- [Fonctionnalités](#fonctionnalités)
- [Technologies](#technologies)
- [Prérequis](#prérequis)
- [Installation](#installation)
- [Configuration](#configuration)
- [Utilisation](#utilisation)
- [Structure du projet](#structure-du-projet)
- [Documentation](#documentation)
- [Contribuer](#contribuer)
- [Licence](#licence)

---

## Description

Institut Caryamil est une application web Django qui centralise la communication et le partage d'informations dans un établissement scolaire. Elle permet aux enseignants de communiquer avec les parents via des discussions privées ou des canaux de classe, de partager des photos et de gérer efficacement leurs classes.

### Objectifs principaux

- 📚 Gestion centralisée des classes et élèves
- 💬 Communication enseignants-parents (discussions privées et canaux de classe)
- 📸 Partage de photos et médias
- 🔐 Sécurité et isolation des données par rôle
- 👥 Interface d'administration simplifiée

---

## Fonctionnalités

### Pour les Administrateurs

- ✅ Création et gestion des comptes utilisateurs (enseignants et parents)
- ✅ Création et gestion des classes scolaires
- ✅ Création et gestion des élèves
- ✅ Vue statistiques globales
- ✅ Interface d'administration centralisée

### Pour les Enseignants

- ✅ Visualisation de leurs classes et élèves
- ✅ Création de discussions privées avec les parents d'un élève spécifique
- ✅ Communication via canaux de classe (diffusion à tous les parents)
- ✅ Partage d'images et de messages
- ✅ Ajout d'autres enseignants à leurs canaux
- ✅ Tableau de bord personnalisé

### Pour les Parents

- ✅ Visualisation des informations de leurs enfants
- ✅ Participation aux discussions privées concernant leurs enfants
- ✅ Accès aux canaux des classes de leurs enfants
- ✅ Consultation de la galerie de photos
- ✅ Communication avec les enseignants
- ✅ Tableau de bord personnalisé

---

## Technologies

### Backend

- **Python** 3.x
- **Django** 6.0.1+
- **SQLite** (développement) / **PostgreSQL** (production recommandé)
- **Pillow** 10.0.0+ (gestion d'images)

### Frontend

- **HTML5** / **CSS3**
- **Bootstrap** (responsive design)
- **JavaScript** (interactions AJAX)
- **Django Templates**

---

## Prérequis

Avant de commencer, assurez-vous d'avoir installé :

- **Python** 3.8 ou supérieur
- **pip** (gestionnaire de paquets Python)
- **virtualenv** (optionnel mais recommandé)

Pour vérifier votre version de Python :

```bash
python --version
```

---

## Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/votre-username/institut-caryamil.git
cd institut-caryamil
```

### 2. Créer un environnement virtuel

**Windows** :
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS** :
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configurer la base de données

Effectuer les migrations :

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Créer un superutilisateur

```bash
python manage.py createsuperuser
```

Suivez les instructions pour créer votre compte administrateur.

### 6. Lancer le serveur de développement

```bash
python manage.py runserver
```

L'application sera accessible à l'adresse : **http://127.0.0.1:8000/**

---

## Configuration

### Variables d'environnement (production)

Pour la production, il est recommandé de configurer les variables suivantes :

- `SECRET_KEY` : Clé secrète Django (générer une nouvelle clé)
- `DEBUG` : Mettre à `False` en production
- `ALLOWED_HOSTS` : Liste des domaines autorisés
- `DATABASE_URL` : URL de connexion à la base de données PostgreSQL

### Fichiers statiques et médias

En développement, les fichiers sont servis automatiquement. En production, configurez votre serveur web (Nginx/Apache) pour servir :

- **Fichiers statiques** : `/staticfiles/`
- **Fichiers médias** : `/media/`

Collecter les fichiers statiques :

```bash
python manage.py collectstatic
```

---

## Utilisation

### Première connexion

1. Accédez à **http://127.0.0.1:8000/**
2. Connectez-vous avec le compte superutilisateur créé
3. Accédez au **Panneau d'administration** depuis le tableau de bord

### Créer des utilisateurs

1. Dans le panneau d'administration, utilisez le formulaire **"Créer un utilisateur"**
2. Remplissez les informations (username, nom, prénom, email, rôle)
3. Choisissez le rôle : **Enseignant** ou **Parent**
4. Définissez un mot de passe

### Créer des classes

1. Dans le panneau d'administration, utilisez le formulaire **"Créer une classe"**
2. Remplissez : nom de la classe, niveau, enseignant responsable
3. Un canal de communication sera automatiquement créé

### Créer des élèves

1. Dans le panneau d'administration, utilisez le formulaire **"Créer un élève"**
2. Remplissez : prénom, nom, date de naissance, classe
3. Associez un ou plusieurs parents

### Créer une discussion privée (Enseignant)

1. Accédez à **Discussions** → **Nouvelle discussion**
2. Donnez un titre
3. Sélectionnez un élève (les parents seront automatiquement ajoutés)
4. Rédigez votre premier message

### Communiquer via un canal de classe

1. Accédez à **Canaux**
2. Sélectionnez le canal de votre classe
3. Rédigez un message (avec possibilité d'ajouter des images)
4. Tous les parents de la classe recevront le message

### Consulter la galerie de photos

1. Accédez à **Galerie de photos**
2. Consultez toutes les images partagées dans vos discussions et canaux
3. Navigation paginée (20 images par page)

---

## Structure du projet

```
institut-caryamil/
│
├── accounts/                   # Application de gestion des comptes
│   ├── migrations/
│   ├── templates/
│   │   └── accounts/
│   │       ├── login.html
│   │       └── profile_setup.html
│   ├── admin.py
│   ├── models.py              # Modèle Profile
│   ├── urls.py
│   └── views.py               # Connexion, déconnexion, profil
│
├── school/                     # Application principale
│   ├── migrations/
│   ├── templates/
│   │   └── school/
│   │       ├── admin_panel.html
│   │       ├── base.html
│   │       ├── dashboard.html
│   │       ├── discussion_list.html
│   │       ├── discussion_detail.html
│   │       ├── channel_list.html
│   │       ├── channel_detail.html
│   │       ├── photo_list.html
│   │       └── ...
│   ├── admin.py
│   ├── forms.py               # Formulaires Django
│   ├── models.py              # Models : Class, Student, Discussion, Channel, Message, etc.
│   ├── urls.py
│   └── views.py               # Toutes les vues de l'application
│
├── config/                     # Configuration Django
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py            # Configuration principale
│   ├── urls.py                # URLs principales
│   └── wsgi.py
│
├── media/                      # Fichiers médias (images uploadées)
├── staticfiles/                # Fichiers statiques collectés (production)
│
├── manage.py                   # Script de gestion Django
├── requirements.txt            # Dépendances Python
├── DATABASE_SCHEMA.md          # Schéma de base de données détaillé
├── ANALYSE.md                  # Document d'analyse (scénarios, use cases)
├── CONCEPTION.md               # Document de conception (diagramme de classes)
└── README.md                   # Ce fichier
```

---

## Documentation

La documentation complète du projet est disponible dans les fichiers suivants :

- **[DATABASE_SCHEMA.md](DATABASE_SCHEMA.md)** : Schéma détaillé de la base de données avec toutes les tables et relations
- **[ANALYSE.md](ANALYSE.md)** : Document d'analyse avec scénarios d'utilisation, liste des fonctionnalités et diagramme de cas d'utilisation
- **[CONCEPTION.md](CONCEPTION.md)** : Document de conception avec diagramme de classes et architecture technique

---

## Commandes utiles

### Gestion de la base de données

```bash
# Créer de nouvelles migrations
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Réinitialiser la base de données (ATTENTION : supprime toutes les données)
python manage.py flush
```

### Gestion des utilisateurs

```bash
# Créer un superutilisateur
python manage.py createsuperuser

# Changer le mot de passe d'un utilisateur
python manage.py changepassword <username>
```

### Développement

```bash
# Lancer le serveur de développement
python manage.py runserver

# Lancer le serveur sur un port spécifique
python manage.py runserver 8080

# Lancer le shell Django (pour tester des requêtes)
python manage.py shell

# Collecter les fichiers statiques
python manage.py collectstatic
```

### Tests (si implémentés)

```bash
# Lancer tous les tests
python manage.py test

# Lancer les tests d'une application spécifique
python manage.py test school
```

---

## Dépannage

### Problème : Erreur lors des migrations

**Solution** : Supprimer le fichier `db.sqlite3` et les dossiers `migrations/` dans chaque application, puis recréer les migrations :

```bash
python manage.py makemigrations accounts
python manage.py makemigrations school
python manage.py migrate
```

### Problème : Images non affichées

**Solution** : Vérifier que les paramètres `MEDIA_URL` et `MEDIA_ROOT` sont correctement configurés dans `settings.py`, et que les URLs de média sont ajoutées en mode développement.

### Problème : Page 404 ou 500

**Solution** : Vérifier les logs dans la console. Activer `DEBUG = True` en développement pour voir les détails des erreurs.

---

## Déploiement en production

Pour déployer l'application en production :

1. **Changer la base de données** vers PostgreSQL ou MySQL
2. **Définir `DEBUG = False`** dans `settings.py`
3. **Configurer `ALLOWED_HOSTS`** avec votre domaine
4. **Générer une nouvelle `SECRET_KEY`** sécurisée
5. **Utiliser un serveur WSGI** (Gunicorn, uWSGI)
6. **Configurer un reverse proxy** (Nginx, Apache)
7. **Activer HTTPS** avec un certificat SSL/TLS
8. **Collecter les fichiers statiques** : `python manage.py collectstatic`
9. **Mettre en place des sauvegardes** régulières de la base de données

### Exemple de configuration Nginx

```nginx
server {
    listen 80;
    server_name votre-domaine.com;

    location /static/ {
        alias /chemin/vers/institut-caryamil/staticfiles/;
    }

    location /media/ {
        alias /chemin/vers/institut-caryamil/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

---

## Contribuer

Les contributions sont les bienvenues ! Pour contribuer :

1. **Fork** le projet
2. Créez une **branche** pour votre fonctionnalité (`git checkout -b feature/nouvelle-fonctionnalite`)
3. **Committez** vos changements (`git commit -m 'Ajout d'une nouvelle fonctionnalité'`)
4. **Pushez** vers la branche (`git push origin feature/nouvelle-fonctionnalite`)
5. Ouvrez une **Pull Request**

### Règles de contribution

- Respecter les conventions de code Python (PEP 8)
- Ajouter des tests pour les nouvelles fonctionnalités
- Documenter les changements importants
- Écrire des messages de commit clairs et descriptifs

---

## Sécurité

Si vous découvrez une vulnérabilité de sécurité, veuillez **ne pas** ouvrir une issue publique. Contactez directement l'équipe de développement.

---

## Auteurs

- **Équipe Institut Caryamil**

---

## Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

---

## Support

Pour toute question ou problème :

- 📧 Email : support@institut-caryamil.fr
- 📝 Issues GitHub : [https://github.com/votre-username/institut-caryamil/issues](https://github.com/votre-username/institut-caryamil/issues)

---

## Remerciements

Merci à tous les contributeurs qui ont participé au développement de ce projet !

---

**Fait avec ❤️ pour faciliter la communication école-famille**
