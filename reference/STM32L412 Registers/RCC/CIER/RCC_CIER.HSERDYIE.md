---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 48716dada308
---
# RCC_CIER.HSERDYIE

**HSE ready interrupt enable**

| | |
|---|---|
| Register | [[RCC_CIER]] |
| Bits | `[4]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CIER_HSERDYIE`, `RCC_CIER_HSERDYIE_Msk`, `RCC_CIER_HSERDYIE_Pos` |

## In C
```c
RCC->CIER |= RCC_CIER_HSERDYIE;    // set
RCC->CIER &= ~RCC_CIER_HSERDYIE;   // clear
if (RCC->CIER & RCC_CIER_HSERDYIE) { }  // test
```

## Driver functions that use it
[[LL_RCC_DisableIT_HSERDY]], [[LL_RCC_EnableIT_HSERDY]], [[LL_RCC_IsEnabledIT_HSERDY]]

## Related
- [[RCC_CIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
