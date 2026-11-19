---
tags: [reference, bitfield, stm32l412, wwdg]
status: stub
gen: edbff5a4b4e0
---
# WWDG_CR.WDGA

**Activation bit**

| | |
|---|---|
| Register | [[WWDG_CR]] |
| Bits | `[7]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `WWDG_CR_WDGA`, `WWDG_CR_WDGA_Msk`, `WWDG_CR_WDGA_Pos` |

## In C
```c
WWDG->CR |= WWDG_CR_WDGA;    // set
WWDG->CR &= ~WWDG_CR_WDGA;   // clear
if (WWDG->CR & WWDG_CR_WDGA) { }  // test
```

## Driver functions that use it
[[LL_WWDG_Enable]], [[LL_WWDG_IsEnabled]]

## Related
- [[WWDG_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
