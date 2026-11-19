---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 053fe95ff1de
---
# RTC_DR.YT

**Year tens in BCD format**

| | |
|---|---|
| Register | [[RTC_DR]] |
| Bits | `[23:20]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_DR_YT`, `RTC_DR_YT_Msk`, `RTC_DR_YT_Pos` |

## In C
```c
uint32_t v = (RTC->DR & RTC_DR_YT_Msk) >> RTC_DR_YT_Pos;  // read
RTC->DR = (RTC->DR & ~RTC_DR_YT_Msk) | (new_value << RTC_DR_YT_Pos);  // write
```

## Related
- [[RTC_DR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
