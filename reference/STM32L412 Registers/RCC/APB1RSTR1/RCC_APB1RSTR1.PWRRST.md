---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 25e8ad28b7fb
---
# RCC_APB1RSTR1.PWRRST

**Power interface reset**

| | |
|---|---|
| Register | [[RCC_APB1RSTR1]] |
| Bits | `[28]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB1RSTR1_PWRRST`, `RCC_APB1RSTR1_PWRRST_Msk`, `RCC_APB1RSTR1_PWRRST_Pos` |

## In C
```c
RCC->APB1RSTR1 |= RCC_APB1RSTR1_PWRRST;    // set
RCC->APB1RSTR1 &= ~RCC_APB1RSTR1_PWRRST;   // clear
if (RCC->APB1RSTR1 & RCC_APB1RSTR1_PWRRST) { }  // test
```

## Related
- [[RCC_APB1RSTR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
