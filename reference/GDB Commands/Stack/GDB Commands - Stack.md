---
tags: [reference, index, gdb-command]
status: stub
gen: e8f46d5e3cea
---
# GDB Commands - Stack

gdb commands in the **Stack** class.

| Command | What it does |
|---|---|
| [[gdb backtrace|backtrace]] | Print backtrace of all stack frames, or innermost COUNT frames. |
| [[gdb down|down]] | Select and print stack frame called by this one. |
| [[gdb faas|faas]] | Apply a command to all frames (ignoring errors and empty output). |
| [[gdb frame address|frame address]] | Select and print a stack frame by stack address. |
| [[gdb frame apply all|frame apply all]] | Apply a command to all frames. |
| [[gdb frame apply level|frame apply level]] | Apply a command to a list of frames. |
| [[gdb frame apply|frame apply]] | Apply a command to a number of frames. |
| [[gdb frame function|frame function]] | Select and print a stack frame by function name. |
| [[gdb frame level|frame level]] | Select and print a stack frame by level. |
| [[gdb frame view|frame view]] | View a stack frame that might be outside the current backtrace. |
| [[gdb frame|frame]] | Select and print a stack frame. |
| [[gdb return|return]] | Make selected stack frame return to its caller. |
| [[gdb select-frame address|select-frame address]] | Select a stack frame by stack address. |
| [[gdb select-frame function|select-frame function]] | Select a stack frame by function name. |
| [[gdb select-frame level|select-frame level]] | Select a stack frame by level. |
| [[gdb select-frame view|select-frame view]] | Select a stack frame that might be outside the current backtrace. |
| [[gdb select-frame|select-frame]] | Select a stack frame without printing anything. |
| [[gdb up|up]] | Select and print stack frame that called this one. |

## Related
- [[GDB]]
- [[Debugger]]

## My notes


## Sources
- `arm-none-eabi-gdb` `help all` output (GNU Tools for STM32); Debugging with GDB manual
