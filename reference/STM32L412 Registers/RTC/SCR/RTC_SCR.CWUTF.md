---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 3b01bd17c378
---
# RTC_SCR.CWUTF

**Clear wakeup timer flag**

| | |
|---|---|
| Register | [[RTC_SCR]] |
| Bits | `[2]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_SCR_CWUTF`, `RTC_SCR_CWUTF_Msk`, `RTC_SCR_CWUTF_Pos` |

## In C
```c
RTC->SCR |= RTC_SCR_CWUTF;    // set
RTC->SCR &= ~RTC_SCR_CWUTF;   // clear
if (RTC->SCR & RTC_SCR_CWUTF) { }  // test
```

## Related
- [[RTC_SCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
