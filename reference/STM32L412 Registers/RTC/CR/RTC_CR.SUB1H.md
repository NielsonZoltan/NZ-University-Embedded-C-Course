---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 76b0c8818bf9
---
# RTC_CR.SUB1H

**Subtract 1 hour (winter time change)**

| | |
|---|---|
| Register | [[RTC_CR]] |
| Bits | `[17]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CR_SUB1H`, `RTC_CR_SUB1H_Msk`, `RTC_CR_SUB1H_Pos` |

## In C
```c
RTC->CR |= RTC_CR_SUB1H;    // set
RTC->CR &= ~RTC_CR_SUB1H;   // clear
if (RTC->CR & RTC_CR_SUB1H) { }  // test
```

## Related
- [[RTC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
