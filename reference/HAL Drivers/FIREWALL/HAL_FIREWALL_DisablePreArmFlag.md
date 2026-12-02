---
tags: [reference, function, hal, module-firewall]
status: stub
gen: 8ae08da515b3
---
# HAL_FIREWALL_DisablePreArmFlag

**Disable FIREWALL pre arm.**

```c
void HAL_FIREWALL_DisablePreArmFlag(void);
```

## Returns
None

## Notes from ST
- When FPA bit is reset, any code executed outside the protected segment when the Firewall is opened will generate a system reset.
- This API provides the same service as __HAL_FIREWALL_PREARM_DISABLE() macro but can't be executed inside a code area protected by the Firewall.
- When the Firewall is disabled, user can resort to HAL_FIREWALL_EnablePreArmFlag() API any time.
- When the Firewall is enabled and NVDSL register is equal to 0 (that is, when the non volatile data segment is not defined), ** this API can be executed when the Firewall is closed ** when the Firewall is opened, user should resort to __HAL_FIREWALL_PREARM_DISABLE() macro instead
- When the Firewall is enabled and NVDSL register is different from 0 (that is, when the non volatile data segment is defined) ** FW_CR register can be accessed only when the Firewall is opened: user should resort to __HAL_FIREWALL_PREARM_DISABLE() macro instead.

## Related
- [[HAL FIREWALL Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_firewall.c`
