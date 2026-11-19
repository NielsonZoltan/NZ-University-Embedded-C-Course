---
tags: [reference, function, hal, module-opamp]
status: stub
gen: b17dee8876aa
---
# HAL_OPAMP_Lock

**Lock the selected OPAMP configuration.**

```c
HAL_StatusTypeDef HAL_OPAMP_Lock(OPAMP_HandleTypeDef *hopamp);
```

## Parameters
- `hopamp`: OPAMP handle

## Returns
HAL status

## Notes from ST
- On STM32L4, HAL OPAMP lock is software lock only (in contrast of hardware lock available on some other STM32 devices).

## Related
- [[HAL OPAMP Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_opamp.c`
