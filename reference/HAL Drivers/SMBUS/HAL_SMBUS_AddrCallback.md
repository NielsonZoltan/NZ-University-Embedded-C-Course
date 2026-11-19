---
tags: [reference, function, hal, module-smbus]
status: stub
gen: 40dc6773d599
---
# HAL_SMBUS_AddrCallback

**Slave Address Match callback.**

```c
void HAL_SMBUS_AddrCallback(SMBUS_HandleTypeDef *hsmbus, uint8_t TransferDirection, uint16_t AddrMatchCode);
```

## Parameters
- `hsmbus`: Pointer to a SMBUS_HandleTypeDef structure that contains the configuration information for the specified SMBUS.
- `TransferDirection`: Master request Transfer Direction (Write/Read)
- `AddrMatchCode`: Address Match Code

## Returns
None

## Related
- [[HAL SMBUS Driver]]

## My notes


## Sources
- ST `stm32l4xx-hal-driver` (github.com/STMicroelectronics/stm32l4xx-hal-driver), doxygen comments; UM1884 (STM32L4 HAL and LL drivers user manual); `stm32l4xx_hal_smbus.c`
