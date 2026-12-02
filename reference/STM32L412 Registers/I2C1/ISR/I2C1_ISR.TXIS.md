---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: f4b926160f4a
---
# I2C1_ISR.TXIS

**Transmit interrupt status (transmitters)**

| | |
|---|---|
| Register | [[I2C1_ISR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_ISR_TXIS`, `I2C_ISR_TXIS_Msk`, `I2C_ISR_TXIS_Pos` |

## In C
```c
I2C1->ISR |= I2C_ISR_TXIS;    // set
I2C1->ISR &= ~I2C_ISR_TXIS;   // clear
if (I2C1->ISR & I2C_ISR_TXIS) { }  // test
```

## Driver functions that use it
[[LL_I2C_IsActiveFlag_TXIS]]

## Related
- [[I2C1_ISR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
