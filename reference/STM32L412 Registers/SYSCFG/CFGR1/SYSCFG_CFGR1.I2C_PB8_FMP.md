---
tags: [reference, bitfield, stm32l412, syscfg]
status: stub
gen: 2f2347726eae
---
# SYSCFG_CFGR1.I2C_PB8_FMP

**Fast-mode Plus (Fm+) driving capability activation on PB8**

| | |
|---|---|
| Register | [[SYSCFG_CFGR1]] |
| Bits | `[18]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SYSCFG_CFGR1_I2C_PB8_FMP`, `SYSCFG_CFGR1_I2C_PB8_FMP_Msk`, `SYSCFG_CFGR1_I2C_PB8_FMP_Pos` |

## In C
```c
SYSCFG->CFGR1 |= SYSCFG_CFGR1_I2C_PB8_FMP;    // set
SYSCFG->CFGR1 &= ~SYSCFG_CFGR1_I2C_PB8_FMP;   // clear
if (SYSCFG->CFGR1 & SYSCFG_CFGR1_I2C_PB8_FMP) { }  // test
```

## Related
- [[SYSCFG_CFGR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
