---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: fdbfda676c86
---
# TSC_CR.MCV

**Max count value**

| | |
|---|---|
| Register | [[TSC_CR]] |
| Bits | `[7:5]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_CR_MCV`, `TSC_CR_MCV_Msk`, `TSC_CR_MCV_Pos` |

## In C
```c
uint32_t v = (TSC->CR & TSC_CR_MCV_Msk) >> TSC_CR_MCV_Pos;  // read
TSC->CR = (TSC->CR & ~TSC_CR_MCV_Msk) | (new_value << TSC_CR_MCV_Pos);  // write
```

## Related
- [[TSC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
