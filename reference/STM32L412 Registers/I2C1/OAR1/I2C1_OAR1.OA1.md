---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 332dfd0592d2
---
# I2C1_OAR1.OA1

**Interface address**

| | |
|---|---|
| Register | [[I2C1_OAR1]] |
| Bits | `[9:0]` (10 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_OAR1_OA1`, `I2C_OAR1_OA1_Msk`, `I2C_OAR1_OA1_Pos` |

## In C
```c
uint32_t v = (I2C1->OAR1 & I2C_OAR1_OA1_Msk) >> I2C_OAR1_OA1_Pos;  // read
I2C1->OAR1 = (I2C1->OAR1 & ~I2C_OAR1_OA1_Msk) | (new_value << I2C_OAR1_OA1_Pos);  // write
```

## Related
- [[I2C1_OAR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
