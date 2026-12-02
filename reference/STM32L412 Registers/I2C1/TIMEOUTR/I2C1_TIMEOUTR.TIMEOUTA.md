---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 783c445000fc
---
# I2C1_TIMEOUTR.TIMEOUTA

**Bus timeout A**

| | |
|---|---|
| Register | [[I2C1_TIMEOUTR]] |
| Bits | `[11:0]` (12 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_TIMEOUTR_TIMEOUTA`, `I2C_TIMEOUTR_TIMEOUTA_Msk`, `I2C_TIMEOUTR_TIMEOUTA_Pos` |

## In C
```c
uint32_t v = (I2C1->TIMEOUTR & I2C_TIMEOUTR_TIMEOUTA_Msk) >> I2C_TIMEOUTR_TIMEOUTA_Pos;  // read
I2C1->TIMEOUTR = (I2C1->TIMEOUTR & ~I2C_TIMEOUTR_TIMEOUTA_Msk) | (new_value << I2C_TIMEOUTR_TIMEOUTA_Pos);  // write
```

## Driver functions that use it
[[LL_I2C_GetSMBusTimeoutA]], [[LL_I2C_SetSMBusTimeoutA]]

## Related
- [[I2C1_TIMEOUTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
