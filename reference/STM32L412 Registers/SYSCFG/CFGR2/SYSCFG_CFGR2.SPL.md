---
tags: [reference, bitfield, stm32l412, syscfg]
status: stub
gen: 2d3aa42e8a19
---
# SYSCFG_CFGR2.SPL

**SRAM2 parity lock bit**

| | |
|---|---|
| Register | [[SYSCFG_CFGR2]] |
| Bits | `[1]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SYSCFG_CFGR2_SPL`, `SYSCFG_CFGR2_SPL_Msk`, `SYSCFG_CFGR2_SPL_Pos` |

## In C
```c
SYSCFG->CFGR2 |= SYSCFG_CFGR2_SPL;    // set
SYSCFG->CFGR2 &= ~SYSCFG_CFGR2_SPL;   // clear
if (SYSCFG->CFGR2 & SYSCFG_CFGR2_SPL) { }  // test
```

## Related
- [[SYSCFG_CFGR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
