---
tags: [reference, function, ll, module-usart]
status: stub
gen: be6e5152eea7
---
# LL_USART_ConfigNodeAddress

**Set Address of the USART node.**

```c
void LL_USART_ConfigNodeAddress(USART_TypeDef *USARTx, uint32_t AddressLen, uint32_t NodeAddress);
```

## Parameters
- `USARTx`: USART Instance
- `AddressLen`: This parameter can be one of the following values: LL_USART_ADDRESS_DETECT_4B LL_USART_ADDRESS_DETECT_7B
- `NodeAddress`: 4 or 7 bit Address of the USART node.

## Returns
None

## Notes from ST
- This is used in multiprocessor communication during Mute mode or Stop mode, for wake up with address mark detection.
- 4bits address node is used when 4-bit Address Detection is selected in ADDM7. (b7-b4 should be set to 0) 8bits address node is used when 7-bit Address Detection is selected in ADDM7. (This is used in multiprocessor communication during Mute mode or Stop mode, for wake up with 7-bit address mark detection. The MSB of the character sent by the transmitter should be equal to 1. It may also be used for character detection during normal reception, Mute mode inactive (for example, end of block detection in ModBus protocol). In this case, the whole received character (8-bit) is compared to the ADD[7:0] value and CMF flag is set on match)

## Registers it touches
- [[USART1_CR2.ADDM7]] (`CR2` `ADDM7`)

## Related
- [[LL USART Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_usart.h`
