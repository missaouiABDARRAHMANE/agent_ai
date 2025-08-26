# README.md

# Python App

Ce projet est une application Python qui inclut des fonctions utilitaires et des tests unitaires.

## Structure du Projet

```
python-app
├── src
│   ├── __init__.py          # Indique que le dossier est un package Python
│   └── utils.py             # Contient les fonctions utilitaires
├── tests
│   ├── __init__.py          # Indique que le dossier est un package Python
│   └── test_utils.py        # Contient les tests unitaires pour utils.py
├── .env                     # Fichier pour les variables d'environnement
├── requirements.txt         # Liste des dépendances du projet
└── README.md                # Documentation du projet
```

## Prérequis

Avant de commencer, assurez-vous d'avoir installé Python 3.7 ou une version ultérieure. Vous aurez également besoin de `pip` pour gérer les dépendances.

## Installation

1. Clonez ce dépôt sur votre machine locale :
   ```
   git clone <URL_DU_DEPOT>
   cd python-app
   ```

2. Créez un environnement virtuel :
   ```
   py -m venv .venv
   ```

3. Activez l'environnement virtuel :
   - Sur Windows :
     ```
     .\.venv\Scripts\Activate
     ```
   - Sur macOS/Linux :
     ```
     source .venv/bin/activate
     ```

4. Installez les dépendances :
   ```
   pip install -r requirements.txt
   ```

## Utilisation

1. Configurez vos variables d'environnement dans le fichier `.env`. Par exemple :
   ```
   SECRET_KEY=your_secret_key
   DEBUG=True
   ```

2. Exécutez votre application ou utilisez les fonctions utilitaires dans `src/utils.py`.

## Tests

Pour exécuter les tests unitaires, utilisez la commande suivante :
```
python -m unittest discover -s tests
```

Cela recherchera automatiquement tous les fichiers de test dans le dossier `tests`.

## Contribuer

Si vous souhaitez contribuer à ce projet :
1. Forkez le dépôt.
2. Créez une branche pour vos modifications :
   ```
   git checkout -b feature/nom-de-la-fonctionnalite
   ```
3. Soumettez une pull request.

## Licence

Ce projet est sous licence MIT. Consultez le fichier `LICENSE` pour plus de détails.