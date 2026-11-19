---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: c94f7a618748
---
# I2C1_TIMINGR.SCLDEL

**Data setup time**

| | |
|---|---|
| Register | [[I2C1_TIMINGR]] |
| Bits | `[23:20]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_TIMINGR_SCLDEL`, `I2C_TIMINGR_SCLDEL_Msk`, `I2C_TIMINGR_SCLDEL_Pos` |

## In C
```c
uint32_t v = (I2C1->TIMINGR & I2C_TIMINGR_SCLDEL_Msk) >> I2C_TIMINGR_SCLDEL_Pos;  // read
I2C1->TIMINGR = (I2C1->TIMINGR & ~I2C_TIMINGR_SCLDEL_Msk) | (new_value << I2C_TIMINGR_SCLDEL_Pos);  // write
```

## Driver functions that use it
[[LL_I2C_GetDataSetupTime]]

## Related
- [[I2C1_TIMINGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
