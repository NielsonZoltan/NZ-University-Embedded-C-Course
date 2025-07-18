# Week 7: CMSIS vs HAL vs LL, Git Workflow, and Project Structure

Welcome to Week 7 of the NZ Embedded C Course. This week focuses on understanding abstraction layers in STM32 development — HAL, LL (Low Layer), and CMSIS. You'll also learn best practices for project structure, version control, and modular code organization.

---

## ✅ Topics Covered

- HAL vs LL vs CMSIS: differences, use cases, tradeoffs
- Writing equivalent drivers using each layer
- Inspecting `stm32l4xx.h`, `core_cm4.h`, and startup headers
- Best practices for organizing embedded projects
- Using Git for feature branches and version tagging

---

## 🛠️ Tasks

### Task 1: Rewrite GPIO Blink in LL and CMSIS
- Start with a HAL-based LED toggle
- Rewrite using LL (`LL_GPIO_TogglePin()`)
- Rewrite using CMSIS direct register access

### Task 2: Modularize Code with `drivers/` and `core/`
- Create folders for `drivers/`, `core/`, `app/`
- Move example code into modules
- Use headers and externs for cleaner linking

### Task 3: Version Control Workflow
- Create `feature/led-toggle` branch
- Commit LL and CMSIS code variants
- Tag v1.0.0 after completing task

---

## 🔍 Concepts

- CMSIS: hardware register headers, NVIC, SCB
- LL: lightweight register macros
- HAL: safe, readable abstraction layer
- Git: feature branches, tags, commit discipline

---

## 💾 Git Instructions

```bash
cd students/YOUR_NAME/week7
git checkout -b feature/led-toggle
git add .
git commit -m "Rewrite LED toggle using LL and CMSIS"
git tag v1.0.0
git push --tags origin feature/led-toggle
```

---

## 🧪 Directory Structure

```plaintext
week7_hal_ll_cmsis/
├── README.md
└── examples/
    ├── hal_led_toggle.c
    ├── ll_led_toggle.c
    ├── cmsis_led_toggle.c
    └── project_structure.txt
```

> This week’s goal is to learn how to move between abstraction layers and begin organizing code like a professional firmware team.
