---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 24f199d465ee
---
# RCC_AHB2SMENR.GPIODSMEN

**IO port D clocks enable during Sleep and Stop modes**

| | |
|---|---|
| Register | [[RCC_AHB2SMENR]] |
| Bits | `[3]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RCC_AHB2SMENR_GPIODSMEN`, `RCC_AHB2SMENR_GPIODSMEN_Msk`, `RCC_AHB2SMENR_GPIODSMEN_Pos` |

## In C
```c
RCC->AHB2SMENR |= RCC_AHB2SMENR_GPIODSMEN;    // set
RCC->AHB2SMENR &= ~RCC_AHB2SMENR_GPIODSMEN;   // clear
if (RCC->AHB2SMENR & RCC_AHB2SMENR_GPIODSMEN) { }  // test
```

## Related
- [[RCC_AHB2SMENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
