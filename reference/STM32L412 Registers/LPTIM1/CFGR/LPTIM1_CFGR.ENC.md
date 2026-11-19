---
tags: [reference, bitfield, stm32l412, lptim]
status: stub
gen: eb0d413ddd88
---
# LPTIM1_CFGR.ENC

**Encoder mode enable**

| | |
|---|---|
| Register | [[LPTIM1_CFGR]] |
| Bits | `[24]` (1 bit) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `LPTIM_CFGR_ENC`, `LPTIM_CFGR_ENC_Msk`, `LPTIM_CFGR_ENC_Pos` |

## In C
```c
LPTIM1->CFGR |= LPTIM_CFGR_ENC;    // set
LPTIM1->CFGR &= ~LPTIM_CFGR_ENC;   // clear
if (LPTIM1->CFGR & LPTIM_CFGR_ENC) { }  // test
```

## Driver functions that use it
[[LL_LPTIM_DisableEncoderMode]], [[LL_LPTIM_EnableEncoderMode]], [[LL_LPTIM_IsEnabledEncoderMode]]

## Related
- [[LPTIM1_CFGR]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
