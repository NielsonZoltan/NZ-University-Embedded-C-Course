---
tags: [reference, bitfield, stm32l412, syscfg]
status: stub
gen: dfb9b01119f8
---
# SYSCFG_MEMRMP.MEM_MODE

**Memory mapping selection**

| | |
|---|---|
| Register | [[SYSCFG_MEMRMP]] |
| Bits | `[2:0]` (3 bits) |
| Access | read-write |
| Reset value | `0` (`0x0`) |
| CMSIS macros | `SYSCFG_MEMRMP_MEM_MODE`, `SYSCFG_MEMRMP_MEM_MODE_Msk`, `SYSCFG_MEMRMP_MEM_MODE_Pos` |

## In C
```c
uint32_t v = (SYSCFG->MEMRMP & SYSCFG_MEMRMP_MEM_MODE_Msk) >> SYSCFG_MEMRMP_MEM_MODE_Pos;  // read
SYSCFG->MEMRMP = (SYSCFG->MEMRMP & ~SYSCFG_MEMRMP_MEM_MODE_Msk) | (new_value << SYSCFG_MEMRMP_MEM_MODE_Pos);  // write
```

## Related
- [[SYSCFG_MEMRMP]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
- CMSIS device header `stm32l412xx.h` (STMicroelectronics/cmsis_device_l4)
