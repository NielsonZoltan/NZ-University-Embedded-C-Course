---
tags: [reference, function, ll, module-usart]
status: stub
gen: 6fa9cf6d990b
---
# LL_USART_GetBlockLength

**Get Block Length value in reception**

```c
uint32_t LL_USART_GetBlockLength(const USART_TypeDef *USARTx);
```

## Parameters
- `USARTx`: USART Instance

## Returns
Value between Min_Data=0x00 and Max_Data=0xFF

## Registers it touches
- [[USART1_RTOR.BLEN]] (`RTOR` `BLEN`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
