#!/usr/bin/python3

import os
import sys, string, re

# split a word into an array of characters
def split(word):
    return [char for char in word]

def usage():
    print("Usage: ./wordlesolver.py <letters in word> <letters not in word> <placement> [yellow letters]")
    print("<letters in word> is just any letters that you know are in the word, without spaces, e.g. vr")
    print("<letters not in word> is any letters that you know are NOT in the word, without spaces, e.g. qxu")
    print("<placement> should have the actual placement for any letters that went green, with any unknowns marked as an underscore, for example __v_r")
    print("<yellow letters> is optional: letters that are in the word but not in a given position, as letter:position pairs (positions 1-5), e.g. a:2,e:4")
    print("")
    print("NOTE: if you do not have enough information to fill out one of these fields, replace that field with a single question mark \"?\"")

def fail(message):
    print(message)
    sys.exit(1)

# validate args
if len(sys.argv) not in (4, 5):
    usage()
    sys.exit(1)

dictionary_path = os.path.join(os.path.dirname(os.path.realpath(__file__)), "words.txt")
dictionary = open(dictionary_path, "r")
words = dictionary.readlines()
print("Loaded " + str(len(words)) + " words from dictionary.")
dictionary.close()

# this will be the array with the possible answers
solutions = []

# remove new lines from words in array, put them into solutions array
for word in words:
   solutions.append(word.strip())

# check sys.argv[1] and sys.argv[2]
allowed = set(string.ascii_lowercase + '?')
if not set(sys.argv[1] + sys.argv[2]) <= allowed:
   fail("The first and second arguments should either be lowercase letters, or a single question mark (?) as a placeholder")

# remove words without the necessary chars
if sys.argv[1] != '?':
    solutions = [x for x in solutions if all(y in x for y in sys.argv[1])]

# remove words with characters that we know aren't in the solution
if sys.argv[2] != '?':
    solutions = [x for x in solutions if all(y not in x for y in sys.argv[2])]

# do some checks to the user regex
def errorout():
    print("Second argument should be exactly 5 characters long, consisting of letters and underscores only")
    sys.exit(1)

regex = sys.argv[3]
if regex == '?':
    regex = "_____"
allowed = set(string.ascii_lowercase + '_')
if not set(regex) <= allowed:
    errorout()
if len(regex) != 5:
    errorout()
    
regex = regex.replace("_", ".")

# match based on regex
regex_pattern = "^" + regex + "$"
pattern = re.compile(regex_pattern)

solutions = [word for word in solutions if pattern.match(word)]

# yellow letters: in the word, but not at the given position
if len(sys.argv) == 5 and sys.argv[4] != '?':
    yellow_allowed = set(string.ascii_lowercase + ':12345,')
    if not set(sys.argv[4]) <= yellow_allowed:
        fail("Yellow letters should be letter:position pairs separated by commas, e.g. a:2,e:4, or a single question mark (?) as a placeholder")
    yellows = []
    for part in sys.argv[4].split(','):
        if len(part) != 3 or part[1] != ':' or part[0] not in string.ascii_lowercase or part[2] not in '12345':
            fail("Yellow letters should be letter:position pairs separated by commas, e.g. a:2,e:4, or a single question mark (?) as a placeholder")
        yellows.append((part[0], int(part[2]) - 1))
    for letter, index in yellows:
        solutions = [x for x in solutions if letter in x and x[index] != letter]

for word in solutions:
    print(word)
