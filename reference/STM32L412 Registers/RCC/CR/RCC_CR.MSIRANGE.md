---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 6c964d7ba0c1
---
# RCC_CR.MSIRANGE

**MSI clock ranges**

| | |
|---|---|
| Register | [[RCC_CR]] |
| Bits | `[7:4]` (4 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CR_MSIRANGE`, `RCC_CR_MSIRANGE_Msk`, `RCC_CR_MSIRANGE_Pos` |

## In C
```c
uint32_t v = (RCC->CR & RCC_CR_MSIRANGE_Msk) >> RCC_CR_MSIRANGE_Pos;  // read
RCC->CR = (RCC->CR & ~RCC_CR_MSIRANGE_Msk) | (new_value << RCC_CR_MSIRANGE_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_MSI_GetRange]], [[LL_RCC_MSI_SetRange]]

## Related
- [[RCC_CR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
