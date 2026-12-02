---
tags: [reference, function, ll, module-rcc]
status: stub
gen: f478b9fd97ee
---
# LL_RCC_SetUSBClockSource

**Configure USB clock source**

```c
void LL_RCC_SetUSBClockSource(uint32_t USBxSource);
```

## Parameters
- `USBxSource`: This parameter can be one of the following values: LL_RCC_USB_CLKSOURCE_NONE (*) LL_RCC_USB_CLKSOURCE_HSI48 (*) LL_RCC_USB_CLKSOURCE_PLLSAI1 (*) LL_RCC_USB_CLKSOURCE_PLL LL_RCC_USB_CLKSOURCE_MSI (*) value not defined in all devices.

## Returns
None

## Registers it touches
- [[RCC_CCIPR.CLK48SEL]] (`CCIPR` `CLK48SEL`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
