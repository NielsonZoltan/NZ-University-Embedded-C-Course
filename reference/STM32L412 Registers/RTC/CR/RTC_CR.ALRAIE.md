---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 8e65e82c06da
---
# RTC_CR.ALRAIE

**Alarm A interrupt enable**

| | |
|---|---|
| Register | [[RTC_CR]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CR_ALRAIE`, `RTC_CR_ALRAIE_Msk`, `RTC_CR_ALRAIE_Pos` |

## In C
```c
RTC->CR |= RTC_CR_ALRAIE;    // set
RTC->CR &= ~RTC_CR_ALRAIE;   // clear
if (RTC->CR & RTC_CR_ALRAIE) { }  // test
```

## Related
- [[RTC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
