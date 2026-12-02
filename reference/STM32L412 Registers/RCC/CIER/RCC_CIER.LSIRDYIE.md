---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 34ec16864daa
---
# RCC_CIER.LSIRDYIE

**LSI ready interrupt enable**

| | |
|---|---|
| Register | [[RCC_CIER]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CIER_LSIRDYIE`, `RCC_CIER_LSIRDYIE_Msk`, `RCC_CIER_LSIRDYIE_Pos` |

## In C
```c
RCC->CIER |= RCC_CIER_LSIRDYIE;    // set
RCC->CIER &= ~RCC_CIER_LSIRDYIE;   // clear
if (RCC->CIER & RCC_CIER_LSIRDYIE) { }  // test
```

## Driver functions that use it
[[LL_RCC_DisableIT_LSIRDY]], [[LL_RCC_EnableIT_LSIRDY]], [[LL_RCC_IsEnabledIT_LSIRDY]]

## Related
- [[RCC_CIER]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
