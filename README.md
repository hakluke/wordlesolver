# Wordle Solver 
Little python script + dictionary to help solve Wordle puzzles

## Usage
Usage: ./wordlesolver.py [letters in word] [letters not in word] [placemen]t [yellow letters]

- [letters in word] is just any letters that you know are in the word, without spaces, for example: fa
- [letters not in word] is just any letters that you know are not in the word, without space, for example: bqwetl
- [placement] should have the actual placement for any letters that went green, with any unknowns marked as an underscore, for example f___r
- [yellow letters] is optional: letters that are in the word but not in a given position. Use `letter:position` pairs with positions numbered 1-5, separated by commas, for example `a:2,e:4`

 ### Important
 If you can't fill out one of these fields because you don't yet have enough information, just replace it with a single question mark "?".=

## Demo

```
wordlesolver$ python3 wordlesolver.py fa bqwetl f___r
Loaded 15918 words from dictionary.
fakir
favor
fchar
friar
```

Yellow letters example: `a` is in the word, but not in position 2.

```
wordlesolver$ python3 wordlesolver.py fa bqwetl f___r a:2
Loaded 2315 words from dictionary.
friar
```

## Protip

- Try to use as many vowels as possible on the first guess, my first guess is always adieu.
- Actually, according to [this](https://www.reddit.com/r/wordle/comments/s3fjmw/all_the_best_starting_words_ranked_mathematically/) you might be better to use `roate` as your first guess!

## Want something better?

I just discovered [this one](https://github.com/CrispyConductor/wordle-solver) - it uses an algorithm to determine the best guess in every scenario, the guess that will narrow down the pool of solutions as much as possible!
