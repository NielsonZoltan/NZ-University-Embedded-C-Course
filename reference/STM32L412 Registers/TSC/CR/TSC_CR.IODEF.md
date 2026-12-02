---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 3aa07572e1b3
---
# TSC_CR.IODEF

**I/O Default mode**

| | |
|---|---|
| Register | [[TSC_CR]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_CR_IODEF`, `TSC_CR_IODEF_Msk`, `TSC_CR_IODEF_Pos` |

## In C
```c
TSC->CR |= TSC_CR_IODEF;    // set
TSC->CR &= ~TSC_CR_IODEF;   // clear
if (TSC->CR & TSC_CR_IODEF) { }  // test
```

## Related
- [[TSC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
