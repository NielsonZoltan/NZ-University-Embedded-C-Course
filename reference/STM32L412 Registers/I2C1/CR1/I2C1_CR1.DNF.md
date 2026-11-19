---
tags: [reference, bitfield, stm32l412, i2c]
status: stub
gen: a8b31b43383c
---
# I2C1_CR1.DNF

**Digital noise filter**

| | |
|---|---|
| Register | [[I2C1_CR1]] |
| Bits | `[11:8]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `I2C_CR1_DNF`, `I2C_CR1_DNF_Msk`, `I2C_CR1_DNF_Pos` |

## In C
```c
uint32_t v = (I2C1->CR1 & I2C_CR1_DNF_Msk) >> I2C_CR1_DNF_Pos;  // read
I2C1->CR1 = (I2C1->CR1 & ~I2C_CR1_DNF_Msk) | (new_value << I2C_CR1_DNF_Pos);  // write
```

## Driver functions that use it
[[LL_I2C_ConfigFilters]], [[LL_I2C_GetDigitalFilter]], [[LL_I2C_SetDigitalFilter]]

## Related
- [[I2C1_CR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
