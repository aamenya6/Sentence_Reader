# Algorithm for Sentence Reader

Simple algorithm that reads a sentence and reports the number of characters, words, and vowels it contains. Processing stops at the first terminating period (`.`).

## Problem

Read a sentence (terminated by a point) and compute:

- Length of the sentence (characters before the terminating `.`)
- Total number of words
- Number of vowels (a, e, i, o, u)

## Algorithm (pseudocode)

Algorithm: Sentence_Analysis

Input:
sentence : STRING // expected to contain a terminating '.' but algorithm stops at first '.'

Output:
charCount, wordCount, vowelCount : INTEGER

BEGIN
// Handle empty input
If sentence is empty or contains only whitespace then
RETURN (0, 0, 0)
EndIf

charCount = 0
wordCount = 0
vowelCount = 0
inWord = FALSE

For each character c in sentence do
// stop at the first period
If c = '.' then
Break
EndIf

    // count every character before the terminating period
    charCount = charCount + 1

    // detect words as contiguous alphanumeric sequences
    If isAlnum(c) then
      If inWord = FALSE then
        wordCount = wordCount + 1
        inWord = TRUE
      EndIf
    Else
      inWord = FALSE
    EndIf

    // count vowels (letters only, case-insensitive)
    If isLetter(c) then
      lc = toLower(c)
      If lc = 'a' OR lc = 'e' OR lc = 'i' OR lc = 'o' OR lc = 'u' then
        vowelCount = vowelCount + 1
      EndIf
    EndIf

EndFor

RETURN (charCount, wordCount, vowelCount)
END

## Examples

- Input: `Hello, world.`

  - charCount = 12 (includes comma and space)
  - wordCount = 2
  - vowelCount = 3 (e, o, o)

- Input: ` This  is  spaced.`
  - charCount = 15 (counts spaces before the '.')
  - wordCount = 3
  - vowelCount = 4

## License

Copyright <2025> <Abel>

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE..
