Algorithm: Sentence_Analysis

Input:
  sentence : STRING  // expected to contain a terminating '.' but algorithm stops at first '.'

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