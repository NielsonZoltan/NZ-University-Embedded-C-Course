---
tags: [reference, function, ll, module-pwr]
status: stub
gen: 45a65ac28e33
---
# LL_PWR_IsEnabledGPIOPullDown

**Check if GPIO pull-down state is enabled**

```c
uint32_t LL_PWR_IsEnabledGPIOPullDown(uint32_t GPIO, uint32_t GPIONumber);
```

## Parameters
- `GPIO`: This parameter can be one of the following values: LL_PWR_GPIO_A LL_PWR_GPIO_B LL_PWR_GPIO_C LL_PWR_GPIO_D LL_PWR_GPIO_E LL_PWR_GPIO_F (*) LL_PWR_GPIO_G (*) LL_PWR_GPIO_H LL_PWR_GPIO_I (*) (*) value not defined in all devices
- `GPIONumber`: This parameter can be one of the following values: LL_PWR_GPIO_BIT_0 LL_PWR_GPIO_BIT_1 LL_PWR_GPIO_BIT_2 LL_PWR_GPIO_BIT_3 LL_PWR_GPIO_BIT_4 LL_PWR_GPIO_BIT_5 LL_PWR_GPIO_BIT_6 LL_PWR_GPIO_BIT_7 LL_PWR_GPIO_BIT_8 LL_PWR_GPIO_BIT_9 LL_PWR_GPIO_BIT_10 LL_PWR_GPIO_BIT_11 LL_PWR_GPIO_BIT_12 LL_PWR_GPIO_BIT_13 LL_PWR_GPIO_BIT_14 LL_PWR_GPIO_BIT_15

## Returns
State of bit (1 or 0).

## Registers it touches
- `PDCRI` `PD0-11`

## Related
- [[LL PWR Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_pwr.h`
