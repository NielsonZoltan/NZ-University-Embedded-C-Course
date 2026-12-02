---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 0312d0578c62
---
# LL_I2C_SetTransferRequest

**Configure the transfer direction (master mode).**

```c
void LL_I2C_SetTransferRequest(I2C_TypeDef *I2Cx, uint32_t TransferRequest);
```

## Parameters
- `I2Cx`: I2C Instance.
- `TransferRequest`: This parameter can be one of the following values: LL_I2C_REQUEST_WRITE LL_I2C_REQUEST_READ

## Returns
None

## Notes from ST
- Changing these bits when START bit is set is not allowed.

## Registers it touches
- [[I2C1_CR2.RD_WRN]] (`CR2` `RD_WRN`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
