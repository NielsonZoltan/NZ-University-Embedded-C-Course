---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 8b8f0f7b4756
---
# LL_I2C_SetMasterAddressingMode

**Configure the Master to operate in 7-bit or 10-bit addressing mode.**

```c
void LL_I2C_SetMasterAddressingMode(I2C_TypeDef *I2Cx, uint32_t AddressingMode);
```

## Parameters
- `I2Cx`: I2C Instance.
- `AddressingMode`: This parameter can be one of the following values: LL_I2C_ADDRESSING_MODE_7BIT LL_I2C_ADDRESSING_MODE_10BIT

## Returns
None

## Notes from ST
- Changing this bit is not allowed, when the START bit is set.

## Registers it touches
- [[I2C1_CR2.ADD10]] (`CR2` `ADD10`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
