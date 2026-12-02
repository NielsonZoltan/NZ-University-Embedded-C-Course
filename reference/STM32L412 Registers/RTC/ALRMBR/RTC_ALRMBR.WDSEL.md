---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 4ddcc0e2678f
---
# RTC_ALRMBR.WDSEL

**Week day selection**

| | |
|---|---|
| Register | [[RTC_ALRMBR]] |
| Bits | `[30]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMBR_WDSEL`, `RTC_ALRMBR_WDSEL_Msk`, `RTC_ALRMBR_WDSEL_Pos` |

## In C
```c
RTC->ALRMBR |= RTC_ALRMBR_WDSEL;    // set
RTC->ALRMBR &= ~RTC_ALRMBR_WDSEL;   // clear
if (RTC->ALRMBR & RTC_ALRMBR_WDSEL) { }  // test
```

## Related
- [[RTC_ALRMBR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
