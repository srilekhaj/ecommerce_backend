Absolutely! This is actually one of the most valuable parts of our learning so far. We didn't just study JavaScript syntax; we practised predicting output, tracing execution, understanding type coercion and operator precedence.

Let's collect those brain-teaser exercises in one place, including their step-by-step execution.

JavaScript brain teasers – Part 1

1. Basic addition and string concatenation

Question 1

javascript

console.log(10 + 20);

Execution:

text

10 + 20
= 30

Output: 30Both operands are numbers, so normal addition happens.

Question 2

javascript

console.log(10 + 20 + "20");

Execution:

text

10 + 20       = 30
30 + "20"     = "3020"

Output: "3020"Question 3

javascript

console.log("10" + 20 + 30 + 40);

Execution:

text

"10" + 20       = "1020"
"1020" + 30     = "102030"
"102030" + 40   = "10203040"

Output: "10203040"Question 4

javascript

console.log(10 + 20 + 30 + "40");

Execution:

text

10 + 20         = 30
30 + 30         = 60
60 + "40"       = "6040"

Output: "6040"2. Mixing addition and subtraction

Question 5

javascript

console.log(10 + 20 + "30" - 10);

Execution:

text

10 + 20       = 30
30 + "30"     = "3030"
"3030" - 10   = 3020

Output: 3020Why?

+ performs concatenation when a string is involved, whereas - converts numeric strings into numbers.

Question 6

javascript

console.log("100" - 20 + "10" * 2);

Execution:

First, multiplication:

text

"10" * 2 = 20

Then left to right:

text

"100" - 20 = 80
80 + 20    = 100

Output: 100Question 7

javascript

console.log("50" + 10 * 2 - 5);

Execution:

text

10 * 2       = 20
"50" + 20    = "5020"
"5020" - 5   = 5015

Output: 5015Question 8

javascript

console.log(100 - "20" + "5" * 2);

Execution:

text

"5" * 2       = 10
100 - "20"    = 80
80 + 10       = 90

Output: 903. Combining multiple operators

These were particularly useful exercises because you had to apply precedence and type conversion together.

Question 9

javascript

console.log("100" - 50 + "20" * 2 + "5");

Execution:

Execution flow

1. Multiplication first
   "20" * 2 → 40
2. Subtraction
   "100" - 50 → 50
3. Addition
   50 + 40 → 90
4. String concatenation
   90 + "5" → "905"

Final output

905

Question 10

javascript

console.log("10" + 5 * 2 - 5 + "3" * 2);

Execution:

text

5 * 2          = 10
"3" * 2        = 6

"10" + 10      = "1010"
"1010" - 5     = 1005
1005 + 6       = 1011

Output: 1011Question 11

javascript

console.log(10 + "5" * 2 + "20" - 10);

Execution:

text

"5" * 2       = 10

10 + 10       = 20
20 + "20"     = "2020"
"2020" - 10   = 2010

Output: 20104. Summary of all our brain teasers

No. | Expression | Output
1 | 10 + 20 | 30
2 | 10 + 20 + "20" | "3020"
3 | "10" + 20 + 30 + 40 | "10203040"
4 | 10 + 20 + 30 + "40" | "6040"
5 | 10 + 20 + "30" - 10 | 3020
6 | "100" - 20 + "10" * 2 | 100
7 | "50" + 10 * 2 - 5 | 5015
8 | 100 - "20" + "5" * 2 | 90
9 | "100" - 50 + "20" * 2 + "5" | "905"
10 | "10" + 5 * 2 - 5 + "3" * 2 | 1011
11 | 10 + "5" * 2 + "20" - 10 | 2010

5. The execution rules you discovered

These are the most important takeaways from our problem-solving sessions.

Rule 1: Operator precedence

Multiplication and division happen before addition and subtraction.

Rule 2: Left-to-right evaluation

+ and - have equal precedence, so they are evaluated left to right.

Rule 3: Addition

+ can perform numeric addition or string concatenation.

Rule 4: Subtraction

- performs numeric subtraction, converting numeric strings into numbers.

Rule 5: Multiplication and division

Numeric strings are converted into numbers.

Rule 6: Type coercion

JavaScript automatically converts values when required by an operation.

6. One important correction to remember

A string does not permanently turn the entire expression into string concatenation.

For example:

javascript

console.log("10" + 20 - 5);

Execution:

text

"10" + 20 = "1020"
"1020" - 5 = 1015

Output: 1015

Every operation is evaluated according to its own operator rules.

7. Final brain teaser – Test yourself

Now let's see if you can solve a new combination without help.

Your execution test

3 questions

Question 1

console.log(10 + "20" * 2 + "5");
!"20" * 2 = 40 → 10 + 40 = 50 → 50 + "5" = "505"
Question 2

console.log("100" + 20 - 10 * 2);
10 * 2 = 20 → "100" + 20 = "10020" → "10020" - 20 = 10000
Question 3

console.log(50 - "10" + "5" * 3 + "2");

"5" * 3 = 15 → 50 - "10" = 40 → 40 + 15 = 55 → 55 + "2" = "552"