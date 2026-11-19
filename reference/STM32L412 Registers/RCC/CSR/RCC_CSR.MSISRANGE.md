---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 51d94616fa82
---
# RCC_CSR.MSISRANGE

**SI range after Standby mode**

| | |
|---|---|
| Register | [[RCC_CSR]] |
| Bits | `[11:8]` (4 bits) |
| Access | read-write |
| Reset value | `6` (`0x6`) |
| CMSIS macros | `RCC_CSR_MSISRANGE`, `RCC_CSR_MSISRANGE_Msk`, `RCC_CSR_MSISRANGE_Pos` |

## In C
```c
uint32_t v = (RCC->CSR & RCC_CSR_MSISRANGE_Msk) >> RCC_CSR_MSISRANGE_Pos;  // read
RCC->CSR = (RCC->CSR & ~RCC_CSR_MSISRANGE_Msk) | (new_value << RCC_CSR_MSISRANGE_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_MSI_GetRangeAfterStandby]], [[LL_RCC_MSI_SetRangeAfterStandby]]

## Related
- [[RCC_CSR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
