---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 2289c44aa8bd
---
# RCC_CSR.LSION

**LSI oscillator enable**

| | |
|---|---|
| Register | [[RCC_CSR]] |
| Bits | `[0]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_CSR_LSION`, `RCC_CSR_LSION_Msk`, `RCC_CSR_LSION_Pos` |

## In C
```c
RCC->CSR |= RCC_CSR_LSION;    // set
RCC->CSR &= ~RCC_CSR_LSION;   // clear
if (RCC->CSR & RCC_CSR_LSION) { }  // test
```

## Driver functions that use it
[[LL_RCC_LSI_Disable]], [[LL_RCC_LSI_Enable]]

## Related
- [[RCC_CSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
