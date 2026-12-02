---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 5ce27a16730d
---
# TSC_CR.SYNCPOL

**Synchronization pin polarity**

| | |
|---|---|
| Register | [[TSC_CR]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_CR_SYNCPOL`, `TSC_CR_SYNCPOL_Msk`, `TSC_CR_SYNCPOL_Pos` |

## In C
```c
TSC->CR |= TSC_CR_SYNCPOL;    // set
TSC->CR &= ~TSC_CR_SYNCPOL;   // clear
if (TSC->CR & TSC_CR_SYNCPOL) { }  // test
```

## Related
- [[TSC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
