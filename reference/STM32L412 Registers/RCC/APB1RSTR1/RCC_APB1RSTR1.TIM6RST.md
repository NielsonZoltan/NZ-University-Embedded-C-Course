---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 4528d26ed403
---
# RCC_APB1RSTR1.TIM6RST

**TIM6 timer reset**

| | |
|---|---|
| Register | [[RCC_APB1RSTR1]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB1RSTR1_TIM6RST`, `RCC_APB1RSTR1_TIM6RST_Msk`, `RCC_APB1RSTR1_TIM6RST_Pos` |

## In C
```c
RCC->APB1RSTR1 |= RCC_APB1RSTR1_TIM6RST;    // set
RCC->APB1RSTR1 &= ~RCC_APB1RSTR1_TIM6RST;   // clear
if (RCC->APB1RSTR1 & RCC_APB1RSTR1_TIM6RST) { }  // test
```

## Related
- [[RCC_APB1RSTR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
