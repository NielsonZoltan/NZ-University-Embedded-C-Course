---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 467562f14964
---
# LL_I2C_EnableDMAReq_RX

**Enable DMA reception requests.**

```c
void LL_I2C_EnableDMAReq_RX(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Registers it touches
- [[I2C1_CR1.RXDMAEN]] (`CR1` `RXDMAEN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
