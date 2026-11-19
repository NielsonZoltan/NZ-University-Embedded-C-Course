---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: c4ad9c962f82
---
# RTC_CR.ALRAE

**Alarm A enable**

| | |
|---|---|
| Register | [[RTC_CR]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CR_ALRAE`, `RTC_CR_ALRAE_Msk`, `RTC_CR_ALRAE_Pos` |

## In C
```c
RTC->CR |= RTC_CR_ALRAE;    // set
RTC->CR &= ~RTC_CR_ALRAE;   // clear
if (RTC->CR & RTC_CR_ALRAE) { }  // test
```

## Related
- [[RTC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
