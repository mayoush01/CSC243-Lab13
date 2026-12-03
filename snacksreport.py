#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 19:52:44 2026

@author: maya
"""
def main():
    sold = {}
    kinds = {}
    rows = []

    try:
        with open("snacks.txt", "r") as file:
            for line in file:
                name, snack, amount = line.strip().split(",")

                try:
                    amount = int(amount)
                except ValueError:
                    continue

                rows.append([name, snack, amount])

                sold[name] = amount

                if snack not in kinds:
                    kinds[snack] = []

                kinds[snack].append(name)

    except FileNotFoundError:
        print("File not found.")
        return

    print(len(rows))
    print("Sold:", sold)
    print("Kinds:", kinds)
    print(len(kinds["chips"]))

    with open("big.txt", "w") as file:
        for name, snack, amount in rows:
            if amount >= 3:
                file.write(name + "\n")


main()