---
tags: [concept, c, group-operators]
status: seed
---
# Integer Promotion

## The idea
Types smaller than int are converted to int before arithmetic, so uint8_t + uint8_t is computed as int.

C never does arithmetic in 8 or 16 bits. Before any operator runs, a `char`, `short`, `uint8_t`
or `uint16_t` (or a `_Bool` or bit-field) is promoted to `int` (if `int` can hold all its values,
which it can on the STM32 and your PC). Then the [[Usual Arithmetic Conversions]] bring both
sides to a common type.

Consequences:

```c
uint8_t a = 200, b = 100;
uint8_t sum8 = a + b;     // computed as int 300, then truncated on assignment: 44
int     sum  = a + b;     // 300, no overflow

uint8_t x = 0x0F;
if (~x == 0xF0) { }       // never true: ~x is int 0xFFFFFFF0
if ((uint8_t)~x == 0xF0) { }  // true

uint16_t u = 0xFFFF;
uint32_t r = u * u;       // int * int overflows: undefined behaviour!
uint32_t r2 = (uint32_t)u * u;  // fine
```

## Why it matters
- Results are "wrong" only after you store them back into a small type, which hides where the
  bug happened.
- The last example is nasty: two *unsigned* 16-bit values multiply as *signed* `int`, and the
  overflow is [[Undefined Behaviour]].
- `~` and `<<` on small types give you bits above the ones you expected.

## In our designs
- Module 2 exercise 4 items 1 and 7 are promotion results: `sum8=44 sum=300`, and the
  16-bit-product overflow in `adc_to_mv` (on a target where `int` is 16 bits, or when stored too
  early). The fix is "widen before you multiply": `(uint32_t)raw * 3300`.
- When building a 16-bit value from two bytes, `(hi << 8)` works because `hi` was promoted to
  `int`. On a 16-bit-`int` MCU it would not be safe for signed results.

## Related
- [[Usual Arithmetic Conversions]]
- [[C Language Basics - Index]]

## Check yourself
- `uint8_t a = 0xFF; a = a + 1;` What is `a`, and at what point did it wrap?
- Why is `~x == 0xF0` false for `uint8_t x = 0x0F`?
- Why can multiplying two `uint16_t` values be undefined behaviour on a 32-bit MCU?

## My notes


## Sources
- Integer promotions: ISO/IEC 9899:2011 (C11) 6.3.1.1 paragraph 2.
- Usual arithmetic conversions: C11 6.3.1.8.
- Signed overflow is undefined: C11 6.5 paragraph 5.
- Module 2 exercise 4: [02_c_in_depth/README.md](../../02_c_in_depth/README.md)
