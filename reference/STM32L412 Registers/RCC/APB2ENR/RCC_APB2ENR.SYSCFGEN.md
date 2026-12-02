---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 183d3bec6ce9
---
# RCC_APB2ENR.SYSCFGEN

**SYSCFG clock enable**

| | |
|---|---|
| Register | [[RCC_APB2ENR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB2ENR_SYSCFGEN`, `RCC_APB2ENR_SYSCFGEN_Msk`, `RCC_APB2ENR_SYSCFGEN_Pos` |

## In C
```c
RCC->APB2ENR |= RCC_APB2ENR_SYSCFGEN;    // set
RCC->APB2ENR &= ~RCC_APB2ENR_SYSCFGEN;   // clear
if (RCC->APB2ENR & RCC_APB2ENR_SYSCFGEN) { }  // test
```

## Related
- [[RCC_APB2ENR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
