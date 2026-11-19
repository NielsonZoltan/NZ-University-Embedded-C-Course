---
tags: [reference, bitfield, stm32l412, syscfg]
status: stub
gen: 0a5e0efdabda
---
# SYSCFG_CFGR2.SPF

**SRAM2 parity error flag**

| | |
|---|---|
| Register | [[SYSCFG_CFGR2]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SYSCFG_CFGR2_SPF`, `SYSCFG_CFGR2_SPF_Msk`, `SYSCFG_CFGR2_SPF_Pos` |

## In C
```c
SYSCFG->CFGR2 |= SYSCFG_CFGR2_SPF;    // set
SYSCFG->CFGR2 &= ~SYSCFG_CFGR2_SPF;   // clear
if (SYSCFG->CFGR2 & SYSCFG_CFGR2_SPF) { }  // test
```

## Related
- [[SYSCFG_CFGR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
