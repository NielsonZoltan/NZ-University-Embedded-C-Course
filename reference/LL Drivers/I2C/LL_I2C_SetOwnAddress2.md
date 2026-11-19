---
tags: [reference, function, ll, module-i2c]
status: stub
gen: d2704a3a4cb3
---
# LL_I2C_SetOwnAddress2

**Set the 7bits Own Address2.**

```c
void LL_I2C_SetOwnAddress2(I2C_TypeDef *I2Cx, uint32_t OwnAddress2, uint32_t OwnAddrMask);
```

## Parameters
- `I2Cx`: I2C Instance.
- `OwnAddress2`: Value between Min_Data=0 and Max_Data=0x7F.
- `OwnAddrMask`: This parameter can be one of the following values: LL_I2C_OWNADDRESS2_NOMASK LL_I2C_OWNADDRESS2_MASK01 LL_I2C_OWNADDRESS2_MASK02 LL_I2C_OWNADDRESS2_MASK03 LL_I2C_OWNADDRESS2_MASK04 LL_I2C_OWNADDRESS2_MASK05 LL_I2C_OWNADDRESS2_MASK06 LL_I2C_OWNADDRESS2_MASK07

## Returns
None

## Notes from ST
- This action has no effect if own address2 is enabled.

## Registers it touches
- [[I2C1_OAR2.OA2MSK]] (`OAR2` `OA2MSK`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
