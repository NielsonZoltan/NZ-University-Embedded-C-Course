---
tags: [index, c]
status: index
gen: 9a423b5c5bd3
---
# C Language Basics - Index

The core of the C language: types, operators, control flow and functions. Modules 1 and 2 of the course.

## The language
- [[C Language]]: A small, compiled systems language with direct access to memory
- [[C Standard]]: The ISO definition of C, revised as C89/C90, C99, C11, C17 and C23
- [[C89]]: The first standard C
- [[C99]]: Added stdint.h, bool, // comments, inline, designated initialisers and declarations anywhere
- [[C11]]: Added _Static_assert, _Atomic, anonymous structs/unions, threads and _Generic
- [[C17]]: A bug-fix revision of C11 with no new features
- [[C23]]: Added true/false/bool as keywords, nullptr, binary literals, typeof and attributes
- [[Translation Unit]]: One .c file after the preprocessor has pulled in its headers: what the compiler compiles in one go
- [[Statement]]: One instruction in C, usually ending in a semicolon
- [[Expression]]: Anything that produces a value: a + b, f(x), x = 3
- [[Side Effect]]: Something an expression changes beyond producing its value, like assigning a variable or writing a register
- [[Sequence Point]]: A point where all earlier side effects are complete, e.g
- [[Comment (C)]]: Text ignored by the compiler: /* 
- [[Identifier]]: A name for a variable, function or type: letters, digits and _, not starting with a digit
- [[Reserved Identifiers]]: Names starting with _ and a capital letter or two underscores belong to the implementation
- [[Keyword (C)]]: A word reserved by the language: int, if, while, static, volatile and so on

## Types
- [[Data Type]]: What kind of value a variable holds and how much memory it takes
- [[Integer Types]]: char, short, int, long, long long, signed and unsigned
- [[Type Sizes on ARM]]: On ARM Cortex-M: char 1, short 2, int 4, long 4, long long 8, pointer 4 bytes
- [[Fixed-Width Integer Types]]: uint8_t, int16_t, uint32_t and friends from stdint.h: exact sizes on every platform
- [[Plain char Signedness]]: Whether plain char is signed is up to the compiler: unsigned on ARM GCC, signed on x86
- [[bool (C)]]: A true/false type from stdbool.h (a keyword in C23)
- [[Floating-Point Types]]: float, double and long double
- [[void]]: "No type": a function that returns nothing, takes nothing, or a generic pointer (void *)
- [[size_t]]: The unsigned type of sizes and array indexes, returned by sizeof
- [[ptrdiff_t]]: The signed type of the difference between two pointers
- [[Enumeration]]: A set of named integer constants
- [[typedef]]: Gives an existing type a new name, e.g
- [[Type Qualifier]]: const, volatile, restrict and _Atomic: modifiers that change how a variable may be accessed
- [[Literal]]: A value written directly in code: 42, 0x2A, 3.0f, 'A', "text"
- [[Integer Literal Suffixes]]: U for unsigned, L for long, UL, LL: 10U, 1UL
- [[Hex Literal]]: A number written in hex: 0x2A
- [[Binary Literal]]: 0b101010: a GCC extension, standard in C23
- [[Octal Literal Trap]]: A leading 0 makes a literal octal: 010 is 8, not 10
- [[Character Literal]]: A single character in quotes: 'A' is the int 65
- [[String Literal]]: Text in double quotes: a read-only char array ending in '\0', usually stored in flash
- [[Escape Sequence]]: Backslash codes in literals: \n, \r, \t, \0, \\, \x41

## Operators
- [[Operator]]: A symbol that computes a value from operands
- [[Operator Precedence]]: The order operators bind in
- [[Associativity]]: Which side groups first when operators have equal precedence
- [[Arithmetic Operators]]: + - * / % (modulo)
- [[Integer Division]]: Integer / truncates toward zero: 7 / 2 is 3
- [[Modulo Operator]]: % gives the remainder of integer division
- [[Increment and Decrement]]: ++ and --
- [[Relational Operators]]: == != < > <= >=
- [[Equality vs Assignment]]: if (x = 5) assigns and is always true; if (x == 5) compares
- [[Logical Operators]]: && (AND),
- [[Short-Circuit Evaluation]]: && stops at the first false operand and
- [[Bitwise Operators]]: AND, OR, XOR, NOT, left and right shift, working on each bit
- [[Bitwise AND]]: Each result bit is 1 only if both bits are 1
- [[Bitwise OR]]: Each result bit is 1 if either bit is 1
- [[Bitwise XOR]]: Each result bit is 1 if the bits differ
- [[Bitwise NOT]]: ~ flips every bit
- [[Shift Operators]]: x left-shifted or right-shifted by n bits
- [[Assignment Operators]]: = and the compound forms += -= *= /= %= AND= OR= XOR= and shift-assign
- [[Conditional Operator]]: cond ? a : b picks a value
- [[Comma Operator]]: Evaluates two expressions and yields the second
- [[sizeof]]: Compile-time size in bytes of a type or object
- [[Address-of Operator]]: & gives a variable's address
- [[Dereference]]: * follows a pointer to the value it points at
- [[Member Access]]: s.member on a struct, p->member through a pointer to a struct
- [[Cast]]: (type)value converts a value to another type explicitly
- [[Implicit Conversion]]: Conversions the compiler does automatically, like int to unsigned in mixed comparisons
- [[Integer Promotion]]: Types smaller than int are converted to int before arithmetic, so uint8_t + uint8_t is computed as int
- [[Usual Arithmetic Conversions]]: The rules that convert both operands to a common type, e.g
- [[Signed-Unsigned Comparison]]: -1 < 1u is false: -1 converts to a huge unsigned value

## Control flow
- [[Control Flow]]: The order statements run in: sequence, branches and loops
- [[If Statement]]: Runs code only when a condition is true, with an optional else
- [[Switch Statement]]: Jumps to the case matching a value
- [[Fallthrough]]: Running on into the next switch case because there is no break
- [[Loop]]: Code that repeats: for, while and do-while
- [[For Loop]]: for (init; condition; step): the usual counted loop
- [[While Loop]]: Repeats while a condition is true, checking it first
- [[Do-While Loop]]: Runs the body once, then repeats while the condition is true
- [[Infinite Loop]]: A loop that never ends, like while (1)
- [[Break and Continue]]: break leaves a loop or switch; continue skips to the next iteration
- [[goto]]: Jumps to a label
- [[Return Statement]]: Ends a function, optionally giving back a value

## Functions
- [[Function]]: A named block of code taking parameters and optionally returning a value
- [[Function Prototype]]: A declaration of a function's name, return type and parameters, usually in a header
- [[Function Definition]]: The function's body: the code that actually runs
- [[Parameter and Argument]]: A parameter is the variable in the definition; an argument is the value passed in a call
- [[Pass by Value]]: C copies arguments into parameters, so a function can't change the caller's variable unless given a pointer
- [[Pass by Pointer]]: Passing an address so the function can change the caller's variable or avoid copying a big struct
- [[Empty Parameter List]]: In C before C23, f() means unspecified arguments; f(void) means none
- [[Recursion]]: A function calling itself
- [[Variadic Function]]: A function with a variable number of arguments, like printf, using stdarg.h
- [[inline]]: A hint that a function's body may be inserted at each call
- [[main Function]]: Where a C program starts
- [[Callback]]: A function passed by pointer and called later when an event happens
- [[Pure Function]]: A function with no side effects whose result depends only on its arguments

## Related
- [[Firmware - Map]]
