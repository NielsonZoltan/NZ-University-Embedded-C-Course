---
tags: [reference, function, ll, module-system]
status: stub
gen: 9c4ff75bd03b
---
# LL_SYSCFG_EnableSRAM2Erase

**Enable SRAM2 Erase (starts a hardware SRAM2 erase operation. This bit is automatically cleared at the end of the SRAM2 erase operation.)**

```c
void LL_SYSCFG_EnableSRAM2Erase(void);
```

## Returns
None

## Notes from ST
- This bit is write-protected: setting this bit is possible only after the correct key sequence is written in the SYSCFG_SKR register as described in the Reference Manual.

## Registers it touches
- `SYSCFG_SCSR` `SRAM2ER`

## Related
- [[LL SYSTEM Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_system.h`
