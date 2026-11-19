---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: f246a388148a
---
# RCC_CR.HSIASFS

**HSI automatic start from Stop**

| | |
|---|---|
| Register | [[RCC_CR]] |
| Bits | `[11]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CR_HSIASFS`, `RCC_CR_HSIASFS_Msk`, `RCC_CR_HSIASFS_Pos` |

## In C
```c
RCC->CR |= RCC_CR_HSIASFS;    // set
RCC->CR &= ~RCC_CR_HSIASFS;   // clear
if (RCC->CR & RCC_CR_HSIASFS) { }  // test
```

## Driver functions that use it
[[LL_RCC_HSI_DisableAutoFromStop]], [[LL_RCC_HSI_EnableAutoFromStop]]

## Related
- [[RCC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
