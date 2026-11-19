---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 271ad718a5ab
---
# RCC_CFGR.MCOSEL

**Microcontroller clock output**

| | |
|---|---|
| Register | [[RCC_CFGR]] |
| Bits | `[26:24]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CFGR_MCOSEL`, `RCC_CFGR_MCOSEL_Msk`, `RCC_CFGR_MCOSEL_Pos` |

## In C
```c
uint32_t v = (RCC->CFGR & RCC_CFGR_MCOSEL_Msk) >> RCC_CFGR_MCOSEL_Pos;  // read
RCC->CFGR = (RCC->CFGR & ~RCC_CFGR_MCOSEL_Msk) | (new_value << RCC_CFGR_MCOSEL_Pos);  // write
```

## Related
- [[RCC_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
