---
tags: [reference, function, ll, module-system]
status: stub
gen: 57820c09e8e1
---
# LL_SYSCFG_GetRemapMemory

**Get memory mapping at address 0x00000000**

```c
uint32_t LL_SYSCFG_GetRemapMemory(void);
```

## Returns
Returned value can be one of the following values: (*) value not defined in all devices

## Registers it touches
- `SYSCFG_MEMRMP` `MEM_MODE`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
