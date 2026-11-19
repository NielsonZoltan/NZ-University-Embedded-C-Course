---
tags: [reference, bitfield, stm32l412, syscfg]
status: stub
gen: bfa362946b6d
---
# SYSCFG_CFGR1.BOOSTEN

**I/O analog switch voltage booster enable**

| | |
|---|---|
| Register | [[SYSCFG_CFGR1]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SYSCFG_CFGR1_BOOSTEN`, `SYSCFG_CFGR1_BOOSTEN_Msk`, `SYSCFG_CFGR1_BOOSTEN_Pos` |

## In C
```c
SYSCFG->CFGR1 |= SYSCFG_CFGR1_BOOSTEN;    // set
SYSCFG->CFGR1 &= ~SYSCFG_CFGR1_BOOSTEN;   // clear
if (SYSCFG->CFGR1 & SYSCFG_CFGR1_BOOSTEN) { }  // test
```

## Related
- [[SYSCFG_CFGR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
