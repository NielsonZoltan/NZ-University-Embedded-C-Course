---
tags: [reference, function, cmsis]
status: stub
gen: 649af13d6e0a
---
# __REVSH

**Reverse byte order (16 bit)**

```c
int16_t __REVSH(int16_t value);
```

Reverses the byte order in a 16-bit value and returns the signed 16-bit result. For example, 0x0080 becomes 0x8000.

## Parameters
- `value`: Value to reverse \return Reversed value

## Returns
Reversed value

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
