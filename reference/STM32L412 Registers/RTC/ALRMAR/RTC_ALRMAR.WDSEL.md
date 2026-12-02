---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 19aa611b6a7e
---
# RTC_ALRMAR.WDSEL

**Week day selection**

| | |
|---|---|
| Register | [[RTC_ALRMAR]] |
| Bits | `[30]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMAR_WDSEL`, `RTC_ALRMAR_WDSEL_Msk`, `RTC_ALRMAR_WDSEL_Pos` |

## In C
```c
RTC->ALRMAR |= RTC_ALRMAR_WDSEL;    // set
RTC->ALRMAR &= ~RTC_ALRMAR_WDSEL;   // clear
if (RTC->ALRMAR & RTC_ALRMAR_WDSEL) { }  // test
```

## Related
- [[RTC_ALRMAR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
