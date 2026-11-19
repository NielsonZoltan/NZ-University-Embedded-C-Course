---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: a513b760d139
---
# I2C1_ISR.TCR

**Transfer Complete Reload**

| | |
|---|---|
| Register | [[I2C1_ISR]] |
| Bits | `[7]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_ISR_TCR`, `I2C_ISR_TCR_Msk`, `I2C_ISR_TCR_Pos` |

## In C
```c
I2C1->ISR |= I2C_ISR_TCR;    // set
I2C1->ISR &= ~I2C_ISR_TCR;   // clear
if (I2C1->ISR & I2C_ISR_TCR) { }  // test
```

## Driver functions that use it
[[LL_I2C_IsActiveFlag_TCR]]

## Related
- [[I2C1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
