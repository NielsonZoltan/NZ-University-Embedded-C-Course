---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 289f73e397c6
---
# I2C1_ISR.ADDCODE

**Address match code (Slave mode)**

| | |
|---|---|
| Register | [[I2C1_ISR]] |
| Bits | `[23:17]` (7 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_ISR_ADDCODE`, `I2C_ISR_ADDCODE_Msk`, `I2C_ISR_ADDCODE_Pos` |

## In C
```c
uint32_t v = (I2C1->ISR & I2C_ISR_ADDCODE_Msk) >> I2C_ISR_ADDCODE_Pos;  // read
I2C1->ISR = (I2C1->ISR & ~I2C_ISR_ADDCODE_Msk) | (new_value << I2C_ISR_ADDCODE_Pos);  // write
```

## Driver functions that use it
[[LL_I2C_GetAddressMatchCode]]

## Related
- [[I2C1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
