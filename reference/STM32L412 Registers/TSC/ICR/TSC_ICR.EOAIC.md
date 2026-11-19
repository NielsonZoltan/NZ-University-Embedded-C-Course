---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 89b706298cb4
---
# TSC_ICR.EOAIC

**End of acquisition interrupt clear**

| | |
|---|---|
| Register | [[TSC_ICR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_ICR_EOAIC`, `TSC_ICR_EOAIC_Msk`, `TSC_ICR_EOAIC_Pos` |

## In C
```c
TSC->ICR |= TSC_ICR_EOAIC;    // set
TSC->ICR &= ~TSC_ICR_EOAIC;   // clear
if (TSC->ICR & TSC_ICR_EOAIC) { }  // test
```

## Related
- [[TSC_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
