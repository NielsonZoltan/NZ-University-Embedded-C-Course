---
tags: [concept, c-advanced, group-preprocessor]
status: seed
---
# Macro

## The idea
A #define: text substitution done by the preprocessor.

Before the compiler sees your code, the preprocessor replaces every use of a macro name with its
body, as plain tokens. It knows nothing about types or scope.

```c
#define LED_PIN      3u                       // object-like macro
#define BIT(n)       (1u << (n))              // function-like macro
#define MIN(a, b)    ((a) < (b) ? (a) : (b))
```

The rules that keep macros safe:
1. **Bracket every parameter and the whole body.** `#define SQ(x) x*x` makes `SQ(1+2)` into
   `1+2*1+2` = 5.
2. **Don't pass expressions with side effects.** `MIN(i++, j)` evaluates `i++` twice.
3. **Multi-statement macros go in `do { ... } while (0)`** so they behave like one statement
   after an `if`.
4. Prefer a `static inline` function or an `enum`/`const` when you can: they have types and
   follow scope rules, and the debugger can see them.

## Why it matters
- Embedded code uses macros everywhere: pin numbers, register bit masks, configuration switches
  ([[Conditional Compilation]]).
- Macro bugs are hard to see because the code you read isn't the code that's compiled. To see the
  expanded version: `gcc -E file.c`.

## In our designs
- Module 1 exercise 4: `#define LED_PIN 3`.
- ST headers are mostly macros: `GPIOB` (a cast address), `GPIO_PIN_3`, `GPIO_MODER_MODE3_Msk`,
  `RCC_AHB2ENR_GPIOBEN`, and the helper `SET_BIT(REG, BIT)`.
- HAL's `__HAL_RCC_GPIOB_CLK_ENABLE()` is a `do { ... } while(0)` macro.

## Related
- [[Object-Like Macro]]
- [[Function-Like Macro]]
- [[C Preprocessor UB and Style - Index]]

## Check yourself
- What does `#define DOUBLE(x) x + x` give for `3 * DOUBLE(2)`? Fix it.
- Why does `MAX(read_adc(), 100)` read the ADC twice?
- Why wrap a two-line macro in `do { } while (0)` instead of `{ }`?

## My notes


## Sources
- Macro replacement: ISO/IEC 9899:2011 (C11) 6.10.3.
- `SET_BIT`, `__HAL_RCC_GPIOB_CLK_ENABLE`: ST `stm32l4xx.h` and `stm32l4xx_hal_rcc.h`.
- `-E` (stop after preprocessing): GCC manual, see [[Compilation Stages]].
