---
tags: [reference, register, stm32l412, exti]
status: stub
gen: f248d62bc9aa
---
# EXTI_FTSR1

**Falling Trigger selection register**

| | |
|---|---|
| Peripheral | [[STM32L412 EXTI|EXTI]] |
| Offset | `0x00C` |
| Address | EXTI: `0x4001040C` |
| Reset value | `0x00000000` |
| Access | read-write |
| In C (CMSIS) | `EXTI->FTSR1` |

## Bit fields
| Bits | Field | Access | Description |
|---|---|---|---|
| [22] | [[EXTI_FTSR1.TR22|TR22]] | read-write | Falling trigger event configuration of line 22 |
| [21] | [[EXTI_FTSR1.TR21|TR21]] | read-write | Falling trigger event configuration of line 21 |
| [20] | [[EXTI_FTSR1.TR20|TR20]] | read-write | Falling trigger event configuration of line 20 |
| [19] | [[EXTI_FTSR1.TR19|TR19]] | read-write | Falling trigger event configuration of line 19 |
| [18] | [[EXTI_FTSR1.TR18|TR18]] | read-write | Falling trigger event configuration of line 18 |
| [16] | [[EXTI_FTSR1.TR16|TR16]] | read-write | Falling trigger event configuration of line 16 |
| [15] | [[EXTI_FTSR1.TR15|TR15]] | read-write | Falling trigger event configuration of line 15 |
| [14] | [[EXTI_FTSR1.TR14|TR14]] | read-write | Falling trigger event configuration of line 14 |
| [13] | [[EXTI_FTSR1.TR13|TR13]] | read-write | Falling trigger event configuration of line 13 |
| [12] | [[EXTI_FTSR1.TR12|TR12]] | read-write | Falling trigger event configuration of line 12 |
| [11] | [[EXTI_FTSR1.TR11|TR11]] | read-write | Falling trigger event configuration of line 11 |
| [10] | [[EXTI_FTSR1.TR10|TR10]] | read-write | Falling trigger event configuration of line 10 |
| [9] | [[EXTI_FTSR1.TR9|TR9]] | read-write | Falling trigger event configuration of line 9 |
| [8] | [[EXTI_FTSR1.TR8|TR8]] | read-write | Falling trigger event configuration of line 8 |
| [7] | [[EXTI_FTSR1.TR7|TR7]] | read-write | Falling trigger event configuration of line 7 |
| [6] | [[EXTI_FTSR1.TR6|TR6]] | read-write | Falling trigger event configuration of line 6 |
| [5] | [[EXTI_FTSR1.TR5|TR5]] | read-write | Falling trigger event configuration of line 5 |
| [4] | [[EXTI_FTSR1.TR4|TR4]] | read-write | Falling trigger event configuration of line 4 |
| [3] | [[EXTI_FTSR1.TR3|TR3]] | read-write | Falling trigger event configuration of line 3 |
| [2] | [[EXTI_FTSR1.TR2|TR2]] | read-write | Falling trigger event configuration of line 2 |
| [1] | [[EXTI_FTSR1.TR1|TR1]] | read-write | Falling trigger event configuration of line 1 |
| [0] | [[EXTI_FTSR1.TR0|TR0]] | read-write | Falling trigger event configuration of line 0 |

## Driver functions that use it
[[LL_EXTI_DisableFallingTrig_0_31]], [[LL_EXTI_EnableFallingTrig_0_31]], [[LL_EXTI_IsEnabledFallingTrig_0_31]]

## Related
- [[STM32L412 EXTI]]

## My notes


## Sources
- `STM32L412.svd` (STM32CubeIDE device database); RM0394 (STM32L41xxx/42xxx/43xxx/44xxx/45xxx/46xxx reference manual)
