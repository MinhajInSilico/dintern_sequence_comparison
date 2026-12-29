# DNA Sequence Comparison
A beginner Python program that compares two short DNA sequences position by position. 

## Features
- Cheques that each sequence has only A, T, G, C and is 20 to 50 bases long
- Cheques that both sequences have the same length
- Marks matches with '|' and mismatches with '.'
- Shows the number of matches and mismatches,the mismatch positions and the percentage identity 
- Compares three pairs of sequences upon input by the user

## How to run
Requires Python 3.7 +

## Percentage Identity
Percentage identity is calculated by using the formula:
    identity = (matching positions / sequence length) x 100

## Key concepts
Sequence similarity, Mismatches, Percentage identity

## Limitation
The sequences are not aligned, so insertions and deletions are not handled

## Sample output
![Output](output.png)