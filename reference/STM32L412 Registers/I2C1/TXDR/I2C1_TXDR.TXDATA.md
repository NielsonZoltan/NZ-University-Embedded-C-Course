---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: db3bbd4441a2
---
# I2C1_TXDR.TXDATA

**8-bit transmit data**

| | |
|---|---|
| Register | [[I2C1_TXDR]] |
| Bits | `[7:0]` (8 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_TXDR_TXDATA`, `I2C_TXDR_TXDATA_Msk`, `I2C_TXDR_TXDATA_Pos` |

## In C
```c
uint32_t v = (I2C1->TXDR & I2C_TXDR_TXDATA_Msk) >> I2C_TXDR_TXDATA_Pos;  // read
I2C1->TXDR = (I2C1->TXDR & ~I2C_TXDR_TXDATA_Msk) | (new_value << I2C_TXDR_TXDATA_Pos);  // write
```

## Driver functions that use it
[[LL_I2C_TransmitData8]]

## Related
- [[I2C1_TXDR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
