---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: d8ecfb50a066
---
# I2C1_ISR.BERR

**Bus error**

| | |
|---|---|
| Register | [[I2C1_ISR]] |
| Bits | `[8]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_ISR_BERR`, `I2C_ISR_BERR_Msk`, `I2C_ISR_BERR_Pos` |

## In C
```c
I2C1->ISR |= I2C_ISR_BERR;    // set
I2C1->ISR &= ~I2C_ISR_BERR;   // clear
if (I2C1->ISR & I2C_ISR_BERR) { }  // test
```

## Driver functions that use it
[[LL_I2C_IsActiveFlag_BERR]]

## Related
- [[I2C1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
