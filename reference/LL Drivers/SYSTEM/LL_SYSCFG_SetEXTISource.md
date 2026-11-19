---
tags: [reference, function, ll, module-system]
status: stub
gen: 7e1dff83db88
---
# LL_SYSCFG_SetEXTISource

**Configure source input for the EXTI external interrupt.**

```c
void LL_SYSCFG_SetEXTISource(uint32_t Port, uint32_t Line);
```

## Parameters
- `Port`: This parameter can be one of the following values: LL_SYSCFG_EXTI_PORTA LL_SYSCFG_EXTI_PORTB LL_SYSCFG_EXTI_PORTC LL_SYSCFG_EXTI_PORTD LL_SYSCFG_EXTI_PORTE LL_SYSCFG_EXTI_PORTF (*) LL_SYSCFG_EXTI_PORTG (*) LL_SYSCFG_EXTI_PORTH LL_SYSCFG_EXTI_PORTI (*) (*) value not defined in all devices
- `Line`: This parameter can be one of the following values: LL_SYSCFG_EXTI_LINE0 LL_SYSCFG_EXTI_LINE1 LL_SYSCFG_EXTI_LINE2 LL_SYSCFG_EXTI_LINE3 LL_SYSCFG_EXTI_LINE4 LL_SYSCFG_EXTI_LINE5 LL_SYSCFG_EXTI_LINE6 LL_SYSCFG_EXTI_LINE7 LL_SYSCFG_EXTI_LINE8 LL_SYSCFG_EXTI_LINE9 LL_SYSCFG_EXTI_LINE10 LL_SYSCFG_EXTI_LINE11 LL_SYSCFG_EXTI_LINE12 LL_SYSCFG_EXTI_LINE13 LL_SYSCFG_EXTI_LINE14 LL_SYSCFG_EXTI_LINE15

## Returns
None

## Registers it touches
- `SYSCFG_EXTICR4` `EXTIx`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
