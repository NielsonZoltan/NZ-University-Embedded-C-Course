---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 05ec0c8fc37f
---
# LL_I2C_DMA_GetRegAddr

**Get the data register address used for DMA transfer**

```c
uint32_t LL_I2C_DMA_GetRegAddr(const I2C_TypeDef *I2Cx, uint32_t Direction);
```

## Parameters
- `I2Cx`: I2C Instance
- `Direction`: This parameter can be one of the following values: LL_I2C_DMA_REG_DATA_TRANSMIT LL_I2C_DMA_REG_DATA_RECEIVE

## Returns
Address of data register

## Registers it touches
- [[I2C1_RXDR.RXDATA]] (`RXDR` `RXDATA`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
