#!/usr/bin/env python3
"""Example executable script for the rigi project.

Run with: python3 scripts/rigi_example.py
Requires esys-escript to be installed.
"""

import rigi

import esys.escript as escript


def main():
    print(f"rigi version: {rigi.__version__}")
    print(f"escript imported from: {escript.__file__}")


if __name__ == "__main__":
    main()
