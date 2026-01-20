import os, sys, random

if __name__ == "__main__":

    N = 5

    (NombresPairs_r, NombresPairs_w) = os.pipe()
    (NombresImpairs_r, NombresImpairs_w) = os.pipe()
    (SommePairs_r, SommePairs_w) = os.pipe()
    (SommeImpairs_r, SommeImpairs_w) = os.pipe()

    