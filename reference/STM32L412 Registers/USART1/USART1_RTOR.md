---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 1d63c9a833e0
---
# USART1_RTOR

**Receiver timeout register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART1|USART1]] |
| Offset | `0x014` |
| Address | USART1: `0x40013814` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `USART1->RTOR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [31:24] | [[USART1_RTOR.BLEN|BLEN]] | read-write | Block Length |
| [23:0] | [[USART1_RTOR.RTO|RTO]] | read-write | Receiver timeout value |

## Driver functions that use it
[[LL_USART_GetBlockLength]], [[LL_USART_GetRxTimeout]], [[LL_USART_SetBlockLength]], [[LL_USART_SetRxTimeout]]

## Related
- [[STM32L412 USART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
