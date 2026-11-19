---
tags: [reference, bitfield, stm32l412, rtc]
status: stub
gen: 10803c55225f
---
# RTC_SHIFTR.SUBFS

**Subtract a fraction of a second**

| | |
|---|---|
| Register | [[RTC_SHIFTR]] |
| Bits | `[14:0]` (15 bits) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RTC_SHIFTR_SUBFS`, `RTC_SHIFTR_SUBFS_Msk`, `RTC_SHIFTR_SUBFS_Pos` |

## In C
```c
uint32_t v = (RTC->SHIFTR & RTC_SHIFTR_SUBFS_Msk) >> RTC_SHIFTR_SUBFS_Pos;  // read
RTC->SHIFTR = (RTC->SHIFTR & ~RTC_SHIFTR_SUBFS_Msk) | (new_value << RTC_SHIFTR_SUBFS_Pos);  // write
```

## Related
- [[RTC_SHIFTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
