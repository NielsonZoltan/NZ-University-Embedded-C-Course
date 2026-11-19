---
tags: [reference, function, ll, module-system]
status: stub
gen: 721e3bfdf616
---
# LL_SYSCFG_DisableFastModePlus

**Disable the I2C fast mode plus driving capability.**

```c
void LL_SYSCFG_DisableFastModePlus(uint32_t ConfigFastModePlus);
```

## Parameters
- `ConfigFastModePlus`: This parameter can be a combination of the following values: LL_SYSCFG_I2C_FASTMODEPLUS_PB6 LL_SYSCFG_I2C_FASTMODEPLUS_PB7 LL_SYSCFG_I2C_FASTMODEPLUS_PB8 (*) LL_SYSCFG_I2C_FASTMODEPLUS_PB9 (*) LL_SYSCFG_I2C_FASTMODEPLUS_I2C1 LL_SYSCFG_I2C_FASTMODEPLUS_I2C2 (*) LL_SYSCFG_I2C_FASTMODEPLUS_I2C3 LL_SYSCFG_I2C_FASTMODEPLUS_I2C4 (*) (*) value not defined in all devices

## Returns
None

## Registers it touches
- `SYSCFG_CFGR1` `I2Cx_FMP`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
