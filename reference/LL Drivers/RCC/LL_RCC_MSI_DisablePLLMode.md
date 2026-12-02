---
tags: [reference, function, ll, module-rcc]
status: stub
gen: 3dce8be78e1e
---
# LL_RCC_MSI_DisablePLLMode

**Disable MSI-PLL mode**

```c
void LL_RCC_MSI_DisablePLLMode(void);
```

## Returns
None

## Notes from ST
- cleared by hardware when LSE is disabled (LSEON = 0) or when the Clock Security System on LSE detects a LSE failure

## Registers it touches
- [[RCC_CR.MSIPLLEN]] (`CR` `MSIPLLEN`)

## Related
- [[LL RCC Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_rcc.h`
