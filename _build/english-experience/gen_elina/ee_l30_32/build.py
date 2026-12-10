#!/usr/bin/env python3
"""Builder for Elina's Lessons 30-32 (Stage 3, Mimi era).
Reuses the builder of Lessons 27-29 (Lesson 14 template + the Mimi slide skeleton) with this folder's content files.
Usage: python3 build.py l30 l31 l32
"""
import sys, os, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
spec = importlib.util.spec_from_file_location('b2729', HERE + '../ee_l27_29/build.py')
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
b.HERE = HERE   # read l30.py, l31.py, l32.py from this folder

if __name__ == '__main__':
    for n in sys.argv[1:]:
        assert n in ('l30', 'l31', 'l32'), 'this builder writes only Lessons 30, 31 and 32'
        b.build(n)
