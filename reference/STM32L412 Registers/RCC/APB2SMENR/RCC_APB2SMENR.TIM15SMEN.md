---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: f24b6fe519eb
---
# RCC_APB2SMENR.TIM15SMEN

**TIM15 timer clocks enable during Sleep and Stop modes**

| | |
|---|---|
| Register | [[RCC_APB2SMENR]] |
| Bits | `[16]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RCC_APB2SMENR_TIM15SMEN`, `RCC_APB2SMENR_TIM15SMEN_Msk`, `RCC_APB2SMENR_TIM15SMEN_Pos` |

## In C
```c
RCC->APB2SMENR |= RCC_APB2SMENR_TIM15SMEN;    // set
RCC->APB2SMENR &= ~RCC_APB2SMENR_TIM15SMEN;   // clear
if (RCC->APB2SMENR & RCC_APB2SMENR_TIM15SMEN) { }  // test
```

## Related
- [[RCC_APB2SMENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
