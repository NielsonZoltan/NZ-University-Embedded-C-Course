---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 078d90ad7d5b
---
# RCC_AHB1ENR.DMA1EN

**DMA1 clock enable**

| | |
|---|---|
| Register | [[RCC_AHB1ENR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_AHB1ENR_DMA1EN`, `RCC_AHB1ENR_DMA1EN_Msk`, `RCC_AHB1ENR_DMA1EN_Pos` |

## In C
```c
RCC->AHB1ENR |= RCC_AHB1ENR_DMA1EN;    // set
RCC->AHB1ENR &= ~RCC_AHB1ENR_DMA1EN;   // clear
if (RCC->AHB1ENR & RCC_AHB1ENR_DMA1EN) { }  // test
```

## Related
- [[RCC_AHB1ENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
