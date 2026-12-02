---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 0d9fb8e25304
---
# LL_I2C_AcknowledgeNextData

**Prepare the generation of a ACKnowledge or Non ACKnowledge condition after the address receive match code or next received byte.**

```c
void LL_I2C_AcknowledgeNextData(I2C_TypeDef *I2Cx, uint32_t TypeAcknowledge);
```

## Parameters
- `I2Cx`: I2C Instance.
- `TypeAcknowledge`: This parameter can be one of the following values: LL_I2C_ACK LL_I2C_NACK

## Returns
None

## Notes from ST
- Usage in Slave mode only.

## Registers it touches
- [[I2C1_CR2.NACK]] (`CR2` `NACK`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
