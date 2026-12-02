---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 73b14bc6ead2
---
# TSC_IER.EOAIE

**End of acquisition interrupt enable**

| | |
|---|---|
| Register | [[TSC_IER]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_IER_EOAIE`, `TSC_IER_EOAIE_Msk`, `TSC_IER_EOAIE_Pos` |

## In C
```c
TSC->IER |= TSC_IER_EOAIE;    // set
TSC->IER &= ~TSC_IER_EOAIE;   // clear
if (TSC->IER & TSC_IER_EOAIE) { }  // test
```

## Related
- [[TSC_IER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
