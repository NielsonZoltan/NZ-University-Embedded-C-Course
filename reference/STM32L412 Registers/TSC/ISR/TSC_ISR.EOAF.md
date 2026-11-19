---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 3f955e412586
---
# TSC_ISR.EOAF

**End of acquisition flag**

| | |
|---|---|
| Register | [[TSC_ISR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_ISR_EOAF`, `TSC_ISR_EOAF_Msk`, `TSC_ISR_EOAF_Pos` |

## In C
```c
TSC->ISR |= TSC_ISR_EOAF;    // set
TSC->ISR &= ~TSC_ISR_EOAF;   // clear
if (TSC->ISR & TSC_ISR_EOAF) { }  // test
```

## Related
- [[TSC_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
