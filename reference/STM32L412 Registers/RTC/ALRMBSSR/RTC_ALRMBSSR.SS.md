---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 9684a2df275c
---
# RTC_ALRMBSSR.SS

**Sub second value**

| | |
|---|---|
| Register | [[RTC_ALRMBSSR]] |
| Bits | `[14:0]` (15 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_ALRMBSSR_SS`, `RTC_ALRMBSSR_SS_Msk`, `RTC_ALRMBSSR_SS_Pos` |

## In C
```c
uint32_t v = (RTC->ALRMBSSR & RTC_ALRMBSSR_SS_Msk) >> RTC_ALRMBSSR_SS_Pos;  // read
RTC->ALRMBSSR = (RTC->ALRMBSSR & ~RTC_ALRMBSSR_SS_Msk) | (new_value << RTC_ALRMBSSR_SS_Pos);  // write
```

## Related
- [[RTC_ALRMBSSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
