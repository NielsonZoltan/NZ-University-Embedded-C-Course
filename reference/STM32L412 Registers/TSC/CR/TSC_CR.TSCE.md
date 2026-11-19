---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: 084d4fd531c5
---
# TSC_CR.TSCE

**Touch sensing controller enable**

| | |
|---|---|
| Register | [[TSC_CR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_CR_TSCE`, `TSC_CR_TSCE_Msk`, `TSC_CR_TSCE_Pos` |

## In C
```c
TSC->CR |= TSC_CR_TSCE;    // set
TSC->CR &= ~TSC_CR_TSCE;   // clear
if (TSC->CR & TSC_CR_TSCE) { }  // test
```

## Related
- [[TSC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
