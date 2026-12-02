---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: ca95e5817775
---
# RCC_BDCR.LSECSSD

**LSECSSD**

| | |
|---|---|
| Register | [[RCC_BDCR]] |
| Bits | `[6]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_BDCR_LSECSSD`, `RCC_BDCR_LSECSSD_Msk`, `RCC_BDCR_LSECSSD_Pos` |

## In C
```c
RCC->BDCR |= RCC_BDCR_LSECSSD;    // set
RCC->BDCR &= ~RCC_BDCR_LSECSSD;   // clear
if (RCC->BDCR & RCC_BDCR_LSECSSD) { }  // test
```

## Driver functions that use it
[[LL_RCC_LSE_IsCSSDetected]]

## Related
- [[RCC_BDCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
