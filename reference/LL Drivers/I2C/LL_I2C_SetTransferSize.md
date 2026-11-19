---
tags: [reference, function, ll, module-i2c]
status: stub
gen: d9f176782a8b
---
# LL_I2C_SetTransferSize

**Configure the number of bytes for transfer.**

```c
void LL_I2C_SetTransferSize(I2C_TypeDef *I2Cx, uint32_t TransferSize);
```

## Parameters
- `I2Cx`: I2C Instance.
- `TransferSize`: This parameter must be a value between Min_Data=0x00 and Max_Data=0xFF.

## Returns
None

## Notes from ST
- Changing these bits when START bit is set is not allowed.

## Registers it touches
- [[I2C1_CR2.NBYTES]] (`CR2` `NBYTES`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
