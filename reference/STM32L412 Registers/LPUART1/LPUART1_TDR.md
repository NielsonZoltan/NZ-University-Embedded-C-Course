---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 4b942714b4a6
---
# LPUART1_TDR

**Transmit data register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPUART1|LPUART1]] |
| Offset | `0x028` |
| Address | LPUART1: `0x40008028` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `LPUART1->TDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8:0] | [[LPUART1_TDR.TDR|TDR]] | read-write | Transmit data value |

## Driver functions that use it
[[LL_LPUART_DMA_GetRegAddr]], [[LL_LPUART_TransmitData8]], [[LL_LPUART_TransmitData9]]

## Related
- [[STM32L412 LPUART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
