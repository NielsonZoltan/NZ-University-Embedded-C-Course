---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 41040bec18c2
---
# LL_I2C_TransmitData8

**Write in Transmit Data Register .**

```c
void LL_I2C_TransmitData8(I2C_TypeDef *I2Cx, uint8_t Data);
```

## Parameters
- `I2Cx`: I2C Instance.
- `Data`: Value between Min_Data=0x00 and Max_Data=0xFF

## Returns
None

## Registers it touches
- [[I2C1_TXDR.TXDATA]] (`TXDR` `TXDATA`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
