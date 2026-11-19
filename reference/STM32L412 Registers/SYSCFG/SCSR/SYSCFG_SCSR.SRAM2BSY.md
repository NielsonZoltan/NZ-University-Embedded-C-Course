---
tags: [reference, bitfield, stm32l412, syscfg]
status: stub
gen: 348efd539864
---
# SYSCFG_SCSR.SRAM2BSY

**SRAM2 busy by erase operation**

| | |
|---|---|
| Register | [[SYSCFG_SCSR]] |
| Bits | `[1]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SYSCFG_SCSR_SRAM2BSY`, `SYSCFG_SCSR_SRAM2BSY_Msk`, `SYSCFG_SCSR_SRAM2BSY_Pos` |

## In C
```c
SYSCFG->SCSR |= SYSCFG_SCSR_SRAM2BSY;    // set
SYSCFG->SCSR &= ~SYSCFG_SCSR_SRAM2BSY;   // clear
if (SYSCFG->SCSR & SYSCFG_SCSR_SRAM2BSY) { }  // test
```

## Related
- [[SYSCFG_SCSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
