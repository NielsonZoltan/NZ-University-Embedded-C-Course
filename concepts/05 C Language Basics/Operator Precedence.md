---
tags: [concept, c, group-operators]
status: seed
---
# Operator Precedence

## The idea
The order operators bind in. Traps: bitwise AND/OR are below ==, and shifts are below + and -.

The parts of the table that bite in embedded code (higher binds tighter):

1. `()` `[]` `->` `.` postfix `++`
2. unary `!` `~` `*` `&` `(cast)` `sizeof`
3. `*` `/` `%`
4. `+` `-`
5. `<<` `>>`
6. `<` `<=` `>` `>=`
7. `==` `!=`
8. `&`
9. `^`
10. `|`
11. `&&`
12. `||`
13. `?:`
14. `=` `|=` `&=` ...

The classic bugs:

```c
if (reg & MASK == MASK)      // means reg & (MASK == MASK), i.e. reg & 1
if ((reg & MASK) == MASK)    // what you meant

x = 1 << n + 1;              // means 1 << (n + 1)
x = a & 0x0F + 1;            // means a & 0x10
*p++                         // means *(p++): moves the pointer, not the value
```

## Why it matters
Bitwise operators sit below comparison for historical reasons, and register code is full of
`&`, `|` and `==` together. The code compiles, the warning may be the only clue, and the bug only
shows when a different bit happens to be set.

## In our designs
- Rule for this course: **put brackets around every bitwise sub-expression**. Nobody reviewing
  your code should need the table.
- Build with `-Wall -Wextra` (Module 2); GCC's `-Wparentheses` flags many of these.
- Macros like `#define LED_MASK 1u << 3` are a precedence trap too: wrap the body in brackets
  (see [[Macro]]).

## Related
- [[Operator]]
- [[Associativity]]
- [[C Language Basics - Index]]

## Check yourself
- What does `flags & 0x04 != 0` evaluate to when `flags = 0x04`?
- Is `*p++` the same as `(*p)++`? What does each do?
- Where do the brackets go in `a << 2 + b` if you wanted the shift first?

## My notes


## Sources
- Precedence follows from the grammar in ISO/IEC 9899:2011 (C11) 6.5 (expressions); the table form is a summary, general practice.
- `-Wparentheses`: see [[GCC Options - Warnings]].
