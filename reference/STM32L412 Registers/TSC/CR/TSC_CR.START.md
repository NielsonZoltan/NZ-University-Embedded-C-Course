---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 231152226943
---
# TSC_CR.START

**Start a new acquisition**

| | |
|---|---|
| Register | [[TSC_CR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_CR_START`, `TSC_CR_START_Msk`, `TSC_CR_START_Pos` |

## In C
```c
TSC->CR |= TSC_CR_START;    // set
TSC->CR &= ~TSC_CR_START;   // clear
if (TSC->CR & TSC_CR_START) { }  // test
```

## Related
- [[TSC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
