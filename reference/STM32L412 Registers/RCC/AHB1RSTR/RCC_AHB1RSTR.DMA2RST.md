---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 9eccce75c91b
---
# RCC_AHB1RSTR.DMA2RST

**DMA2 reset**

| | |
|---|---|
| Register | [[RCC_AHB1RSTR]] |
| Bits | `[1]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_AHB1RSTR_DMA2RST`, `RCC_AHB1RSTR_DMA2RST_Msk`, `RCC_AHB1RSTR_DMA2RST_Pos` |

## In C
```c
RCC->AHB1RSTR |= RCC_AHB1RSTR_DMA2RST;    // set
RCC->AHB1RSTR &= ~RCC_AHB1RSTR_DMA2RST;   // clear
if (RCC->AHB1RSTR & RCC_AHB1RSTR_DMA2RST) { }  // test
```

## Related
- [[RCC_AHB1RSTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
