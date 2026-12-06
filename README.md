# ue19-lab-05

Petite application Python qui utilise la librairie `requests` pour récupérer une blague sur JokesAPI et l'afficher dans le terminal.

## Fonctionnalités

- Appelle l'API JokesAPI et affiche une blague au hasard.
- Gère les blagues en une partie et celles en deux parties (question et réponse).

## Installation

Il faut avoir Docker installé, puis :

```bash
git clone https://github.com/rcap911/ue19-lab-05.git
cd ue19-lab-05
docker build -t ue19-lab-05 .
```

## Lancement

```bash
docker run --rm ue19-lab-05
```

## Fichiers

- `app.py` : le programme
- `requirements.txt` : les dépendances
- `Dockerfile` : pour créer l'image