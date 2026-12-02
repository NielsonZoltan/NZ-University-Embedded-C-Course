---
tags: [reference, register, stm32l412, usart]
status: stub
gen: 29982d880c1f
---
# USART1_GTPR

**Guard time and prescaler register**

| | |
|---|---|
| Peripheral | [[STM32L412 USART1|USART1]] |
| Offset | `0x010` |
| Address | USART1: `0x40013810` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `USART1->GTPR` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [15:8] | [[USART1_GTPR.GT|GT]] | read-write | Guard time value |
| [7:0] | [[USART1_GTPR.PSC|PSC]] | read-write | Prescaler value |

## Driver functions that use it
[[LL_USART_GetIrdaPrescaler]], [[LL_USART_GetSmartcardGuardTime]], [[LL_USART_GetSmartcardPrescaler]], [[LL_USART_SetIrdaPrescaler]], [[LL_USART_SetSmartcardGuardTime]], [[LL_USART_SetSmartcardPrescaler]]

## Related
- [[STM32L412 USART1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
