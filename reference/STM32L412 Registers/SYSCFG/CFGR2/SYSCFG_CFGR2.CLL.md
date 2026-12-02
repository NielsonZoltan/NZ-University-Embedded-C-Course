---
tags: [reference, bitfield, stm32l412, syscfg]
status: stub
gen: 771b8b181ba0
---
# SYSCFG_CFGR2.CLL

**LOCKUP (Hardfault) output enable bit**

| | |
|---|---|
| Register | [[SYSCFG_CFGR2]] |
| Bits | `[0]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SYSCFG_CFGR2_CLL`, `SYSCFG_CFGR2_CLL_Msk`, `SYSCFG_CFGR2_CLL_Pos` |

## In C
```c
SYSCFG->CFGR2 |= SYSCFG_CFGR2_CLL;    // set
SYSCFG->CFGR2 &= ~SYSCFG_CFGR2_CLL;   // clear
if (SYSCFG->CFGR2 & SYSCFG_CFGR2_CLL) { }  // test
```

## Related
- [[SYSCFG_CFGR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
