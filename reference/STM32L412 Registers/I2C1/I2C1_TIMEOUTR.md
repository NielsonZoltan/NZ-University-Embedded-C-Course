---
tags: [reference, register, stm32l412, i2c]
status: stub
gen: 6372fb439802
---
# I2C1_TIMEOUTR

**Status register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 I2C1|I2C1]] |
| Offset | `0x014` |
| Address | I2C1: `0x40005414`, I2C2: `0x40005814`, I2C3: `0x40005C14` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `I2C1->TIMEOUTR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31] | [[I2C1_TIMEOUTR.TEXTEN|TEXTEN]] | read-write | Extended clock timeout enable |
| [27:16] | [[I2C1_TIMEOUTR.TIMEOUTB|TIMEOUTB]] | read-write | Bus timeout B |
| [15] | [[I2C1_TIMEOUTR.TIMOUTEN|TIMOUTEN]] | read-write | Clock timeout enable |
| [12] | [[I2C1_TIMEOUTR.TIDLE|TIDLE]] | read-write | Idle clock timeout detection |
| [11:0] | [[I2C1_TIMEOUTR.TIMEOUTA|TIMEOUTA]] | read-write | Bus timeout A |

## Driver functions that use it
[[LL_I2C_ConfigSMBusTimeout]], [[LL_I2C_DisableSMBusTimeout]], [[LL_I2C_EnableSMBusTimeout]], [[LL_I2C_GetSMBusTimeoutA]], [[LL_I2C_GetSMBusTimeoutAMode]], [[LL_I2C_GetSMBusTimeoutB]], [[LL_I2C_IsEnabledSMBusTimeout]], [[LL_I2C_SetSMBusTimeoutA]], [[LL_I2C_SetSMBusTimeoutAMode]], [[LL_I2C_SetSMBusTimeoutB]]

## Related
- [[STM32L412 I2C1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
