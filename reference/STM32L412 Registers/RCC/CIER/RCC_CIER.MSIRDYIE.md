---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 060a3b8da5f8
---
# RCC_CIER.MSIRDYIE

**MSI ready interrupt enable**

| | |
|---|---|
| Register | [[RCC_CIER]] |
| Bits | `[2]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CIER_MSIRDYIE`, `RCC_CIER_MSIRDYIE_Msk`, `RCC_CIER_MSIRDYIE_Pos` |

## In C
```c
RCC->CIER |= RCC_CIER_MSIRDYIE;    // set
RCC->CIER &= ~RCC_CIER_MSIRDYIE;   // clear
if (RCC->CIER & RCC_CIER_MSIRDYIE) { }  // test
```

## Driver functions that use it
[[LL_RCC_DisableIT_MSIRDY]], [[LL_RCC_EnableIT_MSIRDY]], [[LL_RCC_IsEnabledIT_MSIRDY]]

## Related
- [[RCC_CIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
