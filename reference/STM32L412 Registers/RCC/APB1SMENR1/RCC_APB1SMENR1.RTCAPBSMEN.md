---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 480e227e9edd
---
# RCC_APB1SMENR1.RTCAPBSMEN

**RTC APB clock enable during Sleep and Stop modes**

| | |
|---|---|
| Register | [[RCC_APB1SMENR1]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RCC_APB1SMENR1_RTCAPBSMEN`, `RCC_APB1SMENR1_RTCAPBSMEN_Msk`, `RCC_APB1SMENR1_RTCAPBSMEN_Pos` |

## In C
```c
RCC->APB1SMENR1 |= RCC_APB1SMENR1_RTCAPBSMEN;    // set
RCC->APB1SMENR1 &= ~RCC_APB1SMENR1_RTCAPBSMEN;   // clear
if (RCC->APB1SMENR1 & RCC_APB1SMENR1_RTCAPBSMEN) { }  // test
```

## Related
- [[RCC_APB1SMENR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
