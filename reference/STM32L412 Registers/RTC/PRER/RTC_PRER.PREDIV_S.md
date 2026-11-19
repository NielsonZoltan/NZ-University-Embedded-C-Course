---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 30f11e0a3719
---
# RTC_PRER.PREDIV_S

**Synchronous prescaler factor**

| | |
|---|---|
| Register | [[RTC_PRER]] |
| Bits | `[14:0]` (15 bits) |
| Access | read-write |
| Reset value | `255` (`0xFF`) |
| CMSIS macros | `RTC_PRER_PREDIV_S`, `RTC_PRER_PREDIV_S_Msk`, `RTC_PRER_PREDIV_S_Pos` |

## In C
```c
uint32_t v = (RTC->PRER & RTC_PRER_PREDIV_S_Msk) >> RTC_PRER_PREDIV_S_Pos;  // read
RTC->PRER = (RTC->PRER & ~RTC_PRER_PREDIV_S_Msk) | (new_value << RTC_PRER_PREDIV_S_Pos);  // write
```

## Related
- [[RTC_PRER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
