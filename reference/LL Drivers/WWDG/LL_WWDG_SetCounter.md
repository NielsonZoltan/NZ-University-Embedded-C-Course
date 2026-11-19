---
tags: [reference, function, ll, module-wwdg]
status: stub
gen: e342e7784159
---
# LL_WWDG_SetCounter

**Set the Watchdog counter value to provided value (7-bits T[6:0])**

```c
void LL_WWDG_SetCounter(WWDG_TypeDef *WWDGx, uint32_t Counter);
```

## Parameters
- `WWDGx`: WWDG Instance
- `Counter`: 0..0x7F (7 bit counter value)

## Returns
None

## Notes from ST
- When writing to the WWDG_CR register, always write 1 in the MSB b6 to avoid generating an immediate reset This counter is decremented every (4096 x 2expWDGTB) PCLK cycles A reset is produced when it rolls over from 0x40 to 0x3F (bit T6 becomes cleared) Setting the counter lower then 0x40 causes an immediate reset (if WWDG enabled)

## Registers it touches
- [[WWDG_CR.T]] (`CR` `T`)

## Related
- [[LL WWDG Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_ll_wwdg.h`
