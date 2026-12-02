---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: f059f35fba32
---
# I2C1_CR1.RXDMAEN

**DMA reception requests enable**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[15]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_RXDMAEN`, `I2C_CR1_RXDMAEN_Msk`, `I2C_CR1_RXDMAEN_Pos` |

## In C
```c
I2C1->CR1 |= I2C_CR1_RXDMAEN;    // set
I2C1->CR1 &= ~I2C_CR1_RXDMAEN;   // clear
if (I2C1->CR1 & I2C_CR1_RXDMAEN) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableDMAReq_RX]], [[LL_I2C_EnableDMAReq_RX]], [[LL_I2C_IsEnabledDMAReq_RX]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
