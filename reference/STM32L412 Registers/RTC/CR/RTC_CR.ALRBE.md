---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: a88d35efd6a6
---
# RTC_CR.ALRBE

**Alarm B enable**

| | |
|---|---|
| Register | [[RTC_CR]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CR_ALRBE`, `RTC_CR_ALRBE_Msk`, `RTC_CR_ALRBE_Pos` |

## In C
```c
RTC->CR |= RTC_CR_ALRBE;    // set
RTC->CR &= ~RTC_CR_ALRBE;   // clear
if (RTC->CR & RTC_CR_ALRBE) { }  // test
```

## Related
- [[RTC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
