---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: ba24fb808b75
---
# TSC_ISR.MCEF

**Max count error flag**

| | |
|---|---|
| Register | [[TSC_ISR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_ISR_MCEF`, `TSC_ISR_MCEF_Msk`, `TSC_ISR_MCEF_Pos` |

## In C
```c
TSC->ISR |= TSC_ISR_MCEF;    // set
TSC->ISR &= ~TSC_ISR_MCEF;   // clear
if (TSC->ISR & TSC_ISR_MCEF) { }  // test
```

## Related
- [[TSC_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
