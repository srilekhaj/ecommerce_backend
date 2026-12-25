Absolutely! Let's create proper JavaScript learning notes covering everything we've learned so far.

I'll organize them like study notes so you can revise them later. I'll include Python comparisons wherever useful.

JavaScript Notes – Part 1

JavaScript color icon in PNG, SVG

JavaScript: Beginner to Advanced

Part 1 completed topicsConcepts, syntax, examples and practice

Topics covered

- Variables and data types
- Equality operators
- Type coercion
- Operator precedence
- Arithmetic and assignment operators
- Conditional statements
- Loops
- Template literals

1. Introduction to JavaScript

JavaScript is a programming language used to make websites interactive.

Examples:

- Button clicks
- Form validation
- Animations
- Dynamic website content
- Web applications

First JavaScript program:

javascript

console.log("Hello World!");

Output:

text

Hello World!

Python comparison:

python

print("Hello World!")

Python | JavaScript
print() | console.log()
Indentation defines blocks | {} defines blocks
# comments | // comments
True | true
False | false
None | null (closest common equivalent)

2. Variables

Variables are used to store data.

JavaScript has three declaration keywords.

let

Used when the value may change.

javascript

let age = 25;
age = 30;

console.log(age); // 30

const

Used when a variable should not be reassigned.

javascript

const country = "India";

console.log(country);

Reassignment causes an error:

javascript

const age = 25;
age = 30; // TypeError

var

Older way of declaring variables.

javascript

var city = "Chennai";

Keyword | Reassignment | Scope
var | Yes | Function scope
let | Yes | Block scope
const | No | Block scope

Best practice: Prefer const by default and use let when reassignment is needed.

3. Data Types

JavaScript has several data types.

Data type | Example
String | "Hello"
Number | 10, 10.5
Boolean | true, false
Undefined | undefined
Null | null
Object | {name: "Alex"}
Array | [10, 20, 30]
BigInt | 100n

Important: Number vs Python int and float

Python:

python

a = 10
b = 10.5

print(type(a))  # int
print(type(b))  # float

JavaScript:

javascript

let a = 10;
let b = 10.5;

console.log(typeof a); // number
console.log(typeof b); // number

JavaScript uses the same Number type for ordinary integers and decimals.

typeof operator

Used to identify the type of a value.

javascript

console.log(typeof 100);       // number
console.log(typeof "Hello");   // string
console.log(typeof true);      // boolean
console.log(typeof undefined); // undefined

One interesting detail:

javascript

console.log(typeof null); // object

This is a historical JavaScript quirk.

4. Equality Operators

Two important equality operators:

Operator | Meaning
== | Loose equality
=== | Strict equality

Loose equality

JavaScript can convert types before comparing.

javascript

console.log(10 == "10"); // true

Why?

- 10 is a Number.
- "10" is a String.
- JavaScript converts the string into a number.
- Both values become 10.

Strict equality

Checks value and type without type coercion.

javascript

console.log(10 === "10"); // false

Because Number and String are different types.

More examples:

javascript

console.log(5 == "5");   // true
console.log(5 === "5");  // false

console.log(true == 1);  // true
console.log(true === 1); // false

console.log(10 === 10);  // true

Best practice: Prefer === and !== in normal JavaScript development.

5. Type Coercion

Type coercion means JavaScript automatically converts one data type into another.

A. Addition (+)

The + operator can perform either addition or string concatenation.

javascript

console.log(10 + 20);     // 30
console.log(10 + "20");   // "1020"
console.log("10" + 20);   // "1020"

When a string participates in +, JavaScript generally converts the other operand to a string.

B. Subtraction (-)

Subtraction performs numeric conversion.

javascript

console.log("10" - 5); // 5
console.log(20 - "5"); // 15

C. Multiplication (*)

javascript

console.log("10" * 2); // 20
console.log(5 * "3");  // 15

D. Division (/)

javascript

console.log("20" / 2); // 10
console.log(10 / 2);   // 5

Important comparison

Expression | Output
10 + "20" | "1020"
10 - "5" | 5
"10" * 2 | 20
"20" / 2 | 10

Explicit type conversion

Convert String to Number:

javascript

let x = "100";

console.log(Number(x)); // 100

Convert Number to String:

javascript

let y = 100;

console.log(String(y)); // "100"

Convert to Boolean:

javascript

console.log(Boolean(1)); // true
console.log(Boolean(0)); // false

NaN

NaN means Not a Number.

javascript

let x = Number("Hello");

console.log(x);        // NaN
console.log(typeof x); // number

Even NaN belongs to the JavaScript Number type.

6. Operator Precedence

Operator precedence determines which operation is performed first.

Priority | Operators
1 | Parentheses ()
2 | Multiplication *, Division /, Modulus %
3 | Addition +, Subtraction -

When operators have the same precedence, they are generally evaluated left to right for the arithmetic operators we've studied.

Example:

javascript

console.log(10 + 20 + "30" + 40);

Step by step:

text

10 + 20       = 30
30 + "30"     = "3030"
"3030" + 40   = "303040"

Another example:

javascript

console.log("100" - 50 + "20" * 2 + "5");

text

"20" * 2       = 40
"100" - 50     = 50
50 + 40        = 90
90 + "5"       = "905"

Output:

text

905

Remember: Operator precedence determines the order of operations. Type coercion determines how each operation handles its operands.

7. Arithmetic Operators

Operator | Meaning | Example | Output
+ | Addition | 10 + 5 | 15
- | Subtraction | 10 - 5 | 5
* | Multiplication | 10 * 5 | 50
/ | Division | 10 / 5 | 2
% | Remainder | 10 % 3 | 1
** | Power | 2 ** 3 | 8

