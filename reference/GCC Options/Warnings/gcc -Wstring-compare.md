---
tags: [reference, gcc-option, warnings]
status: stub
gen: f5e7a569c8ab
---
# gcc -Wstring-compare

**Warn about calls to strcmp and strncmp used in equality expressions that are necessarily true or false due to the length of one and size of the other argument.**

```
-Wstring-compare
```

Turn it off with `-Wno-string-compare`.

## Related
- [[GCC Options - Warnings]]
- [[GCC]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
