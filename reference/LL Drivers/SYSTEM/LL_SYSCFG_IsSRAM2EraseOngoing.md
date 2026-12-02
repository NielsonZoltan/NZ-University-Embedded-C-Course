---
tags: [reference, function, ll, module-system]
status: stub
gen: cfd5b886b856
---
# LL_SYSCFG_IsSRAM2EraseOngoing

**Check if SRAM2 erase operation is on going**

```c
uint32_t LL_SYSCFG_IsSRAM2EraseOngoing(void);
```

## Returns
State of bit (1 or 0).

## Registers it touches
- `SYSCFG_SCSR` `SRAM2BSY`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
