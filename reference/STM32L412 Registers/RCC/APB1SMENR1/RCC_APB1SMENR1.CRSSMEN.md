---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 2fbc36d295f4
---
# RCC_APB1SMENR1.CRSSMEN

**CRS clock enable during Sleep and Stop modes**

| | |
|---|---|
| Register | [[RCC_APB1SMENR1]] |
| Bits | `[24]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RCC_APB1SMENR1_CRSSMEN`, `RCC_APB1SMENR1_CRSSMEN_Msk`, `RCC_APB1SMENR1_CRSSMEN_Pos` |

## In C
```c
RCC->APB1SMENR1 |= RCC_APB1SMENR1_CRSSMEN;    // set
RCC->APB1SMENR1 &= ~RCC_APB1SMENR1_CRSSMEN;   // clear
if (RCC->APB1SMENR1 & RCC_APB1SMENR1_CRSSMEN) { }  // test
```

## Related
- [[RCC_APB1SMENR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
