---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 06587a35fede
---
# LL_I2C_SetOwnAddress1

**Set the Own Address1.**

```c
void LL_I2C_SetOwnAddress1(I2C_TypeDef *I2Cx, uint32_t OwnAddress1, uint32_t OwnAddrSize);
```

## Parameters
- `I2Cx`: I2C Instance.
- `OwnAddress1`: This parameter must be a value between Min_Data=0 and Max_Data=0x3FF.
- `OwnAddrSize`: This parameter can be one of the following values: LL_I2C_OWNADDRESS1_7BIT LL_I2C_OWNADDRESS1_10BIT

## Returns
None

## Registers it touches
- [[I2C1_OAR1.OA1MODE]] (`OAR1` `OA1MODE`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
