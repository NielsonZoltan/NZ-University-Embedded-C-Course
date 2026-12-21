# Module 9: Capstone Project and Final Review

Welcome to the final module of the NZ Embedded C Course! In this module, you’ll integrate your skills into a single project. You’ll demonstrate your ability to build embedded firmware with GPIO, UART, timers, and analog I/O while using proper project structure, Git workflows, and debugging techniques.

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

1. Copy the starter project in `examples/` into your own CubeIDE project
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

## 🏁 Done when

You're finished with this module when you can do these without AI (looking up exact names and values is fine), not when you've spent a set amount of time on it.

- [ ] The capstone works, built mostly by you
- [ ] You've written up one bug you hit, and how you found it
- [ ] You pass the **Level 4** test in [SKILLS_CHECKLIST.md](../SKILLS_CHECKLIST.md)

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
09_capstone/
├── README.md
└── examples/
    ├── main.c
    ├── main.h
    ├── state_machine.c
    └── state_machine.h
```

Good luck — and congratulations on completing the course!
