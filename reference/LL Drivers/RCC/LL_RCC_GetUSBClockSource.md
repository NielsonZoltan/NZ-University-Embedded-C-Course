---
tags: [reference, function, ll, module-rcc]
status: stub
gen: cee2b5eed5ae
---
# LL_RCC_GetUSBClockSource

**Get USBx clock source**

```c
uint32_t LL_RCC_GetUSBClockSource(uint32_t USBx);
```

## Parameters
- `USBx`: This parameter can be one of the following values: LL_RCC_USB_CLKSOURCE

## Returns
Returned value can be one of the following values: (*) value not defined in all devices.

## Registers it touches
- [[RCC_CCIPR.CLK48SEL]] (`CCIPR` `CLK48SEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
