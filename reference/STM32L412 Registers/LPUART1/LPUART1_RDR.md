---
tags: [reference, register, stm32l412, usart]
status: stub
gen: d947163ea51c
---
# LPUART1_RDR

**Receive data register**

| | |
|---|---|
| Peripheral | [[STM32L412 LPUART1|LPUART1]] |
| Offset | `0x024` |
| Address | LPUART1: `0x40008024` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `LPUART1->RDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8:0] | [[LPUART1_RDR.RDR|RDR]] | read-only | Receive data value |

## Driver functions that use it
[[LL_LPUART_ReceiveData8]], [[LL_LPUART_ReceiveData9]]

## Related
- [[STM32L412 LPUART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
