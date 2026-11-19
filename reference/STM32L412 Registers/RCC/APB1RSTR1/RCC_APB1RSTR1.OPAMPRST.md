---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 127fb8fb21a1
---
# RCC_APB1RSTR1.OPAMPRST

**OPAMP interface reset**

| | |
|---|---|
| Register | [[RCC_APB1RSTR1]] |
| Bits | `[30]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB1RSTR1_OPAMPRST`, `RCC_APB1RSTR1_OPAMPRST_Msk`, `RCC_APB1RSTR1_OPAMPRST_Pos` |

## In C
```c
RCC->APB1RSTR1 |= RCC_APB1RSTR1_OPAMPRST;    // set
RCC->APB1RSTR1 &= ~RCC_APB1RSTR1_OPAMPRST;   // clear
if (RCC->APB1RSTR1 & RCC_APB1RSTR1_OPAMPRST) { }  // test
```

## Related
- [[RCC_APB1RSTR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
