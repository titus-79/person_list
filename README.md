# PERSON_LIST

## Initialisation du projet

### Vérification de l'installation de python

```shell
python --version
# Python X.YY.ZZ
```
### Environnement virtuel

```shell
# création de l'environnement virtuel dans le dossier de ton projet
# à ne faire qu'une seule fois !
python -m venv .venv
```
Activer l'environnement de projet
```shell
# à faire à chaque initialisation ou récupération de ton projet
#sous linux
source .venv/Scripts/activate
# ou sur les terminaux autres que Git Bash : 
.venv\Scripts\activate
```

### Installation des dépendance du projet

```shell
pip install -r requirements.txt
```

## Executer le script
```shell
python scrypt.py
```