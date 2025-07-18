# Week 8: Capstone Project and Final Review

Welcome to the final week of the NZ Embedded C Course! This week, you’ll integrate your skills into a single project. You’ll demonstrate your ability to build embedded firmware with GPIO, UART, timers, and analog I/O while using proper project structure, Git workflows, and debugging techniques.

---

## 🎯 Capstone Project Objective

Design a firmware application that meets the following goals:

- Use a button (GPIO input) to trigger a system behavior
- Control an LED using GPIO and/or PWM
- Sample an analog sensor (e.g., potentiometer or temperature) with ADC
- Output debug/log values over UART
- Display internal memory info via startup code
- Implement a state machine in a loop to manage system logic

---

## ✅ Project Requirements

- Use HAL or LL layers as needed (CMSIS if you choose)
- Follow modular project structure (`app/`, `drivers/`, `core/`, `inc/`)
- Push code to a new `capstone/` branch in your Git repo
- Commit regularly and tag final submission as `v1.0.0`

---

## 🛠️ Starter Tasks

1. Fork the starter project in `examples/week8_capstone_skeleton/`
2. Implement the missing functions in `main.c`
3. Complete the header declarations in `state_machine.h`
4. Use UART to print debug information
5. Document what you implemented in `README.md`

---

## 💡 Bonus Challenges

- Add a second state triggered by ADC threshold
- Generate a waveform on DAC based on a button pattern
- Add a CLI-like menu over UART to control modes

---

## 💾 Git Instructions

```bash
git checkout -b capstone/final_project
git add .
git commit -m "Capstone: initial commit"
git tag v1.0.0
git push origin capstone/final_project --tags
```

---

## 🧪 Directory Layout

```plaintext
week8_capstone_project/
├── README.md
└── examples/
    └── week8_capstone_skeleton/
        ├── main.c
        ├── main.h
        ├── state_machine.c
        └── state_machine.h
```

Good luck — and congratulations on completing the course!
