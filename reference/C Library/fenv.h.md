---
tags: [reference, index, c-library]
status: stub
gen: f60dbc20b17a
---
# fenv.h

The C library header `<fenv.h>` as provided by newlib (the C library in the ARM GNU toolchain).

| Function | What it does |
|---|---|
| [[feclearexcept()]] | Clear floating-point exception flags |
| [[fegetenv()]] | Save the whole floating-point environment |
| [[fegetexceptflag()]] | Save floating-point exception flags |
| [[fegetround()]] | Get the floating-point rounding mode |
| [[feholdexcept()]] | Save the floating-point environment and clear the flags |
| [[feraiseexcept()]] | Raise floating-point exceptions |
| [[fesetenv()]] | Restore the floating-point environment |
| [[fesetexceptflag()]] | Restore floating-point exception flags |
| [[fesetround()]] | Set the floating-point rounding mode |
| [[fetestexcept()]] | Test which floating-point exception flags are set |
| [[feupdateenv()]] | Restore the floating-point environment and re-raise saved exceptions |

## Related
- [[C Standard Library]]
- [[newlib]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
