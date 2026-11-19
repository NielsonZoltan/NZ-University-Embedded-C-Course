---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 418d01040946
---
# LL_I2C_ReceiveData8

**Read Receive Data register.**

```c
uint8_t LL_I2C_ReceiveData8(const I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
Value between Min_Data=0x00 and Max_Data=0xFF

## Registers it touches
- [[I2C1_RXDR.RXDATA]] (`RXDR` `RXDATA`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
