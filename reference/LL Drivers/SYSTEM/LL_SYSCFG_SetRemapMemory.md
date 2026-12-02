---
tags: [reference, function, ll, module-system]
status: stub
gen: cc8d0514bdb7
---
# LL_SYSCFG_SetRemapMemory

**Set memory mapping at address 0x00000000**

```c
void LL_SYSCFG_SetRemapMemory(uint32_t Memory);
```

## Parameters
- `Memory`: This parameter can be one of the following values: LL_SYSCFG_REMAP_FLASH LL_SYSCFG_REMAP_SYSTEMFLASH LL_SYSCFG_REMAP_SRAM LL_SYSCFG_REMAP_FMC (*) LL_SYSCFG_REMAP_QUADSPI (*) value not defined in all devices

## Returns
None

## Registers it touches
- `SYSCFG_MEMRMP` `MEM_MODE`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
