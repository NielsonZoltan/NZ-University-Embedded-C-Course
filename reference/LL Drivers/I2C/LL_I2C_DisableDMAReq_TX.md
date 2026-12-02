---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 53901b2bac3a
---
# LL_I2C_DisableDMAReq_TX

**Disable DMA transmission requests.**

```c
void LL_I2C_DisableDMAReq_TX(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Registers it touches
- [[I2C1_CR1.TXDMAEN]] (`CR1` `TXDMAEN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
