---
tags: [reference, function, ll, module-system]
status: stub
gen: 647252d686f3
---
# LL_SYSCFG_EnableSRAM2PageWRP_32_63

**Enable SRAM2 page write protection for Pages in range 32 to 63**

```c
void LL_SYSCFG_EnableSRAM2PageWRP_32_63(uint32_t SRAM2WRP);
```

## Parameters
- `SRAM2WRP`: This parameter can be a combination of the following values: LL_SYSCFG_SRAM2WRP_PAGE32 (*) LL_SYSCFG_SRAM2WRP_PAGE33 (*) LL_SYSCFG_SRAM2WRP_PAGE34 (*) LL_SYSCFG_SRAM2WRP_PAGE35 (*) LL_SYSCFG_SRAM2WRP_PAGE36 (*) LL_SYSCFG_SRAM2WRP_PAGE37 (*) LL_SYSCFG_SRAM2WRP_PAGE38 (*) LL_SYSCFG_SRAM2WRP_PAGE39 (*) LL_SYSCFG_SRAM2WRP_PAGE40 (*) LL_SYSCFG_SRAM2WRP_PAGE41 (*) LL_SYSCFG_SRAM2WRP_PAGE42 (*) LL_SYSCFG_SRAM2WRP_PAGE43 (*) LL_SYSCFG_SRAM2WRP_PAGE44 (*) LL_SYSCFG_SRAM2WRP_PAGE45 (*) LL_SYSCFG_SRAM2WRP_PAGE46 (*) LL_SYSCFG_SRAM2WRP_PAGE47 (*) LL_SYSCFG_SRAM2WRP_PAGE48 (*) LL_SYSCFG_SRAM2WRP_PAGE49 (*) LL_SYSCFG_SRAM2WRP_PAGE50 (*) LL_SYSCFG_SRAM2WRP_PAGE51 (*) LL_SYSCFG_SRAM2WRP_PAGE52 (*) LL_SYSCFG_SRAM2WRP_PAGE53 (*) LL_SYSCFG_SRAM2WRP_PAGE54 (*) LL_SYSCFG_SRAM2WRP_PAGE55 (*) LL_SYSCFG_SRAM2WRP_PAGE56 (*) LL_SYSCFG_SRAM2WRP_PAGE57 (*) LL_SYSCFG_SRAM2WRP_PAGE58 (*) LL_SYSCFG_SRAM2WRP_PAGE59 (*) LL_SYSCFG_SRAM2WRP_PAGE60 (*) LL_SYSCFG_SRAM2WRP_PAGE61 (*) LL_SYSCFG_SRAM2WRP_PAGE62 (*) LL_SYSCFG_SRAM2WRP_PAGE63 (*) (*) value not defined in all devices

## Returns
None

## Notes from ST
- Write protection is cleared only by a system reset

## Registers it touches
- `SYSCFG_SWPR2` `PxWP`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
