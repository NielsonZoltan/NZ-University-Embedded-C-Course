---
tags: [reference, function, ll, module-usart]
status: stub
gen: 41d5fa0aa382
---
# LL_USART_DeInit

**De-initialize USART registers (Registers restored to their default values).**

```c
ErrorStatus LL_USART_DeInit(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
An ErrorStatus enumeration value: - SUCCESS: USART registers are de-initialized - ERROR: USART registers are not de-initialized

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.c`
