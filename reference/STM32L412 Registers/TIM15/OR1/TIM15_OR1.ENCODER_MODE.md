---
tags: [reference, bitfield, stm32l412, tim]
status: stub
gen: 23916fecfff2
---
# TIM15_OR1.ENCODER_MODE

**Encoder mode**

| | |
|---|---|
| Register | [[TIM15_OR1]] |
| Bits | `[2:1]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `TIM15_OR1_ENCODER_MODE`, `TIM15_OR1_ENCODER_MODE_Msk`, `TIM15_OR1_ENCODER_MODE_Pos` |

## In C
```c
uint32_t v = (TIM15->OR1 & TIM15_OR1_ENCODER_MODE_Msk) >> TIM15_OR1_ENCODER_MODE_Pos;  // read
TIM15->OR1 = (TIM15->OR1 & ~TIM15_OR1_ENCODER_MODE_Msk) | (new_value << TIM15_OR1_ENCODER_MODE_Pos);  // write
```

## Related
- [[TIM15_OR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
