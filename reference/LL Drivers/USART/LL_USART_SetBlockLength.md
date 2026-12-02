---
tags: [reference, function, ll, module-usart]
status: stub
gen: 45702a4b0ac9
---
# LL_USART_SetBlockLength

**Set Block Length value in reception**

```c
void LL_USART_SetBlockLength(USART_TypeDef *USARTx, uint32_t BlockLength);
```

## Parameters
- `USARTx`: USART Instance
- `BlockLength`: Value between Min_Data=0x00 and Max_Data=0xFF

## Returns
None

## Registers it touches
- [[USART1_RTOR.BLEN]] (`RTOR` `BLEN`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
