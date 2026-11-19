---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 6b6b076dfa01
---
# RCC_APB1SMENR1.OPAMPSMEN

**OPAMP interface clocks enable during Sleep and Stop modes**

| | |
|---|---|
| Register | [[RCC_APB1SMENR1]] |
| Bits | `[30]` (1 bit) |
| Access | read-write |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RCC_APB1SMENR1_OPAMPSMEN`, `RCC_APB1SMENR1_OPAMPSMEN_Msk`, `RCC_APB1SMENR1_OPAMPSMEN_Pos` |

## In C
```c
RCC->APB1SMENR1 |= RCC_APB1SMENR1_OPAMPSMEN;    // set
RCC->APB1SMENR1 &= ~RCC_APB1SMENR1_OPAMPSMEN;   // clear
if (RCC->APB1SMENR1 & RCC_APB1SMENR1_OPAMPSMEN) { }  // test
```

## Related
- [[RCC_APB1SMENR1]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
