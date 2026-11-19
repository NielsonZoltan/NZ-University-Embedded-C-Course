---
tags: [reference, bitfield, stm32l412, syscfg]
status: stub
gen: c2f5c5207db7
---
# SYSCFG_CFGR1.FWDIS

**Firewall disable**

| | |
|---|---|
| Register | [[SYSCFG_CFGR1]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `SYSCFG_CFGR1_FWDIS`, `SYSCFG_CFGR1_FWDIS_Msk`, `SYSCFG_CFGR1_FWDIS_Pos` |

## In C
```c
SYSCFG->CFGR1 |= SYSCFG_CFGR1_FWDIS;    // set
SYSCFG->CFGR1 &= ~SYSCFG_CFGR1_FWDIS;   // clear
if (SYSCFG->CFGR1 & SYSCFG_CFGR1_FWDIS) { }  // test
```

## Related
- [[SYSCFG_CFGR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
