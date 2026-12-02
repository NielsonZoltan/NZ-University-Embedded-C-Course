---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 4e976600e9e2
---
# I2C1_ICR.TIMOUTCF

**Timeout detection flag clear**

| | |
|---|---|
| Register | [[I2C1_ICR]] |
| Bits | `[12]` (1 bit) |
| Access | write-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_ICR_TIMOUTCF`, `I2C_ICR_TIMOUTCF_Msk`, `I2C_ICR_TIMOUTCF_Pos` |

## In C
```c
I2C1->ICR |= I2C_ICR_TIMOUTCF;    // set
I2C1->ICR &= ~I2C_ICR_TIMOUTCF;   // clear
if (I2C1->ICR & I2C_ICR_TIMOUTCF) { }  // test
```

## Driver functions that use it
[[LL_I2C_ClearSMBusFlag_TIMEOUT]]

## Related
- [[I2C1_ICR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
