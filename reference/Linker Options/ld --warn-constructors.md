---
tags: [reference, ld-option]
status: stub
gen: e315974d9a60
---
# ld --warn-constructors

**Warn if global constructors/destructors are seen**

```
--warn-constructors, --error-execstack, --no-error-execstack, --warn-execstack-objects, --warn-execstack, --no-warn-execstack, --error-rwx-segments, --no-error-rwx-segments, --warn-rwx-segments, --no-warn-rwx-segments
```

Also written: `--error-execstack`, `--no-error-execstack`, `--warn-execstack-objects`, `--warn-execstack`, `--no-warn-execstack`, `--error-rwx-segments`, `--no-error-rwx-segments`, `--warn-rwx-segments`, `--no-warn-rwx-segments`

Through gcc, pass it as `-Wl,--warn-constructors`.

## Related
- [[Linker Options Index]]
- [[Linker]]

## My notes


## Sources
- `arm-none-eabi-ld --help` output (GNU Binutils, GNU Tools for STM32); GNU ld manual
