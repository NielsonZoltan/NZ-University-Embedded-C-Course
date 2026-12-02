---
tags: [reference, bitfield, stm32l412, tsc]
status: stub
gen: e21b7cf74e6d
---
# TSC_CR.SSD

**Spread spectrum deviation**

| | |
|---|---|
| Register | [[TSC_CR]] |
| Bits | `[23:17]` (7 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TSC_CR_SSD`, `TSC_CR_SSD_Msk`, `TSC_CR_SSD_Pos` |

## In C
```c
uint32_t v = (TSC->CR & TSC_CR_SSD_Msk) >> TSC_CR_SSD_Pos;  // read
TSC->CR = (TSC->CR & ~TSC_CR_SSD_Msk) | (new_value << TSC_CR_SSD_Pos);  // write
```

## Related
- [[TSC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
