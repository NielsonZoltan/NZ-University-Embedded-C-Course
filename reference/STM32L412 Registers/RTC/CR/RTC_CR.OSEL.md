---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: a7df7db4910e
---
# RTC_CR.OSEL

**Output selection**

| | |
|---|---|
| Register | [[RTC_CR]] |
| Bits | `[22:21]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_CR_OSEL`, `RTC_CR_OSEL_Msk`, `RTC_CR_OSEL_Pos` |

## In C
```c
uint32_t v = (RTC->CR & RTC_CR_OSEL_Msk) >> RTC_CR_OSEL_Pos;  // read
RTC->CR = (RTC->CR & ~RTC_CR_OSEL_Msk) | (new_value << RTC_CR_OSEL_Pos);  // write
```

## Related
- [[RTC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
