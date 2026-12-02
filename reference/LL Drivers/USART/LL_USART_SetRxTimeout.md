---
tags: [reference, function, ll, module-usart]
status: stub
gen: 0871368dee3f
---
# LL_USART_SetRxTimeout

**Set Receiver Time Out Value (expressed in nb of bits duration)**

```c
void LL_USART_SetRxTimeout(USART_TypeDef *USARTx, uint32_t Timeout);
```

## Parameters
- `USARTx`: USART Instance
- `Timeout`: Value between Min_Data=0x00 and Max_Data=0x00FFFFFF

## Returns
None

## Registers it touches
- [[USART1_RTOR.RTO]] (`RTOR` `RTO`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
