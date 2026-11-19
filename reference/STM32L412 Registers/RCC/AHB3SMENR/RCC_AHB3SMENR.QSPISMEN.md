---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 6988b182ad41
---
# RCC_AHB3SMENR.QSPISMEN

**QSPISMEN**

| | |
|---|---|
| Register | [[RCC_AHB3SMENR]] |
| Bits | `[8]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RCC_AHB3SMENR_QSPISMEN`, `RCC_AHB3SMENR_QSPISMEN_Msk`, `RCC_AHB3SMENR_QSPISMEN_Pos` |

## In C
```c
RCC->AHB3SMENR |= RCC_AHB3SMENR_QSPISMEN;    // set
RCC->AHB3SMENR &= ~RCC_AHB3SMENR_QSPISMEN;   // clear
if (RCC->AHB3SMENR & RCC_AHB3SMENR_QSPISMEN) { }  // test
```

## Related
- [[RCC_AHB3SMENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
