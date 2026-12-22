# Worked solution for the GPIO reference-manual lab

On the NUCLEO-L412KB, LD3 is active high on PB3. D13 is CN4 pin 15, while PB3 is pin 26 of the STM32L412KB's 32-pin package. The datasheet lists PB3 as an I/O with the reset function JTDO/TRACESWO. Driving LD3 uses PB3 as GPIO, so keep SWO trace off. SWD uses PA13 and PA14. [UM1956, §§7.5 and 7.11](https://www.st.com/resource/en/user_manual/dm00231744.pdf) · [DS12469, STM32L412xx pin definitions](https://www.st.com/resource/en/datasheet/stm32l412kb.pdf#page=63)

## Register predictions

The expected readbacks below show only the selected field. AND each register readback with its mask before comparing. [RM0394, §6.4.16 and §§8.5.1–8.5.7](https://www.st.com/resource/en/reference_manual/rm0394-stm32l41xxx42xxx43xxx44xxx45xxx46xxx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf#page=223)

| Register field | Bits | Mask | Field at reset | Field after init | Masked readback after init |
|---|---|---|---|---|---|
| `RCC_AHB2ENR.GPIOBEN` | 1 | `0x00000002` | `0` | `1` | `0x00000002` |
| `GPIOB_MODER.MODE3` | 7:6 | `0x000000C0` | `10` (alternate function) | `01` (output) | `0x00000040` |
| `GPIOB_OTYPER.OT3` | 3 | `0x00000008` | `0` | `0` (push-pull) | `0x00000000` |
| `GPIOB_OSPEEDR.OSPEED3` | 7:6 | `0x000000C0` | `00` | `00` (low) | `0x00000000` |
| `GPIOB_PUPDR.PUPD3` | 7:6 | `0x000000C0` | `00` | `00` (no pull) | `0x00000000` |
| `GPIOB_ODR.OD3` | 3 | `0x00000008` | `0` | `0` (low) | `0x00000000` |

PB3 occupies bits 7:6 in each two-bit-per-pin register because the shift is `2 * 3`. If all other `MODER` bits are still at their reset values, `GPIOB_MODER` goes from `0xFFFFFEBF` to `0xFFFFFE7F`. The two-bit update clears both mode bits before writing `01`.

Write `0x00000008` to `BSRR` to set `ODR[3]`, driving PB3 high and lighting LD3. Write `0x00080000` to `BSRR` to clear `ODR[3]`, driving PB3 low and turning LD3 off. `BSRR` is a write command. Read `ODR` for the latch and use LD3 or a probe to observe the physical pin. The delay controls the blink period. Low output speed controls the transition slew rate.

## Register implementation

In the lab's HAL project, place this function in `USER CODE BEGIN 0` in `main.c`. The generated `main.h` brings in the CMSIS device definitions through the HAL headers.

```c
static void gpio_lab_init(void)
{
    const uint32_t pin = 1u << 3;
    const uint32_t field = 3u << (2u * 3u);
    const uint32_t output_mode = 1u << (2u * 3u);

    RCC->AHB2ENR |= RCC_AHB2ENR_GPIOBEN;
    (void)RCC->AHB2ENR;  // Read back the enable register before accessing GPIOB.

    GPIOB->OTYPER &= ~pin;
    GPIOB->OSPEEDR &= ~field;
    GPIOB->PUPDR &= ~field;
    GPIOB->BSRR = pin << 16u;
    GPIOB->MODER = (GPIOB->MODER & ~field) | output_mode;
}
```

Call `gpio_lab_init();` inside `USER CODE BEGIN 2`. Put this body in the generated `while (1)` loop's `USER CODE BEGIN 3` section. It uses the 500 ms half-period from the [Module 3 blink example](examples/blink_led.c).

```c
HAL_Delay(500);
GPIOB->BSRR = 1u << 3;
HAL_Delay(500);
GPIOB->BSRR = 1u << (16u + 3u);
```

The latch is already low when the output driver takes over. After init and before the first set, LD3 is off. With the core running, each half-cycle lasts about 500 ms and each full cycle lasts about 1 s.

## CubeMX comparison

Resolve any LED label macros in the generated `main.h` to GPIOB and pin 3. For HAL output, expect the following effects in `MX_GPIO_Init()`. Follow the functions into the project's STM32L4 HAL sources to see the register writes. [ST STM32L4 HAL GPIO implementation](https://github.com/STMicroelectronics/stm32l4xx-hal-driver/blob/master/Src/stm32l4xx_hal_gpio.c) · [ST STM32L4 HAL RCC macros](https://github.com/STMicroelectronics/stm32l4xx-hal-driver/blob/master/Inc/stm32l4xx_hal_rcc.h)

| Generated operation | Register effect for PB3 |
|---|---|
| `__HAL_RCC_GPIOB_CLK_ENABLE()` | Sets `AHB2ENR[1]` and reads back the enable bit. |
| `HAL_GPIO_WritePin(..., GPIO_PIN_RESET)` | The STM32L4 HAL writes bit 3 of `BRR`, which clears `ODR[3]` just as writing bit 19 of `BSRR` does. This happens before pin initialization. |
| `HAL_GPIO_Init(...)` with `GPIO_MODE_OUTPUT_PP`, `GPIO_NOPULL`, `GPIO_SPEED_FREQ_LOW` | Configures type, pull and speed and switches `MODER[7:6]` to output. |

At the end of either init, the masked fields should match the table. Using the same loop in both projects then produces the same high and low latch values and LD3 states. If the output latch changes in the debugger but LD3 stays off, first check that PB3 is in output mode and that you are watching the green user LED.
