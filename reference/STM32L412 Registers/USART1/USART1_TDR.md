---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 7ed4fb6e087d
---
# USART1_TDR

**Transmit data register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART1|USART1]] |
| Offset | `0x028` |
| Address | USART1: `0x40013828` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `USART1->TDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8:0] | [[USART1_TDR.TDR|TDR]] | read-write | Transmit data value |

## Driver functions that use it
[[LL_USART_DMA_GetRegAddr]], [[LL_USART_TransmitData8]], [[LL_USART_TransmitData9]]

## Related
- [[STM32L412 USART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
