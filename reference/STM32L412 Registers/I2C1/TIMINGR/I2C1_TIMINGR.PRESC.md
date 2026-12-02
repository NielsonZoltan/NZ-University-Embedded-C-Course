---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 79faf27607aa
---
# I2C1_TIMINGR.PRESC

**Timing prescaler**

| | |
|---|---|
| Register | [[I2C1_TIMINGR]] |
| Bits | `[31:28]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_TIMINGR_PRESC`, `I2C_TIMINGR_PRESC_Msk`, `I2C_TIMINGR_PRESC_Pos` |

## In C
```c
uint32_t v = (I2C1->TIMINGR & I2C_TIMINGR_PRESC_Msk) >> I2C_TIMINGR_PRESC_Pos;  // read
I2C1->TIMINGR = (I2C1->TIMINGR & ~I2C_TIMINGR_PRESC_Msk) | (new_value << I2C_TIMINGR_PRESC_Pos);  // write
```

## Driver functions that use it
[[LL_I2C_GetTimingPrescaler]]

## Related
- [[I2C1_TIMINGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
