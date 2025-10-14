#!/usr/bin/env python
# -*- coding: utf-8 -*-

import random


def find_combinations(nums, target, verbose=False):
    """
    Find all combinations of numbers in 'nums' where the sum is equal to 'target'.
    Each number can be used multiple times in one combination.
    All valid combinations are returned in sorted order.

    :param nums: list of positive integers
    :param target: the target sum
    :param verbose: if True, prints the backtracking steps
    :return: list of all possible combinations
    """

    number = sorted(nums)
    result = []

    def backtracking(combinations, start_index, total, depth=0):
        indent = "  " * depth  # indentation for visual hierarchy

        if verbose:
            print(f"{indent}→ Essai: {combinations} (somme = {total})")

        if total == target:
            result.append(list(combinations))
            if verbose:
                print(f"{indent}✅ Solution trouvée: {combinations}")
            return

        if total > target:
            if verbose:
                print(f"{indent}❌ Dépassement: {combinations} (somme = {total})")
            return

        for x in range(start_index, len(number)):
            if total + number[x] > target:
                if verbose:
                    print(f"{indent}⛔ Stop: {combinations + [number[x]]} (somme > {target})")
                break

            combinations.append(number[x])
            backtracking(combinations, x, total + number[x], depth + 1)
            combinations.pop()

    backtracking([], 0, 0)
    return result


def tests():
    """
    This function tests the functionality of find_combinations with randomized inputs.
    """
    for target in [6]:
        nums = random.sample(range(1, 10), k=random.randint(5, 9))
        print(f"\n🔍 Test avec nums = {sorted(nums)} et target = {target}")
        combinations = find_combinations(nums, target, verbose=True)
        print(f"\n🎯 Combinaisons valides ({len(combinations)}): {combinations}")
        print("-" * 50)


def main():
    """
    Main function to run tests.
    """
    tests()


if __name__ == '__main__':
    main()
