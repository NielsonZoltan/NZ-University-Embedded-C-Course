---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 3b490e4bc5d2
---
# LL_PWR_IsEnabledVddUSB

**Check if VDDUSB supply is enabled**

```c
uint32_t LL_PWR_IsEnabledVddUSB(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- [[PWR_CR2.USV]] (`CR2` `USV`)

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
