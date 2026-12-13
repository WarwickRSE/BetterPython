# Examples for 'Better Python' part 2

This repository contains examples for Part 2 of the training course 'Better 
Python' run at the University of Warwick in December 2026

To run the examples, create a virtual environment, activate it and install the 
required python packages with pip.

```
python -m venv my-venv
source ./my-venv/bin/activate
pip install -r requirements.txt
```

To work through and Example, go to the line with `#ENTRY POINT` and read 
through the information and instruction. If anything is unclear or you get 
stuck ask for help.

## 1. Profiling with cProfile

__What you will learn__
- What is profiling?
- Basic usage of cProfile and how interpret the output of cProfile.
- How to generate visualisations of the profile output.

__Example files__
- Example_01_planetary_motion.py
- Example_02_dummy_program.py

## 2. Performant algorithms, datastructures and libraries.

__What you will learn__
- Performance improvements through changing the algorithm or datastructure.
- Replacing plain python with using performant libraries.
- Vectorisation using NumPy.

__Example files__
- Example_02_find_item.py
- Example_04_blurring.py
- Example_05_vectorization.py

## 3. Don't repeat yourself - Memoization/Caching
__What you will learn__
- What is memoization and why is it used?
- How to use `lru_cache` from the `functools` library for caching.
- When caching/memoization can be used.
- What are pure functions?

__Example files__
- Example_06_cache.py
- Example_06A_pure_functions.py


## 4. Just-in-time compilation
__What you will learn__
- What is Just-in-time compilation?
- Basic usage of the Numba JIT compiler.

__Example files__
- Example_08_jit.py

## 5. Apply what you've learned.
In the final example you get a chance to apply what you have learned!
__Example file__
- Example_09_optimise.py