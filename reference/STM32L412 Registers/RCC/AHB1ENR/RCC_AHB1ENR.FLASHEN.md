---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: fbe2302374bf
---
# RCC_AHB1ENR.FLASHEN

**Flash memory interface clock enable**

| | |
|---|---|
| Register | [[RCC_AHB1ENR]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RCC_AHB1ENR_FLASHEN`, `RCC_AHB1ENR_FLASHEN_Msk`, `RCC_AHB1ENR_FLASHEN_Pos` |

## In C
```c
RCC->AHB1ENR |= RCC_AHB1ENR_FLASHEN;    // set
RCC->AHB1ENR &= ~RCC_AHB1ENR_FLASHEN;   // clear
if (RCC->AHB1ENR & RCC_AHB1ENR_FLASHEN) { }  // test
```

## Related
- [[RCC_AHB1ENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
