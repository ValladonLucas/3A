import os, sys
import multiprocessing as mp

dicoNotes = { "E1" : [10, 15, 20], "E2" : [12, 16, 15], "E3" : [11, 13, 20], }

N = len(dicoNotes)

def moyenne