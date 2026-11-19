---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 35b997f5cd62
---
# I2C1_ISR.ADDR

**Address matched (slave mode)**

| | |
|---|---|
| Register | [[I2C1_ISR]] |
| Bits | `[3]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_ISR_ADDR`, `I2C_ISR_ADDR_Msk`, `I2C_ISR_ADDR_Pos` |

## In C
```c
I2C1->ISR |= I2C_ISR_ADDR;    // set
I2C1->ISR &= ~I2C_ISR_ADDR;   // clear
if (I2C1->ISR & I2C_ISR_ADDR) { }  // test
```

## Driver functions that use it
[[LL_I2C_IsActiveFlag_ADDR]]

## Related
- [[I2C1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
