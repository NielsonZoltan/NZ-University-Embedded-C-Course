---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 4b21dda0e1ef
---
# RCC_APB2SMENR.TIM16SMEN

**TIM16 timer clocks enable during Sleep and Stop modes**

| | |
|---|---|
| Register | [[RCC_APB2SMENR]] |
| Bits | `[17]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB2SMENR_TIM16SMEN`, `RCC_APB2SMENR_TIM16SMEN_Msk`, `RCC_APB2SMENR_TIM16SMEN_Pos` |

## In C
```c
RCC->APB2SMENR |= RCC_APB2SMENR_TIM16SMEN;    // set
RCC->APB2SMENR &= ~RCC_APB2SMENR_TIM16SMEN;   // clear
if (RCC->APB2SMENR & RCC_APB2SMENR_TIM16SMEN) { }  // test
```

## Related
- [[RCC_APB2SMENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
