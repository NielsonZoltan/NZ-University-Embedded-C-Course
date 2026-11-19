---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 4b93505bf831
---
# RTC_ALRMAR.MSK3

**Alarm B hours mask**

| | |
|---|---|
| Register | [[RTC_ALRMAR]] |
| Bits | `[23]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMAR_MSK3`, `RTC_ALRMAR_MSK3_Msk`, `RTC_ALRMAR_MSK3_Pos` |

## In C
```c
RTC->ALRMAR |= RTC_ALRMAR_MSK3;    // set
RTC->ALRMAR &= ~RTC_ALRMAR_MSK3;   // clear
if (RTC->ALRMAR & RTC_ALRMAR_MSK3) { }  // test
```

## Related
- [[RTC_ALRMAR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
