---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: a346e4549357
---
# I2C1_PECR.PEC

**Packet error checking register**

| | |
|---|---|
| Register | [[I2C1_PECR]] |
| Bits | `[7:0]` (8 bits) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_PECR_PEC`, `I2C_PECR_PEC_Msk`, `I2C_PECR_PEC_Pos` |

## In C
```c
uint32_t v = (I2C1->PECR & I2C_PECR_PEC_Msk) >> I2C_PECR_PEC_Pos;  // read
I2C1->PECR = (I2C1->PECR & ~I2C_PECR_PEC_Msk) | (new_value << I2C_PECR_PEC_Pos);  // write
```

## Driver functions that use it
[[LL_I2C_GetSMBusPEC]]

## Related
- [[I2C1_PECR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
