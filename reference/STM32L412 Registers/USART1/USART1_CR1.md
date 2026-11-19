---
tags: [reference, register, stm32l412, usart]
status: stub
gen: f3882dc7178f
---
# USART1_CR1

**Control register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 USART1|USART1]] |
| Offset | `0x000` |
| Address | USART1: `0x40013800` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `USART1->CR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [28] | [[USART1_CR1.M1|M1]] | read-write | Word length |
| [27] | [[USART1_CR1.EOBIE|EOBIE]] | read-write | End of Block interrupt enable |
| [26] | [[USART1_CR1.RTOIE|RTOIE]] | read-write | Receiver timeout interrupt enable |
| [25] | [[USART1_CR1.DEAT4|DEAT4]] | read-write | Driver Enable assertion time |
| [24] | [[USART1_CR1.DEAT3|DEAT3]] | read-write | DEAT3 |
| [23] | [[USART1_CR1.DEAT2|DEAT2]] | read-write | DEAT2 |
| [22] | [[USART1_CR1.DEAT1|DEAT1]] | read-write | DEAT1 |
| [21] | [[USART1_CR1.DEAT0|DEAT0]] | read-write | DEAT0 |
| [20] | [[USART1_CR1.DEDT4|DEDT4]] | read-write | Driver Enable de-assertion time |
| [19] | [[USART1_CR1.DEDT3|DEDT3]] | read-write | DEDT3 |
| [18] | [[USART1_CR1.DEDT2|DEDT2]] | read-write | DEDT2 |
| [17] | [[USART1_CR1.DEDT1|DEDT1]] | read-write | DEDT1 |
| [16] | [[USART1_CR1.DEDT0|DEDT0]] | read-write | DEDT0 |
| [15] | [[USART1_CR1.OVER8|OVER8]] | read-write | Oversampling mode |
| [14] | [[USART1_CR1.CMIE|CMIE]] | read-write | Character match interrupt enable |
| [13] | [[USART1_CR1.MME|MME]] | read-write | Mute mode enable |
| [12] | [[USART1_CR1.M0|M0]] | read-write | Word length |
| [11] | [[USART1_CR1.WAKE|WAKE]] | read-write | Receiver wakeup method |
| [10] | [[USART1_CR1.PCE|PCE]] | read-write | Parity control enable |
| [9] | [[USART1_CR1.PS|PS]] | read-write | Parity selection |
| [8] | [[USART1_CR1.PEIE|PEIE]] | read-write | PE interrupt enable |
| [7] | [[USART1_CR1.TXEIE|TXEIE]] | read-write | interrupt enable |
| [6] | [[USART1_CR1.TCIE|TCIE]] | read-write | Transmission complete interrupt enable |
| [5] | [[USART1_CR1.RXNEIE|RXNEIE]] | read-write | RXNE interrupt enable |
| [4] | [[USART1_CR1.IDLEIE|IDLEIE]] | read-write | IDLE interrupt enable |
| [3] | [[USART1_CR1.TE|TE]] | read-write | Transmitter enable |
| [2] | [[USART1_CR1.RE|RE]] | read-write | Receiver enable |
| [1] | [[USART1_CR1.UESM|UESM]] | read-write | USART enable in Stop mode |
| [0] | [[USART1_CR1.UE|UE]] | read-write | USART enable |

## Driver functions that use it
[[LL_USART_Disable]], [[LL_USART_DisableDirectionRx]], [[LL_USART_DisableDirectionTx]], [[LL_USART_DisableFIFO]], [[LL_USART_DisableIT_CM]], [[LL_USART_DisableIT_EOB]], [[LL_USART_DisableIT_IDLE]], [[LL_USART_DisableIT_PE]], [[LL_USART_DisableIT_RTO]], [[LL_USART_DisableIT_RXFF]], [[LL_USART_DisableIT_RXNE]], [[LL_USART_DisableIT_RXNE_RXFNE]], [[LL_USART_DisableIT_TC]], [[LL_USART_DisableIT_TXE]], [[LL_USART_DisableIT_TXE_TXFNF]], [[LL_USART_DisableIT_TXFE]], [[LL_USART_DisableInStopMode]], [[LL_USART_DisableMuteMode]], [[LL_USART_Enable]], [[LL_USART_EnableDirectionRx]], [[LL_USART_EnableDirectionTx]], [[LL_USART_EnableFIFO]], [[LL_USART_EnableIT_CM]], [[LL_USART_EnableIT_EOB]], [[LL_USART_EnableIT_IDLE]], [[LL_USART_EnableIT_PE]], [[LL_USART_EnableIT_RTO]], [[LL_USART_EnableIT_RXFF]], [[LL_USART_EnableIT_RXNE]], [[LL_USART_EnableIT_RXNE_RXFNE]], [[LL_USART_EnableIT_TC]], [[LL_USART_EnableIT_TXE]], [[LL_USART_EnableIT_TXE_TXFNF]], [[LL_USART_EnableIT_TXFE]], [[LL_USART_EnableInStopMode]], [[LL_USART_EnableMuteMode]], [[LL_USART_GetDEAssertionTime]], [[LL_USART_GetDEDeassertionTime]], [[LL_USART_GetDataWidth]], [[LL_USART_GetOverSampling]], [[LL_USART_GetParity]], [[LL_USART_GetTransferDirection]], [[LL_USART_GetWakeUpMethod]], [[LL_USART_IsEnabled]], [[LL_USART_IsEnabledFIFO]], [[LL_USART_IsEnabledIT_CM]], [[LL_USART_IsEnabledIT_EOB]], [[LL_USART_IsEnabledIT_IDLE]], [[LL_USART_IsEnabledIT_PE]], [[LL_USART_IsEnabledIT_RTO]], [[LL_USART_IsEnabledIT_RXFF]], [[LL_USART_IsEnabledIT_RXNE]], [[LL_USART_IsEnabledIT_RXNE_RXFNE]], [[LL_USART_IsEnabledIT_TC]], [[LL_USART_IsEnabledIT_TXE]], [[LL_USART_IsEnabledIT_TXE_TXFNF]], [[LL_USART_IsEnabledIT_TXFE]], [[LL_USART_IsEnabledInStopMode]], [[LL_USART_IsEnabledMuteMode]], [[LL_USART_SetDEAssertionTime]], [[LL_USART_SetDEDeassertionTime]], [[LL_USART_SetDataWidth]], [[LL_USART_SetOverSampling]], [[LL_USART_SetParity]], [[LL_USART_SetTransferDirection]], [[LL_USART_SetWakeUpMethod]]

## Related
- [[STM32L412 USART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
