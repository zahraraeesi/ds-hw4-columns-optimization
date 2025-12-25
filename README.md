# ds-hw4-column-optimization

This project is a solution to Homework 4 of the Data Structures course, addressing the Stable Columns problem.

## Description
The program processes three-dimensional rectangular blocks and groups them based on their base dimensions (x, y).
For each group, the blocks are analyzed to determine the most stable column that can be formed.

To efficiently store and retrieve blocks with identical base dimensions, a custom hash table is implemented.
The hash table uses open addressing with linear probing for collision handling.

## Input and Output
- The input is read from the file input.txt
- The output is written to the file output.txt

## Files
- solution.py: implementation of the algorithm
- input.txt: input data
- output.txt: output results