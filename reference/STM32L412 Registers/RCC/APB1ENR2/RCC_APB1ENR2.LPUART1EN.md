---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: f6ebf93d6616
---
# RCC_APB1ENR2.LPUART1EN

**Low power UART 1 clock enable**

| | |
|---|---|
| Register | [[RCC_APB1ENR2]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB1ENR2_LPUART1EN`, `RCC_APB1ENR2_LPUART1EN_Msk`, `RCC_APB1ENR2_LPUART1EN_Pos` |

## In C
```c
RCC->APB1ENR2 |= RCC_APB1ENR2_LPUART1EN;    // set
RCC->APB1ENR2 &= ~RCC_APB1ENR2_LPUART1EN;   // clear
if (RCC->APB1ENR2 & RCC_APB1ENR2_LPUART1EN) { }  // test
```

## Related
- [[RCC_APB1ENR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
