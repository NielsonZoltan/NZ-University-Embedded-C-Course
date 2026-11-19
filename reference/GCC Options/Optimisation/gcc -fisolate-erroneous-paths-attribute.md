---
tags: [reference, gcc-option, optimisation]
status: stub
gen: 0da30f351d43
---
# gcc -fisolate-erroneous-paths-attribute

**Detect paths that trigger erroneous or undefined behavior due to a null value being used in a way forbidden by a returns_nonnull or nonnull attribute. Isolate those paths from the main control flow and turn the statement with erroneous or undefined behavior into a trap.**

```
-fisolate-erroneous-paths-attribute
```

Turn it off with `-fno-isolate-erroneous-paths-attribute`.

## Related
- [[GCC Options - Optimisation]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
