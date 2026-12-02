---
tags: [reference, function, cmsis]
status: stub
gen: e31606323ff3
---
# __REV

**Reverse byte order (32 bit)**

```c
uint32_t __REV(uint32_t value);
```

Reverses the byte order in unsigned integer value. For example, 0x12345678 becomes 0x78563412.

## Parameters
- `value`: Value to reverse \return Reversed value

## Returns
Reversed value

## Related
- [[CMSIS-Core Functions Index]]

## My notes


## Sources
- CMSIS-Core (STMicroelectronics/cmsis_core, CMSIS 6), doxygen comments; `cmsis_gcc.h`
