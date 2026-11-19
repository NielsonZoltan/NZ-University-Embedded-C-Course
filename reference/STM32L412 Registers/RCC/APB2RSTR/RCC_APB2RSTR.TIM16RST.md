---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 2762c869ad5d
---
# RCC_APB2RSTR.TIM16RST

**TIM16 timer reset**

| | |
|---|---|
| Register | [[RCC_APB2RSTR]] |
| Bits | `[17]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB2RSTR_TIM16RST`, `RCC_APB2RSTR_TIM16RST_Msk`, `RCC_APB2RSTR_TIM16RST_Pos` |

## In C
```c
RCC->APB2RSTR |= RCC_APB2RSTR_TIM16RST;    // set
RCC->APB2RSTR &= ~RCC_APB2RSTR_TIM16RST;   // clear
if (RCC->APB2RSTR & RCC_APB2RSTR_TIM16RST) { }  // test
```

## Related
- [[RCC_APB2RSTR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
