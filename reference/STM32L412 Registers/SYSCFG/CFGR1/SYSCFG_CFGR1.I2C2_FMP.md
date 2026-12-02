---
tags: [reference, bitfield, stm32l412, syscfg]
status: stub
gen: 6b558b4e8c8a
---
# SYSCFG_CFGR1.I2C2_FMP

**I2C2 Fast-mode Plus driving capability activation**

| | |
|---|---|
| Register | [[SYSCFG_CFGR1]] |
| Bits | `[21]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SYSCFG_CFGR1_I2C2_FMP`, `SYSCFG_CFGR1_I2C2_FMP_Msk`, `SYSCFG_CFGR1_I2C2_FMP_Pos` |

## In C
```c
SYSCFG->CFGR1 |= SYSCFG_CFGR1_I2C2_FMP;    // set
SYSCFG->CFGR1 &= ~SYSCFG_CFGR1_I2C2_FMP;   // clear
if (SYSCFG->CFGR1 & SYSCFG_CFGR1_I2C2_FMP) { }  // test
```

## Related
- [[SYSCFG_CFGR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
