---
tags: [reference, function, hal, module-pwr]
status: stub
gen: 4919dcba891a
---
# HAL_PWREx_EnableVddUSB

**Enable VDDUSB supply.**

```c
void HAL_PWREx_EnableVddUSB(void);
```

## Returns
None

## Notes from ST
- Remove VDDUSB electrical and logical isolation, once VDDUSB supply is present.

## Related
- [[HAL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_pwr_ex.c`
