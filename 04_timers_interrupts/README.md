# Module 4: Timers, Interrupts, and HAL vs LL Layer

Welcome to Module 4 of the NZ Embedded C Course. This module is focused on understanding STM32 timers, external interrupts, and comparing HAL vs LL (Low-Layer) APIs.

---

## ✅ Topics Covered

- STM32 general-purpose timer (TIM2 or TIM6)
- Timer-based periodic interrupts
- Input capture (button press timing)
- HAL vs LL comparison for GPIO and Timer
- How to configure NVIC and ISR routines

---

## 🛠️ Tasks

### Task 1: Use TIM2 to Blink an LED via Interrupt
- Configure TIM2 for periodic update interrupt (1 Hz) by setting the clock source as the internal clock.
- Set the Prescaler to 31999 (if you are running the timer at 32 MHz) and the counter period to 999 
- Implement `HAL_TIM_PeriodElapsedCallback()`
- Toggle LED in the ISR

### Task 2: Use External Interrupt and Timestamp via TIM
- Configure EXTI on `PA12` (or wherever you connect your button)
- Set your timer Prescaler to 31999 (if you are running the timer at 32 MHz) and your counter period to 9999
- On button press, read timer value and print it via UART
- Reset timer after each press

### Task 3: Rewrite LED toggle using LL APIs
- In your .ioc file goto Project Manager > Advanced Settings and select LL for GPIO
- Setup a blinking LED using LL drivers
- Compare setup time/code complexity vs HAL

---

## 🔍 Concepts

- `HAL_TIM_Base_Start_IT()`, NVIC, ISR flow
- `HAL_GPIO_EXTI_Callback()`
- LL examples: `LL_GPIO_SetOutputPin()`, `LL_TIM_EnableCounter()`

---

## 🏁 Done when

You're finished with this module when you can do these without AI (looking up exact names and values is fine), not when you've spent a set amount of time on it.

- [ ] Work out PSC and ARR for any period from the timer clock, on paper (flashcards: Timers and PWM)
- [ ] Explain the path from the timer's update event to your callback running (NVIC, ISR, HAL callback)
- [ ] Explain why a variable shared between an ISR and the main loop must be `volatile`, and what `volatile` doesn't fix
- [ ] Blink an LED with LL, and say what the HAL version was doing for you

---

<!-- 
## 💾 Git Instructions

```bash
cd students/YOUR_NAME/04_timers_interrupts
git add .
git commit -m "Module 4: Timers and interrupts with HAL/LL"
git push
```

---

## 🧪 Directory Structure

```plaintext
04_timers_interrupts/
├── README.md
└── examples/
    ├── tim2_led_irq.c
    ├── button_capture_timer.c
    └── led_toggle_ll.c
``` -->

> These examples show how to use TIM2 interrupts, external interrupts, and Low Layer drivers. Use these as scaffolding to build your own tests and understanding.
