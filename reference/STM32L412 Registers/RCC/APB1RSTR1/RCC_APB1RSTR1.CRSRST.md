---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: a1b5e8d41e4d
---
# RCC_APB1RSTR1.CRSRST

**CRS reset**

| | |
|---|---|
| Register | [[RCC_APB1RSTR1]] |
| Bits | `[24]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB1RSTR1_CRSRST`, `RCC_APB1RSTR1_CRSRST_Msk`, `RCC_APB1RSTR1_CRSRST_Pos` |

## In C
```c
RCC->APB1RSTR1 |= RCC_APB1RSTR1_CRSRST;    // set
RCC->APB1RSTR1 &= ~RCC_APB1RSTR1_CRSRST;   // clear
if (RCC->APB1RSTR1 & RCC_APB1RSTR1_CRSRST) { }  // test
```

## Related
- [[RCC_APB1RSTR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
