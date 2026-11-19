---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 8799ce51163d
---
# RCC_AHB3RSTR.QSPIRST

**Quad SPI memory interface reset**

| | |
|---|---|
| Register | [[RCC_AHB3RSTR]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_AHB3RSTR_QSPIRST`, `RCC_AHB3RSTR_QSPIRST_Msk`, `RCC_AHB3RSTR_QSPIRST_Pos` |

## In C
```c
RCC->AHB3RSTR |= RCC_AHB3RSTR_QSPIRST;    // set
RCC->AHB3RSTR &= ~RCC_AHB3RSTR_QSPIRST;   // clear
if (RCC->AHB3RSTR & RCC_AHB3RSTR_QSPIRST) { }  // test
```

## Related
- [[RCC_AHB3RSTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
