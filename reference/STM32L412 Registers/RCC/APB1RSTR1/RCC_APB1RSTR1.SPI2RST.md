---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: c5d90e02c2af
---
# RCC_APB1RSTR1.SPI2RST

**SPI2 reset**

| | |
|---|---|
| Register | [[RCC_APB1RSTR1]] |
| Bits | `[14]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB1RSTR1_SPI2RST`, `RCC_APB1RSTR1_SPI2RST_Msk`, `RCC_APB1RSTR1_SPI2RST_Pos` |

## In C
```c
RCC->APB1RSTR1 |= RCC_APB1RSTR1_SPI2RST;    // set
RCC->APB1RSTR1 &= ~RCC_APB1RSTR1_SPI2RST;   // clear
if (RCC->APB1RSTR1 & RCC_APB1RSTR1_SPI2RST) { }  // test
```

## Related
- [[RCC_APB1RSTR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
