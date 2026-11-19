---
tags: [index, c-advanced]
status: index
gen: 53640bcdce70
---
# C Preprocessor UB and Style - Index

The preprocessor, the build-time side of C; undefined behaviour, where C bites; and the rules teams use to stay out of trouble.

## Preprocessor
- [[Preprocessor]]: The first build stage: handles #include, #define and #if before the compiler sees the code
- [[Header File]]: A .h file of declarations, macros and types shared between .c files
- [[Include Guard]]: #ifndef X_H / #define X_H / #endif around a header so including it twice is harmless
- [[pragma once]]: A non-standard but widely supported replacement for include guards
- [[Include Path]]: The folders the compiler searches for headers; added with -I
- [[Angle vs Quote Includes]]: Angle brackets for system and library headers, quotes for your own (searched in the current folder first)
- [[Macro]]: A #define: text substitution done by the preprocessor
- [[Object-Like Macro]]: #define NAME value: a named constant
- [[Function-Like Macro]]: #define F(x) ...: a macro with parameters
- [[Macro Parenthesisation]]: #define SQ(x) x*x makes SQ(1+2) = 5; write ((x)*(x))
- [[Macro Double Evaluation]]: A macro argument used twice is evaluated twice: SQ(i++) increments twice
- [[Macro vs Inline Function]]: static inline functions are type-checked and evaluate arguments once; prefer them to function-like macros
- [[Do-While(0) Macro]]: Wrapping a multi-statement macro in do { } while (0) makes it act like one statement
- [[Stringification]]: # in a macro turns an argument into a string literal
- [[Token Pasting]]: ## in a macro glues two tokens into one
- [[Predefined Macros]]: __FILE__, __LINE__, __func__, __DATE__ and compiler macros like __GNUC__ and __ARM_ARCH
- [[Conditional Compilation]]: #if, #ifdef, #elif, #else, #endif: including or leaving out code at build time
- [[Compile-Time Switch]]: A macro (often 0 or 1) that turns a feature on or off at build time
- [[Configuration Header]]: A config.h of compile-time switches and sizes included by every file
- [[error Directive]]: #error stops the build with a message, e.g
- [[pragma]]: #pragma: compiler-specific instructions, e.g
- [[static_assert]]: A compile-time check (C11) that fails the build if a condition is false
- [[Define vs Const]]: Use #define for sizes and compile-time switches; const variables when you want a type or to see the value in the debugger
- [[X-Macro]]: A technique listing data once in a macro and expanding it several ways, e.g

## Undefined behaviour
- [[Undefined Behaviour]]: Code the C standard gives no meaning to
- [[Implementation-Defined Behaviour]]: Behaviour the compiler must choose and document, like the size of int or right-shifting a negative number
- [[Unspecified Behaviour]]: Behaviour with several allowed outcomes and no need to document which, like the order function arguments are evaluated
- [[Signed Overflow]]: Overflowing a signed integer is undefined
- [[Out-of-Bounds Access]]: Reading or writing past an array's end: undefined behaviour and a common source of corruption
- [[Strict Aliasing Rule]]: Accessing an object through a pointer to an incompatible type is undefined, which lets the compiler optimise
- [[Shift Past Width]]: Shifting by the type's width or more, e.g
- [[Unsequenced Modification]]: Changing a variable twice without a sequence point between, e.g

## Compiler and code
- [[Compiler Optimisation]]: Transformations the compiler makes to speed up or shrink code
- [[Optimisation Level]]: -O0 none, -Og debug-friendly, -O1/-O2/-O3 increasing speed, -Os smallest
- [[Dead Code Elimination]]: The compiler removing code whose result is never used
- [[Inlining]]: Replacing a function call with the function's body
- [[Loop Unrolling]]: Repeating a loop body to reduce loop overhead
- [[Compiler Warning]]: A message about code that is legal but suspicious
- [[GCC Attributes]]: __attribute__((...)) annotations: packed, aligned, section, weak, noreturn, unused
- [[Inline Assembly]]: Assembly written inside C with asm()
- [[Intrinsic Function]]: A compiler-provided function that maps directly to a CPU instruction, like __WFI or __REV

## Style and standards
- [[Coding Standard]]: A team's rules for writing C safely and consistently
- [[MISRA C]]: Guidelines for safe C in critical systems, widely used in automotive and industrial firmware
- [[Barr Group Embedded C Coding Standard]]: A practical embedded C style guide focused on preventing bugs
- [[Naming Convention]]: Consistent naming, e.g
- [[Magic Number]]: An unexplained literal in code
- [[Const Correctness]]: Marking everything that shouldn't change as const, so the compiler catches mistakes
- [[Defensive Programming]]: Checking inputs and assumptions so faults are caught early
- [[Assertion]]: A check that stops the program when an assumption is false: assert(x)
- [[Code Review]]: Another person reading changes before they are merged
- [[Code Smell]]: A sign of poor design, like a 300-line function or deep nesting
- [[Refactoring]]: Restructuring code without changing what it does
- [[Self-Documenting Code]]: Code whose names and structure explain it, so comments explain why rather than what
- [[Doxygen]]: A tool and comment format that generates documentation from code

## Related
- [[Firmware - Map]]
