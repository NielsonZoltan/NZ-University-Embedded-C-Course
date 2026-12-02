---
tags: [reference, index, gdb-command]
status: stub
gen: a800483c61c2
---
# GDB Commands - Obscure

gdb commands in the **Obscure** class.

| Command | What it does |
|---|---|
| [[gdb compare-sections|compare-sections]] | Compare section data on target to the exec file. |
| [[gdb compile code|compile code]] | Compile, inject, and execute code. |
| [[gdb compile file|compile file]] | Evaluate a file containing source code. |
| [[gdb compile print|compile print]] | Evaluate EXPR by using the compiler and print result. |
| [[gdb compile|compile]] | Command to compile source code and inject it into the inferior. |
| [[gdb complete|complete]] | List the completions for the rest of the line as a command. |
| [[gdb monitor|monitor]] | Send a command to the remote monitor (remote targets only). |
| [[gdb python-interactive|python-interactive]] | Start a Python interactive prompt. |
| [[gdb python|python]] | Evaluate a Python command. |
| [[gdb record btrace bts|record btrace bts]] | Start branch trace recording in Branch Trace Store (BTS) format. |
| [[gdb record btrace pt|record btrace pt]] | Start branch trace recording in Intel Processor Trace format. |
| [[gdb record btrace|record btrace]] | Start branch trace recording. |
| [[gdb record delete|record delete]] | Delete the rest of execution log and start recording it anew. |
| [[gdb record full restore|record full restore]] | Restore the execution log from a file. |
| [[gdb record full|record full]] | Start full execution recording. |
| [[gdb record function-call-history|record function-call-history]] | Prints the execution history at function granularity. |
| [[gdb record goto|record goto]] | Restore the program to its state at instruction number N. |
| [[gdb record instruction-history|record instruction-history]] | Print disassembled instructions stored in the execution log. |
| [[gdb record save|record save]] | Save the execution log to a file. |
| [[gdb record stop|record stop]] | Stop the record/replay target. |
| [[gdb record|record]] | Start recording. |
| [[gdb stop|stop]] | There is no `stop' command, but you can set a hook on `stop'. |

## Related
- [[GDB]]
- [[Debugger]]

## My notes


## Sources
- `arm-none-eabi-gdb` `help all` output (GNU Tools for STM32); Debugging with GDB manual
