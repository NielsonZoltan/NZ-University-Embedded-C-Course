---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 9a957737f756
---
# I2C1_TIMEOUTR.TIMEOUTB

**Bus timeout B**

| | |
|---|---|
| Register | [[I2C1_TIMEOUTR]] |
| Bits | `[27:16]` (12 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_TIMEOUTR_TIMEOUTB`, `I2C_TIMEOUTR_TIMEOUTB_Msk`, `I2C_TIMEOUTR_TIMEOUTB_Pos` |

## In C
```c
uint32_t v = (I2C1->TIMEOUTR & I2C_TIMEOUTR_TIMEOUTB_Msk) >> I2C_TIMEOUTR_TIMEOUTB_Pos;  // read
I2C1->TIMEOUTR = (I2C1->TIMEOUTR & ~I2C_TIMEOUTR_TIMEOUTB_Msk) | (new_value << I2C_TIMEOUTR_TIMEOUTB_Pos);  // write
```

## Driver functions that use it
[[LL_I2C_ConfigSMBusTimeout]], [[LL_I2C_GetSMBusTimeoutB]], [[LL_I2C_SetSMBusTimeoutB]]

## Related
- [[I2C1_TIMEOUTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
