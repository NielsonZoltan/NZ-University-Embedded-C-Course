---
tags: [reference, function, cmsis]
status: stub
gen: 50fa0a725d26
---
# __REV16

**Reverse byte order (16 bit)**

```c
uint32_t __REV16(uint32_t value);
```

Reverses the byte order within each halfword of a word. For example, 0x12345678 becomes 0x34127856.

## Parameters
- `value`: Value to reverse \return Reversed value

## Returns
Reversed value

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
