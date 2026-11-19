---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: c7a9cf574565
---
# RCC_APB2ENR.TIM15EN

**TIM15 timer clock enable**

| | |
|---|---|
| Register | [[RCC_APB2ENR]] |
| Bits | `[16]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB2ENR_TIM15EN`, `RCC_APB2ENR_TIM15EN_Msk`, `RCC_APB2ENR_TIM15EN_Pos` |

## In C
```c
RCC->APB2ENR |= RCC_APB2ENR_TIM15EN;    // set
RCC->APB2ENR &= ~RCC_APB2ENR_TIM15EN;   // clear
if (RCC->APB2ENR & RCC_APB2ENR_TIM15EN) { }  // test
```

## Related
- [[RCC_APB2ENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
