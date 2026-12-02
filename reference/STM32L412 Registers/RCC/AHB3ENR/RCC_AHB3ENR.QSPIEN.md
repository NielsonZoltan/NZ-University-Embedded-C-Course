---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 56f0cb432e8a
---
# RCC_AHB3ENR.QSPIEN

**QSPIEN**

| | |
|---|---|
| Register | [[RCC_AHB3ENR]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_AHB3ENR_QSPIEN`, `RCC_AHB3ENR_QSPIEN_Msk`, `RCC_AHB3ENR_QSPIEN_Pos` |

## In C
```c
RCC->AHB3ENR |= RCC_AHB3ENR_QSPIEN;    // set
RCC->AHB3ENR &= ~RCC_AHB3ENR_QSPIEN;   // clear
if (RCC->AHB3ENR & RCC_AHB3ENR_QSPIEN) { }  // test
```

## Related
- [[RCC_AHB3ENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
