---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: ed588137e87e
---
# I2C1_OAR2.OA2

**Interface address**

| | |
|---|---|
| Register | [[I2C1_OAR2]] |
| Bits | `[7:1]` (7 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_OAR2_OA2`, `I2C_OAR2_OA2_Msk`, `I2C_OAR2_OA2_Pos` |

## In C
```c
uint32_t v = (I2C1->OAR2 & I2C_OAR2_OA2_Msk) >> I2C_OAR2_OA2_Pos;  // read
I2C1->OAR2 = (I2C1->OAR2 & ~I2C_OAR2_OA2_Msk) | (new_value << I2C_OAR2_OA2_Pos);  // write
```

## Related
- [[I2C1_OAR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
