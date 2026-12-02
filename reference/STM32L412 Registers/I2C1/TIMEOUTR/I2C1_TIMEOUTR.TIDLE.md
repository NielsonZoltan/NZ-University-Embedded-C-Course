---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: 165375f58086
---
# I2C1_TIMEOUTR.TIDLE

**Idle clock timeout detection**

| | |
|---|---|
| Register | [[I2C1_TIMEOUTR]] |
| Bits | `[12]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_TIMEOUTR_TIDLE`, `I2C_TIMEOUTR_TIDLE_Msk`, `I2C_TIMEOUTR_TIDLE_Pos` |

## In C
```c
I2C1->TIMEOUTR |= I2C_TIMEOUTR_TIDLE;    // set
I2C1->TIMEOUTR &= ~I2C_TIMEOUTR_TIDLE;   // clear
if (I2C1->TIMEOUTR & I2C_TIMEOUTR_TIDLE) { }  // test
```

## Driver functions that use it
[[LL_I2C_GetSMBusTimeoutAMode]], [[LL_I2C_SetSMBusTimeoutAMode]]

## Related
- [[I2C1_TIMEOUTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
