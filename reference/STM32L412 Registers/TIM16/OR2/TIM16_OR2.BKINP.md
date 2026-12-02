---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 406fba2c93aa
---
# TIM16_OR2.BKINP

**BRK BKIN input polarity**

| | |
|---|---|
| Register | [[TIM16_OR2]] |
| Bits | `[9]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM16_OR2_BKINP`, `TIM16_OR2_BKINP_Msk`, `TIM16_OR2_BKINP_Pos` |

## In C
```c
TIM16->OR2 |= TIM16_OR2_BKINP;    // set
TIM16->OR2 &= ~TIM16_OR2_BKINP;   // clear
if (TIM16->OR2 & TIM16_OR2_BKINP) { }  // test
```

## Related
- [[TIM16_OR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
