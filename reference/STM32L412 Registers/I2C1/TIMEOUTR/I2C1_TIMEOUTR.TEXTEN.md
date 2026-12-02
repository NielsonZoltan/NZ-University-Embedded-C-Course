---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 014ddb9a4e48
---
# I2C1_TIMEOUTR.TEXTEN

**Extended clock timeout enable**

| | |
|---|---|
| Register | [[I2C1_TIMEOUTR]] |
| Bits | `[31]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_TIMEOUTR_TEXTEN`, `I2C_TIMEOUTR_TEXTEN_Msk`, `I2C_TIMEOUTR_TEXTEN_Pos` |

## In C
```c
I2C1->TIMEOUTR |= I2C_TIMEOUTR_TEXTEN;    // set
I2C1->TIMEOUTR &= ~I2C_TIMEOUTR_TEXTEN;   // clear
if (I2C1->TIMEOUTR & I2C_TIMEOUTR_TEXTEN) { }  // test
```

## Driver functions that use it
[[LL_I2C_DisableSMBusTimeout]], [[LL_I2C_EnableSMBusTimeout]], [[LL_I2C_IsEnabledSMBusTimeout]]

## Related
- [[I2C1_TIMEOUTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
