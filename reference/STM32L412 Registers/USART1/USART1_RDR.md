---
tags: [reference, register, stm32l412, usart]
status: stub
gen: b45002bb79df
---
# USART1_RDR

**Receive data register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART1|USART1]] |
| Offset | `0x024` |
| Address | USART1: `0x40013824` |
| Reset value | `0x00000000` |
| Access | read-only |
| In C (CMSIS) | `USART1->RDR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [8:0] | [[USART1_RDR.RDR|RDR]] | read-only | Receive data value |

## Driver functions that use it
[[LL_USART_ReceiveData8]], [[LL_USART_ReceiveData9]]

## Related
- [[STM32L412 USART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
