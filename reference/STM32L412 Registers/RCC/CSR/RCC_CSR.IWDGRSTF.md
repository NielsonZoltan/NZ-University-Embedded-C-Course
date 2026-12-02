---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 9b70de829555
---
# RCC_CSR.IWDGRSTF

**Independent window watchdog reset flag**

| | |
|---|---|
| Register | [[RCC_CSR]] |
| Bits | `[29]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CSR_IWDGRSTF`, `RCC_CSR_IWDGRSTF_Msk`, `RCC_CSR_IWDGRSTF_Pos` |

## In C
```c
RCC->CSR |= RCC_CSR_IWDGRSTF;    // set
RCC->CSR &= ~RCC_CSR_IWDGRSTF;   // clear
if (RCC->CSR & RCC_CSR_IWDGRSTF) { }  // test
```

## Driver functions that use it
[[LL_RCC_IsActiveFlag_IWDGRST]]

## Related
- [[RCC_CSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
