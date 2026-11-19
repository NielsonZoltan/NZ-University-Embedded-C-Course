---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 9231580d9b13
---
# RCC_APB1RSTR2.LPTIM2RST

**Low-power timer 2 reset**

| | |
|---|---|
| Register | [[RCC_APB1RSTR2]] |
| Bits | `[5]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_APB1RSTR2_LPTIM2RST`, `RCC_APB1RSTR2_LPTIM2RST_Msk`, `RCC_APB1RSTR2_LPTIM2RST_Pos` |

## In C
```c
RCC->APB1RSTR2 |= RCC_APB1RSTR2_LPTIM2RST;    // set
RCC->APB1RSTR2 &= ~RCC_APB1RSTR2_LPTIM2RST;   // clear
if (RCC->APB1RSTR2 & RCC_APB1RSTR2_LPTIM2RST) { }  // test
```

## Driver functions that use it
[[LL_APB1_GRP2_ForceReset]], [[LL_APB1_GRP2_ReleaseReset]]

## Related
- [[RCC_APB1RSTR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
