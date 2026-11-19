---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: a2f76625858b
---
# I2C1_OAR2.OA2MSK

**Own Address 2 masks**

| | |
|---|---|
| Register | [[I2C1_OAR2]] |
| Bits | `[10:8]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_OAR2_OA2MSK`, `I2C_OAR2_OA2MSK_Msk`, `I2C_OAR2_OA2MSK_Pos` |

## In C
```c
uint32_t v = (I2C1->OAR2 & I2C_OAR2_OA2MSK_Msk) >> I2C_OAR2_OA2MSK_Pos;  // read
I2C1->OAR2 = (I2C1->OAR2 & ~I2C_OAR2_OA2MSK_Msk) | (new_value << I2C_OAR2_OA2MSK_Pos);  // write
```

## Driver functions that use it
[[LL_I2C_SetOwnAddress2]]

## Related
- [[I2C1_OAR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
