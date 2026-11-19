---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 8a6b03c51e55
---
# RTC_WUTR.WUT

**Wakeup auto-reload value bits**

| | |
|---|---|
| Register | [[RTC_WUTR]] |
| Bits | `[15:0]` (16 bits) |
| Access | read-write |
| Reset value | `65535` (`0xFFFF`) |
| CMSIS macros | `RTC_WUTR_WUT`, `RTC_WUTR_WUT_Msk`, `RTC_WUTR_WUT_Pos` |

## In C
```c
uint32_t v = (RTC->WUTR & RTC_WUTR_WUT_Msk) >> RTC_WUTR_WUT_Pos;  // read
RTC->WUTR = (RTC->WUTR & ~RTC_WUTR_WUT_Msk) | (new_value << RTC_WUTR_WUT_Pos);  // write
```

## Related
- [[RTC_WUTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
