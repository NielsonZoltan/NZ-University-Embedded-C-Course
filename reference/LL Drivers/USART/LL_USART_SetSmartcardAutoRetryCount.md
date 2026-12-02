---
tags: [reference, function, ll, module-usart]
status: stub
gen: cee2335158a8
---
# LL_USART_SetSmartcardAutoRetryCount

**Set Smartcard Auto-Retry Count value (SCARCNT[2:0] bits)**

```c
void LL_USART_SetSmartcardAutoRetryCount(USART_TypeDef *USARTx, uint32_t AutoRetryCount);
```

## Parameters
- `USARTx`: USART Instance
- `AutoRetryCount`: Value between Min_Data=0 and Max_Data=7

## Returns
None

## Notes from ST
- Macro IS_SMARTCARD_INSTANCE(USARTx) can be used to check whether or not Smartcard feature is supported by the USARTx instance.
- This bit-field specifies the number of retries in transmit and receive, in Smartcard mode. In transmission mode, it specifies the number of automatic retransmission retries, before generating a transmission error (FE bit set). In reception mode, it specifies the number or erroneous reception trials, before generating a reception error (RXNE and PE bits set)

## Registers it touches
- [[USART1_CR3.SCARCNT]] (`CR3` `SCARCNT`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
