---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 434b6e4c7ee7
---
# RCC_AHB1SMENR.TSCSMEN

**Touch Sensing Controller clocks enable during Sleep and Stop modes**

| | |
|---|---|
| Register | [[RCC_AHB1SMENR]] |
| Bits | `[16]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_AHB1SMENR_TSCSMEN`, `RCC_AHB1SMENR_TSCSMEN_Msk`, `RCC_AHB1SMENR_TSCSMEN_Pos` |

## In C
```c
RCC->AHB1SMENR |= RCC_AHB1SMENR_TSCSMEN;    // set
RCC->AHB1SMENR &= ~RCC_AHB1SMENR_TSCSMEN;   // clear
if (RCC->AHB1SMENR & RCC_AHB1SMENR_TSCSMEN) { }  // test
```

## Related
- [[RCC_AHB1SMENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
