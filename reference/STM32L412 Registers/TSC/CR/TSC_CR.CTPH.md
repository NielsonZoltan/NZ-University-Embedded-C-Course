---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: f26e00b1f76e
---
# TSC_CR.CTPH

**Charge transfer pulse high**

| | |
|---|---|
| Register | [[TSC_CR]] |
| Bits | `[31:28]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_CR_CTPH`, `TSC_CR_CTPH_Msk`, `TSC_CR_CTPH_Pos` |

## In C
```c
uint32_t v = (TSC->CR & TSC_CR_CTPH_Msk) >> TSC_CR_CTPH_Pos;  // read
TSC->CR = (TSC->CR & ~TSC_CR_CTPH_Msk) | (new_value << TSC_CR_CTPH_Pos);  // write
```

## Related
- [[TSC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
