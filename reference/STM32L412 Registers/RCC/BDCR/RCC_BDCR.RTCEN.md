---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: d8ed1abc27f8
---
# RCC_BDCR.RTCEN

**RTC clock enable**

| | |
|---|---|
| Register | [[RCC_BDCR]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_BDCR_RTCEN`, `RCC_BDCR_RTCEN_Msk`, `RCC_BDCR_RTCEN_Pos` |

## In C
```c
RCC->BDCR |= RCC_BDCR_RTCEN;    // set
RCC->BDCR &= ~RCC_BDCR_RTCEN;   // clear
if (RCC->BDCR & RCC_BDCR_RTCEN) { }  // test
```

## Driver functions that use it
[[LL_RCC_DisableRTC]], [[LL_RCC_EnableRTC]], [[LL_RCC_IsEnabledRTC]]

## Related
- [[RCC_BDCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
