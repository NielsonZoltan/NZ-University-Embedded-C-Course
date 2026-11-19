---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: deee4fdfea8b
---
# I2C1_CR2.PECBYTE

**Packet error checking byte**

| | |
|---|---|
| Register | [[I2C1_CR2]] |
| Bits | `[26]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR2_PECBYTE`, `I2C_CR2_PECBYTE_Msk`, `I2C_CR2_PECBYTE_Pos` |

## In C
```c
I2C1->CR2 |= I2C_CR2_PECBYTE;    // set
I2C1->CR2 &= ~I2C_CR2_PECBYTE;   // clear
if (I2C1->CR2 & I2C_CR2_PECBYTE) { }  // test
```

## Driver functions that use it
[[LL_I2C_EnableSMBusPECCompare]], [[LL_I2C_IsEnabledSMBusPECCompare]]

## Related
- [[I2C1_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
