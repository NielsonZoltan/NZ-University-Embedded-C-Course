---
tags: [reference, gcc-option, optimisation]
status: stub
gen: 2a92efb61433
---
# gcc -fisolate-erroneous-paths-dereference

**Detect paths that trigger erroneous or undefined behavior due to dereferencing a null pointer. Isolate those paths from the main control flow and turn the statement with erroneous or undefined behavior into a trap.**

```
-fisolate-erroneous-paths-dereference
```

Turn it off with `-fno-isolate-erroneous-paths-dereference`.

## Related
- [[GCC Options - Optimisation]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
