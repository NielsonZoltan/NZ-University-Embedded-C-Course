---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 494aefe58e3a
---
# RCC_CSR.WWDGRSTF

**Window watchdog reset flag**

| | |
|---|---|
| Register | [[RCC_CSR]] |
| Bits | `[30]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CSR_WWDGRSTF`, `RCC_CSR_WWDGRSTF_Msk`, `RCC_CSR_WWDGRSTF_Pos` |

## In C
```c
RCC->CSR |= RCC_CSR_WWDGRSTF;    // set
RCC->CSR &= ~RCC_CSR_WWDGRSTF;   // clear
if (RCC->CSR & RCC_CSR_WWDGRSTF) { }  // test
```

## Driver functions that use it
[[LL_RCC_IsActiveFlag_WWDGRST]]

## Related
- [[RCC_CSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
