---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: d26e0e27cb29
---
# TIM2_OR2.ETRSEL

**ETR source selection**

| | |
|---|---|
| Register | [[TIM2_OR2]] |
| Bits | `[16:14]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM2_OR2_ETRSEL`, `TIM2_OR2_ETRSEL_Msk`, `TIM2_OR2_ETRSEL_Pos` |

## In C
```c
uint32_t v = (TIM2->OR2 & TIM2_OR2_ETRSEL_Msk) >> TIM2_OR2_ETRSEL_Pos;  // read
TIM2->OR2 = (TIM2->OR2 & ~TIM2_OR2_ETRSEL_Msk) | (new_value << TIM2_OR2_ETRSEL_Pos);  // write
```

## Related
- [[TIM2_OR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
