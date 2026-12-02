---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 6bf4fa7d3f81
---
# PWR_CR2.PLS

**Power voltage detector level selection**

| | |
|---|---|
| Register | [[PWR_CR2]] |
| Bits | `[3:1]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_CR2_PLS`, `PWR_CR2_PLS_Msk`, `PWR_CR2_PLS_Pos` |

## In C
```c
uint32_t v = (PWR->CR2 & PWR_CR2_PLS_Msk) >> PWR_CR2_PLS_Pos;  // read
PWR->CR2 = (PWR->CR2 & ~PWR_CR2_PLS_Msk) | (new_value << PWR_CR2_PLS_Pos);  // write
```

## Driver functions that use it
[[LL_PWR_GetPVDLevel]], [[LL_PWR_SetPVDLevel]]

## Related
- [[PWR_CR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
