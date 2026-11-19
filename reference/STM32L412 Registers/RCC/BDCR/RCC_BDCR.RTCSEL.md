---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 8fa754532068
---
# RCC_BDCR.RTCSEL

**RTC clock source selection**

| | |
|---|---|
| Register | [[RCC_BDCR]] |
| Bits | `[9:8]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_BDCR_RTCSEL`, `RCC_BDCR_RTCSEL_Msk`, `RCC_BDCR_RTCSEL_Pos` |

## In C
```c
uint32_t v = (RCC->BDCR & RCC_BDCR_RTCSEL_Msk) >> RCC_BDCR_RTCSEL_Pos;  // read
RCC->BDCR = (RCC->BDCR & ~RCC_BDCR_RTCSEL_Msk) | (new_value << RCC_BDCR_RTCSEL_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_GetRTCClockSource]], [[LL_RCC_SetRTCClockSource]]

## Related
- [[RCC_BDCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
