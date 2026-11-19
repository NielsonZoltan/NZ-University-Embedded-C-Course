---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: a87dffffc922
---
# TSC_CR.AM

**Acquisition mode**

| | |
|---|---|
| Register | [[TSC_CR]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_CR_AM`, `TSC_CR_AM_Msk`, `TSC_CR_AM_Pos` |

## In C
```c
TSC->CR |= TSC_CR_AM;    // set
TSC->CR &= ~TSC_CR_AM;   // clear
if (TSC->CR & TSC_CR_AM) { }  // test
```

## Related
- [[TSC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
