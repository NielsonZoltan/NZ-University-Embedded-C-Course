---
tags: [reference, bitfield, stm32l412, syscfg]
status: stub
gen: b5a35fff61c0
---
# SYSCFG_SKR.KEY

**SRAM2 write protection key for software erase**

| | |
|---|---|
| Register | [[SYSCFG_SKR]] |
| Bits | `[7:0]` (8 bits) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SYSCFG_SKR_KEY`, `SYSCFG_SKR_KEY_Msk`, `SYSCFG_SKR_KEY_Pos` |

## In C
```c
uint32_t v = (SYSCFG->SKR & SYSCFG_SKR_KEY_Msk) >> SYSCFG_SKR_KEY_Pos;  // read
SYSCFG->SKR = (SYSCFG->SKR & ~SYSCFG_SKR_KEY_Msk) | (new_value << SYSCFG_SKR_KEY_Pos);  // write
```

## Related
- [[SYSCFG_SKR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