Python difference: Floor division

Python:

python

print(10 // 3) # 3

JavaScript:

javascript

console.log(Math.floor(10 / 3)); // 3

JavaScript does not have Python's // floor-division operator.

8. Assignment Operators

These operators update variable values.

javascript

let x = 10;

x += 5; // x = x + 5
console.log(x); // 15

x -= 3; // x = x - 3
console.log(x); // 12

x *= 2; // x = x * 2
console.log(x); // 24

x /= 4; // x = x / 4
console.log(x); // 6

Other assignment operators include:

- %=
- **=

9. Comparison Operators

Operator | Meaning
== | Equal
=== | Strictly equal
!= | Not equal
!== | Strictly not equal
> | Greater than
< | Less than
>= | Greater than or equal
<= | Less than or equal

Example:

javascript

let a = 10;
let b = 20;

console.log(a > b);  // false
console.log(a < b);  // true
console.log(a !== b); // true

10. Increment and Decrement

Increment increases a variable by 1.

javascript

let x = 10;

x++;

console.log(x); // 11

Decrement decreases a variable by 1.

javascript

let y = 10;

y--;

console.log(y); // 9

There are also prefix and postfix forms:

javascript

let a = 5;

console.log(a++); // 5
console.log(a);   // 6

let b = 5;

console.log(++b); // 6

- a++: Returns the current value, then increments.
- ++b: Increments first, then returns the new value.

11. Conditional Statements

Conditional statements allow programs to make decisions.

if

javascript

let age = 20;

if (age >= 18) {
    console.log("Eligible");
}

Python comparison:

python

age = 20

if age >= 18:
    print("Eligible")

if...else

javascript

let age = 16;

if (age >= 18) {
    console.log("Adult");
} else {
    console.log("Minor");
}

if...else if...else

javascript

let marks = 75;

if (marks >= 90) {
    console.log("Grade A");
} else if (marks >= 70) {
    console.log("Grade B");
} else if (marks >= 50) {
    console.log("Grade C");
} else {
    console.log("Fail");
}

Logical operators

| JavaScript | Python | Meaning | |---|---|---| | && | and | AND | | || | or | OR | | ! | not | NOT |

Example:

javascript

let age = 25;
let hasLicense = true;

if (age >= 18 && hasLicense) {
    console.log("You can drive");
}

switch statement

javascript

let day = 2;

switch (day) {
    case 1:
        console.log("Monday");
        break;

    case 2:
        console.log("Tuesday");
        break;

    case 3:
        console.log("Wednesday");
        break;

    default:
        console.log("Invalid day");
}

break stops execution from falling through to the next case.

12. Loops

Loops execute a block of code repeatedly.

A. for loop

javascript

for (let i = 1; i <= 5; i++) {
    console.log(i);
}

Output:

text

1
2
3
4
5

Three important parts:

javascript

for (let i = 1; i <= 5; i++)

Part | Purpose
let i = 1 | Initialization
i <= 5 | Condition
i++ | Increment

Python comparison:

python

for i in range(1, 6):
    print(i)

B. while loop

javascript

let i = 1;

while (i <= 5) {
    console.log(i);
    i++;
}

The loop runs while the condition remains true.

C. do...while loop

javascript

let i = 10;

do {
    console.log(i);
    i++;
} while (i <= 5);

Output:

text

10

Important: A do...while loop executes at least once.

D. break

Stops the loop.

javascript

for (let i = 1; i <= 5; i++) {
    if (i === 3) {
        break;
    }

    console.log(i);
}

Output:

text

1
2

E. continue

Skips the current iteration.

javascript

for (let i = 1; i <= 5; i++) {
    if (i === 3) {
        continue;
    }

    console.log(i);
}

Output:

text

1
2
4
5

F. for...of

Used to iterate over iterable values, such as arrays.

javascript

let fruits = ["Apple", "Mango", "Orange"];

for (let fruit of fruits) {
    console.log(fruit);
}

Python comparison:

python

fruits = ["Apple", "Mango", "Orange"]

for fruit in fruits:
    print(fruit)

13. Template Literals

Template literals make it easier to insert variables and expressions into strings.

They use backticks instead of ordinary quotation marks.

javascript

let name = "Alex";
let age = 25;

console.log(`My name is ${name} and I am ${age} years old.`);

Output:

text

My name is Alex and I am 25 years old.

Multiplication table example

javascript

let n = 5;

for (let i = 1; i <= 10; i++) {
    console.log(`${n} x ${i} = ${n * i}`);
}

Output:

text

5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
...
5 x 10 = 50

Python comparison:

python

print(f"{n} x {i} = {n * i}")

14. Coding exercises we practised

These are useful revision problems.

Exercise 1: Print even numbers from 2 to 20

javascript

for (let i = 2; i <= 20; i += 2) {
    console.log(i);
}

Exercise 2: Multiplication table of 5

javascript

let n = 5;

for (let i = 1; i <= 10; i++) {
    console.log(`${n} x ${i} = ${n * i}`);
}

Your learning progress

JavaScript roadmap

Completed topics

12 topics

Introduction

Variables

Data types

Equality operators

Type coercion

Operator precedence

Arithmetic operators

Assignment operators

Comparison operators

Increment and decrement

Conditional statements

Loops and template literals

Coming next

1. Functions
2. Arrays
3. Objects
4. Array methods
5. String methods
6. DOM manipulation
7. ES6+ features
8. Promises and async/await
9. Projects

Next lesson: Functions in JavaScript

We'll cover:

- Function declaration
- Function expression
- Parameters and arguments
- Return statement
- Arrow functions
- Python vs JavaScript functions
