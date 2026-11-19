---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: e68b6433ae6b
---
# RTC_PRER.PREDIV_A

**Asynchronous prescaler factor**

| | |
|---|---|
| Register | [[RTC_PRER]] |
| Bits | `[22:16]` (7 bits) |
| Access | read-write |
| Reset value | `127` (`0x7F`) |
| CMSIS macros | `RTC_PRER_PREDIV_A`, `RTC_PRER_PREDIV_A_Msk`, `RTC_PRER_PREDIV_A_Pos` |

## In C
```c
uint32_t v = (RTC->PRER & RTC_PRER_PREDIV_A_Msk) >> RTC_PRER_PREDIV_A_Pos;  // read
RTC->PRER = (RTC->PRER & ~RTC_PRER_PREDIV_A_Msk) | (new_value << RTC_PRER_PREDIV_A_Pos);  // write
```

## Related
- [[RTC_PRER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
