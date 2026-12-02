---
tags: [reference, function, ll, module-i2c]
status: stub
gen: 24be5082396a
---
# LL_I2C_Disable

**Disable I2C peripheral (PE = 0).**

```c
void LL_I2C_Disable(I2C_TypeDef *I2Cx);
```

## Parameters
- `I2Cx`: I2C Instance.

## Returns
None

## Notes from ST
- When PE = 0, the I2C SCL and SDA lines are released. Internal state machines and status bits are put back to their reset value. When cleared, PE must be kept low for at least 3 APB clock cycles.

## Registers it touches
- [[I2C1_CR1.PE]] (`CR1` `PE`)

## Related
- [[LL I2C Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_i2c.h`
