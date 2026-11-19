---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 900a3344c8f6
---
# RCC_CSR.PINRSTF

**Pin reset flag**

| | |
|---|---|
| Register | [[RCC_CSR]] |
| Bits | `[26]` (1 bit) |
| Access | read-only |
| Reset value | `1` (`0x1`) |
| CMSIS macros | `RCC_CSR_PINRSTF`, `RCC_CSR_PINRSTF_Msk`, `RCC_CSR_PINRSTF_Pos` |

## In C
```c
RCC->CSR |= RCC_CSR_PINRSTF;    // set
RCC->CSR &= ~RCC_CSR_PINRSTF;   // clear
if (RCC->CSR & RCC_CSR_PINRSTF) { }  // test
```

## Driver functions that use it
[[LL_RCC_IsActiveFlag_PINRST]]

## Related
- [[RCC_CSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
