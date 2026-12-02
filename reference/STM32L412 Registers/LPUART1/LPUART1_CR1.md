---
tags: [reference, register, stm32l412, usart]
status: stub
gen: c9fa39af4190
---
# LPUART1_CR1

**Control register 1**

| | |
|---|---|
| Peripheral | [[STM32L412 LPUART1|LPUART1]] |
| Offset | `0x000` |
| Address | LPUART1: `0x40008000` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `LPUART1->CR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [28] | [[LPUART1_CR1.M1|M1]] | read-write | Word length |
| [25] | [[LPUART1_CR1.DEAT4|DEAT4]] | read-write | Driver Enable assertion time |
| [24] | [[LPUART1_CR1.DEAT3|DEAT3]] | read-write | DEAT3 |
| [23] | [[LPUART1_CR1.DEAT2|DEAT2]] | read-write | DEAT2 |
| [22] | [[LPUART1_CR1.DEAT1|DEAT1]] | read-write | DEAT1 |
| [21] | [[LPUART1_CR1.DEAT0|DEAT0]] | read-write | DEAT0 |
| [20] | [[LPUART1_CR1.DEDT4|DEDT4]] | read-write | Driver Enable de-assertion time |
| [19] | [[LPUART1_CR1.DEDT3|DEDT3]] | read-write | DEDT3 |
| [18] | [[LPUART1_CR1.DEDT2|DEDT2]] | read-write | DEDT2 |
| [17] | [[LPUART1_CR1.DEDT1|DEDT1]] | read-write | DEDT1 |
| [16] | [[LPUART1_CR1.DEDT0|DEDT0]] | read-write | DEDT0 |
| [14] | [[LPUART1_CR1.CMIE|CMIE]] | read-write | Character match interrupt enable |
| [13] | [[LPUART1_CR1.MME|MME]] | read-write | Mute mode enable |
| [12] | [[LPUART1_CR1.M0|M0]] | read-write | Word length |
| [11] | [[LPUART1_CR1.WAKE|WAKE]] | read-write | Receiver wakeup method |
| [10] | [[LPUART1_CR1.PCE|PCE]] | read-write | Parity control enable |
| [9] | [[LPUART1_CR1.PS|PS]] | read-write | Parity selection |
| [8] | [[LPUART1_CR1.PEIE|PEIE]] | read-write | PE interrupt enable |
| [7] | [[LPUART1_CR1.TXEIE|TXEIE]] | read-write | interrupt enable |
| [6] | [[LPUART1_CR1.TCIE|TCIE]] | read-write | Transmission complete interrupt enable |
| [5] | [[LPUART1_CR1.RXNEIE|RXNEIE]] | read-write | RXNE interrupt enable |
| [4] | [[LPUART1_CR1.IDLEIE|IDLEIE]] | read-write | IDLE interrupt enable |
| [3] | [[LPUART1_CR1.TE|TE]] | read-write | Transmitter enable |
| [2] | [[LPUART1_CR1.RE|RE]] | read-write | Receiver enable |
| [1] | [[LPUART1_CR1.UESM|UESM]] | read-write | USART enable in Stop mode |
| [0] | [[LPUART1_CR1.UE|UE]] | read-write | USART enable |

## Driver functions that use it
[[LL_LPUART_Disable]], [[LL_LPUART_DisableDirectionRx]], [[LL_LPUART_DisableDirectionTx]], [[LL_LPUART_DisableFIFO]], [[LL_LPUART_DisableIT_CM]], [[LL_LPUART_DisableIT_IDLE]], [[LL_LPUART_DisableIT_PE]], [[LL_LPUART_DisableIT_RXFF]], [[LL_LPUART_DisableIT_RXNE]], [[LL_LPUART_DisableIT_RXNE_RXFNE]], [[LL_LPUART_DisableIT_TC]], [[LL_LPUART_DisableIT_TXE]], [[LL_LPUART_DisableIT_TXE_TXFNF]], [[LL_LPUART_DisableIT_TXFE]], [[LL_LPUART_DisableInStopMode]], [[LL_LPUART_DisableMuteMode]], [[LL_LPUART_Enable]], [[LL_LPUART_EnableDirectionRx]], [[LL_LPUART_EnableDirectionTx]], [[LL_LPUART_EnableFIFO]], [[LL_LPUART_EnableIT_CM]], [[LL_LPUART_EnableIT_IDLE]], [[LL_LPUART_EnableIT_PE]], [[LL_LPUART_EnableIT_RXFF]], [[LL_LPUART_EnableIT_RXNE]], [[LL_LPUART_EnableIT_RXNE_RXFNE]], [[LL_LPUART_EnableIT_TC]], [[LL_LPUART_EnableIT_TXE]], [[LL_LPUART_EnableIT_TXE_TXFNF]], [[LL_LPUART_EnableIT_TXFE]], [[LL_LPUART_EnableInStopMode]], [[LL_LPUART_EnableMuteMode]], [[LL_LPUART_GetDEAssertionTime]], [[LL_LPUART_GetDEDeassertionTime]], [[LL_LPUART_GetDataWidth]], [[LL_LPUART_GetParity]], [[LL_LPUART_GetTransferDirection]], [[LL_LPUART_GetWakeUpMethod]], [[LL_LPUART_IsEnabled]], [[LL_LPUART_IsEnabledFIFO]], [[LL_LPUART_IsEnabledIT_CM]], [[LL_LPUART_IsEnabledIT_IDLE]], [[LL_LPUART_IsEnabledIT_PE]], [[LL_LPUART_IsEnabledIT_RXFF]], [[LL_LPUART_IsEnabledIT_RXNE]], [[LL_LPUART_IsEnabledIT_RXNE_RXFNE]], [[LL_LPUART_IsEnabledIT_TC]], [[LL_LPUART_IsEnabledIT_TXE]], [[LL_LPUART_IsEnabledIT_TXE_TXFNF]], [[LL_LPUART_IsEnabledIT_TXFE]], [[LL_LPUART_IsEnabledInStopMode]], [[LL_LPUART_IsEnabledMuteMode]], [[LL_LPUART_SetDEAssertionTime]], [[LL_LPUART_SetDEDeassertionTime]], [[LL_LPUART_SetDataWidth]], [[LL_LPUART_SetParity]], [[LL_LPUART_SetTransferDirection]], [[LL_LPUART_SetWakeUpMethod]]

## Related
- [[STM32L412 LPUART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
