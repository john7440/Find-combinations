# Find-combinations

Exercice Python de retour sur trace : trouver les combinaisons d’entiers strictement positifs dont la somme atteint une cible. Une valeur peut être réutilisée plusieurs fois.

## Approche

Les candidats sont triés. À chaque niveau, l’algorithme ajoute une valeur, poursuit la recherche puis la retire avant de tester un autre choix. Il ne revient pas aux indices précédents et arrête une branche dès qu’un candidat ferait dépasser la cible.

## Exécution

Python 3 suffit, sans dépendance externe. Depuis la racine :

```bash
python find_combinations.py
python combinations_explained.py
```

- `find_combinations.py` affiche les solutions pour plusieurs exemples aléatoires.
- `combinations_explained.py` affiche aussi la trace des choix et des retours arrière.

Les démonstrations n’effectuent pas d’assertions. Fournir des candidats positifs et distincts : l’algorithme ne valide pas les entrées et ne déduplique pas les valeurs répétées.
