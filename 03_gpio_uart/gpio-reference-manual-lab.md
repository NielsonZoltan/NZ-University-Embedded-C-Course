# Configure GPIO from the reference manual

Make the NUCLEO-L412KB's green user LED LD3 start off, then alternate on and off every 500 ms. Use PB3 as a push-pull output with no internal pull and low output speed. First configure it with register writes in C. Then generate the same configuration with CubeMX and explain how the two versions reach the same state.

Use a NUCLEO-L412KB, a USB data cable, and STM32CubeIDE with STM32CubeL4 firmware support. LD3 is already on the board.

## 1. Identify the pin and predict the register state

1. Find LD3 in the LEDs section and D13 in the NUCLEO-L412KB connector table. Record the MCU pin name, physical package pin number, and which logic level lights LD3. [UM1956, §§7.5 and 7.11](https://www.st.com/resource/en/user_manual/dm00231744.pdf)
2. Cross-check PB3 in the STM32L412KB 32-pin package column of the datasheet's pin definitions table. Record its pin type and function after reset. Explain what using PB3 as GPIO means for trace. [STM32L412xx datasheet DS12469, “Pinouts and pin description”](https://www.st.com/resource/en/datasheet/stm32l412kb.pdf)
3. Find the port clock enable in RCC and the pin's fields in the GPIO register descriptions. Before writing code or generating a PB3 configuration, fill in the prediction columns below. Record each field's bit range and its mask in hex. Include the resulting field value and the shifted value a register write needs. For the GPIO fields, use the GPIOB reset values when looking up the starting state. [RM0394, §6.4.16 and §§8.5.1–8.5.7](https://www.st.com/resource/en/reference_manual/rm0394-stm32l41xxx42xxx43xxx44xxx45xxx46xxx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf#page=223)

| Register | Field and bits | Mask | Reset value | Predicted after init | Manual readback | CubeMX readback |
|---|---|---|---|---|---|---|
| `RCC_AHB2ENR` | | | | | | |
| `GPIOB_MODER` | | | | | | |
| `GPIOB_OTYPER` | | | | | | |
| `GPIOB_OSPEEDR` | | | | | | |
| `GPIOB_PUPDR` | | | | | | |
| `GPIOB_ODR` | | | | | | |

Also predict the two values to write to `GPIOB_BSRR` to set and clear PB3. For each write, predict the output latch bit, pin logic level, and LD3 state. Give the time between transitions and the time between two rising edges.

## 2. Configure PB3 by hand

1. Create a separate CubeIDE project for NUCLEO-L412KB and decline initialization of the board peripherals with default settings. If the board preset assigns PB3, clear that assignment before generating the scaffold. Leave unused pins unconfigured and trace disabled. The onboard debugger can use SWD while PB3 is GPIO.
2. Write an initialization function using the CMSIS device header and your predictions. It should enable the port clock, set the output type, speed and pulls, preload the output latch low, and switch PB3 to output mode. Preserve the fields for the other pins. Use your function after the generated initialization in `USER CODE BEGIN 2`. Keep any custom function definitions in a user section such as `USER CODE BEGIN 0`.
3. Adapt the timing from the [existing blink example](examples/blink_led.c). In the main loop, wait 500 ms, set PB3, wait 500 ms, then clear PB3. Use `BSRR` for the GPIO writes and keep `HAL_Delay(500)` for timing.
4. Follow the halt-at-`main` and single-pin checks in [First Bring-Up with a Debugger](../concepts/23%20Debugging%20and%20Testing/First%20Bring-Up%20with%20a%20Debugger.md). Reset and step over your init. Before entering the blink loop, inspect the fields in the peripheral register view and fill in the manual readback column. Use the output data register to check the latch after each set or clear. Then resume and check the blink period over several cycles by watching LD3, or measure it at D13 with a scope or logic analyzer if available.

## 3. Compare with CubeMX

1. In a second project for the same board, configure PB3 as `GPIO_Output`, push-pull, no pull, low speed, and initial output level Low. Use HAL generation and leave trace disabled. Generate code and find `MX_GPIO_Init()` in `main.c` or `gpio.c`. [STM32CubeMX user manual UM1718, GPIO configuration](https://www.st.com/resource/en/user_manual/um1718-stm32cubemx-description-stmicroelectronics.pdf)
2. Trace the GPIO clock enable, output-level write, and pin initialization into the HAL macro and functions. Match each to the fields in your table. Record which call sets the output latch and where it happens relative to switching the pin to output mode.
3. Use the same blink loop from your manual project. Build and run this version, halt immediately after `MX_GPIO_Init()`, and fill in the CubeMX readback column. Compare the selected fields and LED behavior across both builds. Other bits in the same registers can reflect unrelated pin setup.

## Pass condition

Show the pin and document citations, completed prediction and readback table, and the source lines that map CubeMX's calls to the same fields. The masked register values must agree across your prediction and both builds after initialization. In both builds LD3 must start off after init, turn on and off at the predicted levels, and blink with about 500 ms between transitions and a 1 s full period when running freely. Explain and correct any mismatch before calling the lab done.

After checking your work, open the [worked solution](gpio-reference-manual-solution.md).
