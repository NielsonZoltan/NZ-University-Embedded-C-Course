---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: feccd34805da
---
# RTC_CR.REFCKON

**RTC_REFIN reference clock detection enable (50 or 60 Hz)**

| | |
|---|---|
| Register | [[RTC_CR]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CR_REFCKON`, `RTC_CR_REFCKON_Msk`, `RTC_CR_REFCKON_Pos` |

## In C
```c
RTC->CR |= RTC_CR_REFCKON;    // set
RTC->CR &= ~RTC_CR_REFCKON;   // clear
if (RTC->CR & RTC_CR_REFCKON) { }  // test
```

## Related
- [[RTC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
