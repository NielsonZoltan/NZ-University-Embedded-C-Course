---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 18859a3ab33d
---
# I2C1_ICR.ARLOCF

**Arbitration lost flag clear**

| | |
|---|---|
| Register | [[I2C1_ICR]] |
| Bits | `[9]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_ICR_ARLOCF`, `I2C_ICR_ARLOCF_Msk`, `I2C_ICR_ARLOCF_Pos` |

## In C
```c
I2C1->ICR |= I2C_ICR_ARLOCF;    // set
I2C1->ICR &= ~I2C_ICR_ARLOCF;   // clear
if (I2C1->ICR & I2C_ICR_ARLOCF) { }  // test
```

## Driver functions that use it
[[LL_I2C_ClearFlag_ARLO]]

## Related
- [[I2C1_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
