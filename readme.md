# Problem

     reading a sentence.

# Algorithm Sentence_Reader

# VAR

    char,words,vowels : INTEGER;

# BEGIN

     // Enter a sentence that ends with a point. //

## char = 0

## words = 1

## vowels = 0

## For each character c in sentence do

     char = char + 1

         If c = ' ' then
         words = words + 1
     EndIf

## If c = 'a' or c = 'e' or c = 'i' or c = 'o' or c = 'u' or

           c = 'A' or c = 'E' or c = 'I' or c = 'O' or c = 'U' then
           vowels = vowels + 1
     EndIf

EndFor

## "The length of the sentence is" char

## "The number of words is" words

## "The number of vowels is" vowels

# END

# License

Copyright <2025> <Abel>

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
