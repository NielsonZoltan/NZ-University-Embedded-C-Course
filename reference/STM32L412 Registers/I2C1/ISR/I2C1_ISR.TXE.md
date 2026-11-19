---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 44648a11f7ec
---
# I2C1_ISR.TXE

**Transmit data register empty (transmitters)**

| | |
|---|---|
| Register | [[I2C1_ISR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `I2C_ISR_TXE`, `I2C_ISR_TXE_Msk`, `I2C_ISR_TXE_Pos` |

## In C
```c
I2C1->ISR |= I2C_ISR_TXE;    // set
I2C1->ISR &= ~I2C_ISR_TXE;   // clear
if (I2C1->ISR & I2C_ISR_TXE) { }  // test
```

## Driver functions that use it
[[LL_I2C_ClearFlag_TXE]], [[LL_I2C_IsActiveFlag_TXE]]

## Related
- [[I2C1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
