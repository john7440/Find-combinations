#!/usr/bin/env python
# -*- coding: utf-8 -*-

import random

def find_combinations(nums, target):
    """
    Find all combinations of numbers in 'nums' where the sum is equal to 'target'.
    Each number can be used multiple times in one combination.
    All valid combinations are returned in sorted order.

    :param nums: list of positive integers
    :param target: the target sum
    :return: list of all possible combinations
    """

    # On trie les nombres pour faciliter le contrôle de dépassement
    number = sorted(nums)
    result = []


    def backtracking(combinations, start_index, total):
        """
        This is our backtracking function.

        :param combinations: possible combinations
        :param start_index: starting index
        :param total: the total sum of the actual combinations
        :return: a list of all (valid) possible combinations named 'result'
        """
        # Notre cas de base : si la somme actuelle atteint la cible, on ajoute la
        # combinaison à result
        if total == target:
            result.append(list(combinations))

        elif total < target:

            # On parcourt les candidats à partir de l'index courant
            for x in range(start_index, len(number)):

                # Optimisation : si le fait d'ajouter ce nombre nous fait dépasser la cible, alors
                # c'est inutile de continuer
                if total + number[x] > target:
                    break

                # On ajoute le nombre à 'combinations'
                combinations.append(number[x])

                # Voici notre appel récursif avec le même index (étant donné que sa réutilisation est possible).
                backtracking(combinations, x, total + number[x])

                # On retire le denier élément pour explorer d'autres pistes
                # C’est le cœur du backtracking : on teste, on explore, puis on annule pour tester autre chose.
                combinations.pop()

    # On démarre la recherche avec une combinaison vide
    backtracking([],0,0)

    # À la fin, on retournera toutes les combinaisons valides trouvées
    return result


def tests():
    """
    This function tests the functionality of find_combinations with randomized inputs.
    """
    for target in [3, 5, 10, 20]:
        nums = random.sample(range(1, 10), k=random.randint(5, 9))
        print(f"Test avec nums = {nums} et target = {target}")
        print(find_combinations(nums, target))
        print("-" * 80)


def main():
    """
    This is the main function.
    It calls tests()

    :return:
    """
    tests()


if __name__ == '__main__':
    main()