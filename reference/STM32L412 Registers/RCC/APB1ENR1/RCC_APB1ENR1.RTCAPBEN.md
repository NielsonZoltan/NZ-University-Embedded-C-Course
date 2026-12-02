---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 7e86ad00f77a
---
# RCC_APB1ENR1.RTCAPBEN

**RTC APB clock enable**

| | |
|---|---|
| Register | [[RCC_APB1ENR1]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RCC_APB1ENR1_RTCAPBEN`, `RCC_APB1ENR1_RTCAPBEN_Msk`, `RCC_APB1ENR1_RTCAPBEN_Pos` |

## In C
```c
RCC->APB1ENR1 |= RCC_APB1ENR1_RTCAPBEN;    // set
RCC->APB1ENR1 &= ~RCC_APB1ENR1_RTCAPBEN;   // clear
if (RCC->APB1ENR1 & RCC_APB1ENR1_RTCAPBEN) { }  // test
```

## Related
- [[RCC_APB1ENR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
