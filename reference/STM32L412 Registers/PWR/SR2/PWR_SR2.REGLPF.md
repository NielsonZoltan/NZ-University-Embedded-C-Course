---
tags: [reference, bitfield, stm32l412, pwr]
status: stub
gen: 37ff33f516e6
---
# PWR_SR2.REGLPF

**Low-power regulator flag**

| | |
|---|---|
| Register | [[PWR_SR2]] |
| Bits | `[9]` (1 bit) |
| Access | read-only |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `PWR_SR2_REGLPF`, `PWR_SR2_REGLPF_Msk`, `PWR_SR2_REGLPF_Pos` |

## In C
```c
PWR->SR2 |= PWR_SR2_REGLPF;    // set
PWR->SR2 &= ~PWR_SR2_REGLPF;   // clear
if (PWR->SR2 & PWR_SR2_REGLPF) { }  // test
```

## Driver functions that use it
[[LL_PWR_IsActiveFlag_REGLPF]]

## Related
- [[PWR_SR2]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
