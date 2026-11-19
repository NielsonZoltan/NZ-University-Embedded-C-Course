---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 451089db5938
---
# I2C1_CR2.RD_WRN

**Transfer direction (master mode)**

| | |
|---|---|
| Register | [[I2C1_CR2]] |
| Bits | `[10]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR2_RD_WRN`, `I2C_CR2_RD_WRN_Msk`, `I2C_CR2_RD_WRN_Pos` |

## In C
```c
I2C1->CR2 |= I2C_CR2_RD_WRN;    // set
I2C1->CR2 &= ~I2C_CR2_RD_WRN;   // clear
if (I2C1->CR2 & I2C_CR2_RD_WRN) { }  // test
```

## Driver functions that use it
[[LL_I2C_GetTransferRequest]], [[LL_I2C_SetTransferRequest]]

## Related
- [[I2C1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
