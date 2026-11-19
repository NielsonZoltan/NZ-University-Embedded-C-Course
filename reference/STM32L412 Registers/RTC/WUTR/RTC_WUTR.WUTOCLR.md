---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 2456c8068956
---
# RTC_WUTR.WUTOCLR

**Wakeup auto-reload output clear value**

| | |
|---|---|
| Register | [[RTC_WUTR]] |
| Bits | `[31:16]` (16 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_WUTR_WUTOCLR`, `RTC_WUTR_WUTOCLR_Msk`, `RTC_WUTR_WUTOCLR_Pos` |

## In C
```c
uint32_t v = (RTC->WUTR & RTC_WUTR_WUTOCLR_Msk) >> RTC_WUTR_WUTOCLR_Pos;  // read
RTC->WUTR = (RTC->WUTR & ~RTC_WUTR_WUTOCLR_Msk) | (new_value << RTC_WUTR_WUTOCLR_Pos);  // write
```

## Related
- [[RTC_WUTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
