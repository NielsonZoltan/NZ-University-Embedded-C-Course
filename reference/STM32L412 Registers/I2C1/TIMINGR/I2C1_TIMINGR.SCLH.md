---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 8fbd76f91a1b
---
# I2C1_TIMINGR.SCLH

**SCL high period (master mode)**

| | |
|---|---|
| Register | [[I2C1_TIMINGR]] |
| Bits | `[15:8]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_TIMINGR_SCLH`, `I2C_TIMINGR_SCLH_Msk`, `I2C_TIMINGR_SCLH_Pos` |

## In C
```c
uint32_t v = (I2C1->TIMINGR & I2C_TIMINGR_SCLH_Msk) >> I2C_TIMINGR_SCLH_Pos;  // read
I2C1->TIMINGR = (I2C1->TIMINGR & ~I2C_TIMINGR_SCLH_Msk) | (new_value << I2C_TIMINGR_SCLH_Pos);  // write
```

## Driver functions that use it
[[LL_I2C_GetClockHighPeriod]]

## Related
- [[I2C1_TIMINGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
