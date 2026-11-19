---
tags: [reference, bitfield, stm32l412, rcc]
status: stub
gen: 81fd8ed166c2
---
# RCC_BDCR.LSEDRV

**SE oscillator drive capability**

| | |
|---|---|
| Register | [[RCC_BDCR]] |
| Bits | `[4:3]` (2 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `RCC_BDCR_LSEDRV`, `RCC_BDCR_LSEDRV_Msk`, `RCC_BDCR_LSEDRV_Pos` |

## In C
```c
uint32_t v = (RCC->BDCR & RCC_BDCR_LSEDRV_Msk) >> RCC_BDCR_LSEDRV_Pos;  // read
RCC->BDCR = (RCC->BDCR & ~RCC_BDCR_LSEDRV_Msk) | (new_value << RCC_BDCR_LSEDRV_Pos);  // write
```

## Driver functions that use it
[[LL_RCC_LSE_GetDriveCapability]], [[LL_RCC_LSE_SetDriveCapability]]

## Related
- [[RCC_BDCR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
