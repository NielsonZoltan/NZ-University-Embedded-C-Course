---
tags: [reference, bitfield, stm32l412, syscfg]
status: stub
gen: 8e99108b1114
---
# SYSCFG_CFGR2.ECCL

**ECC Lock**

| | |
|---|---|
| Register | [[SYSCFG_CFGR2]] |
| Bits | `[3]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SYSCFG_CFGR2_ECCL`, `SYSCFG_CFGR2_ECCL_Msk`, `SYSCFG_CFGR2_ECCL_Pos` |

## In C
```c
SYSCFG->CFGR2 |= SYSCFG_CFGR2_ECCL;    // set
SYSCFG->CFGR2 &= ~SYSCFG_CFGR2_ECCL;   // clear
if (SYSCFG->CFGR2 & SYSCFG_CFGR2_ECCL) { }  // test
```

## Related
- [[SYSCFG_CFGR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
