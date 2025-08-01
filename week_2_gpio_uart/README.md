# Week 2: STM32CubeIDE Setup, GPIO, and UART

Welcome to Week 2 of the NZ Embedded C Course. This week, you will work with STM32CubeIDE and the NUCLEO-32 STM32L412KB board to build real firmware, interact with GPIO, and send data over UART.

---

## 🛠️ Development Environment Setup

### STM32CubeIDE
- Open STM32CubeIDE.
- Create a new STM32 project:
  - Board Selector: `NUCLEO-L011K4`
  - Name: `week2_gpio_uart`
- Generate code using the `.ioc` GUI:
  - Enable an LED pin (e.g., `PB3`) as GPIO_Output
  - Enable USART2 in Async mode (TX only for now)

---

## ✅ Topics Covered

- STM32CubeIDE project structure
- GPIO output (LED toggle)
- GPIO input (button with interrupt)
- UART printf retargeting
- HAL library usage
- Debugger usage (breakpoints, step-through, registers)

---

## Tips and Tricks
- Your code goes in the `main.c` file
- If you don't put your code within the `/* USER CODE BEGIN */` and `/* USER CODE END */` they will get deleted the next time you generate code
- The function `HAL_GPIO_TogglePin()` Takes these arguments: `GPIOx` and `GPIO_PIN_x`. Here's an example `HAL_GPIO_TogglePin(GPIOA, GPIO_PIN_1);`

---

## 💡 Tasks

### Task 1: Blink LED on PB3
- In the `while` loop
- Use HAL function `HAL_GPIO_TogglePin()`
- Create a delay using `HAL_Delay(500)`

### Task 2: Toggle LED on Button Press
- Configure button pin (e.g., `PA12`) as GPIO_EXTI with falling edge detection and set it to pull-up
- Enable the EXI line interupt for your pin in NVIC settings
- Implement `HAL_GPIO_EXTI_Callback()` in `stm32l4xx_it.c`

### Task 3: Send UART Text
- Set the message with `char msg[] = ""`
- Use `HAL_UART_Transmit()` to send a message every second

---
<!-- 
## 💾 Git Instructions

```bash
cd students/YOUR_NAME/week2
git add .
git commit -m "Week 2: GPIO and UART examples"
git push
```

---

## 🧪 Directory Structure

```plaintext
week2_gpio_uart/
├── README.md         <-- This file
└── examples/
    ├── blink_led.c
    ├── button_interrupt.c
    └── uart_printf.c
```

> Use these starter files as reference implementations. Copy them into your own project and modify as needed. -->

Happy blinking and typing over serial!
