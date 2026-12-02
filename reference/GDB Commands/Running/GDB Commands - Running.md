---
tags: [reference, index, gdb-command]
status: stub
gen: e64fa35855d5
---
# GDB Commands - Running

gdb commands in the **Running** class.

| Command | What it does |
|---|---|
| [[gdb advance|advance]] | Continue the program up to the given location (same form as args for break command). |
| [[gdb attach|attach]] | Attach to a process or file outside of GDB. |
| [[gdb continue|continue]] | Continue program being debugged, after signal or breakpoint. |
| [[gdb detach inferiors|detach inferiors]] | Detach from inferior ID (or list of IDS). |
| [[gdb detach|detach]] | Detach a process or file previously attached. |
| [[gdb disconnect|disconnect]] | Disconnect from a target. |
| [[gdb finish|finish]] | Execute until selected stack frame returns. |
| [[gdb handle|handle]] | Specify how to handle signals. |
| [[gdb inferior|inferior]] | Use this command to switch between inferiors. |
| [[gdb interrupt|interrupt]] | Interrupt the execution of the debugged program. |
| [[gdb jump|jump]] | Continue program being debugged at specified line or address. |
| [[gdb kill inferiors|kill inferiors]] | Kill inferior ID (or list of IDs). |
| [[gdb kill|kill]] | Kill execution of program being debugged. |
| [[gdb nexti|nexti]] | Step one instruction, but proceed through subroutine calls. |
| [[gdb next|next]] | Step program, proceeding through subroutine calls. |
| [[gdb queue-signal|queue-signal]] | Queue a signal to be delivered to the current thread when it is resumed. |
| [[gdb reverse-continue|reverse-continue]] | Continue program being debugged but run it in reverse. |
| [[gdb reverse-finish|reverse-finish]] | Execute backward until just before selected stack frame is called. |
| [[gdb reverse-nexti|reverse-nexti]] | Step backward one instruction, but proceed through called subroutines. |
| [[gdb reverse-next|reverse-next]] | Step program backward, proceeding through subroutine calls. |
| [[gdb reverse-stepi|reverse-stepi]] | Step backward exactly one instruction. |
| [[gdb reverse-step|reverse-step]] | Step program backward until it reaches the beginning of another source line. |
| [[gdb run|run]] | Start debugged program. |
| [[gdb signal|signal]] | Continue program with the specified signal. |
| [[gdb starti|starti]] | Start the debugged program stopping at the first instruction. |
| [[gdb start|start]] | Start the debugged program stopping at the beginning of the main procedure. |
| [[gdb stepi|stepi]] | Step one instruction exactly. |
| [[gdb step|step]] | Step program until it reaches a different source line. |
| [[gdb taas|taas]] | Apply a command to all threads (ignoring errors and empty output). |
| [[gdb target core|target core]] | Use a core file as a target. |
| [[gdb target exec|target exec]] | Use an executable file as a target. |
| [[gdb target extended-remote|target extended-remote]] | Use a remote computer via a serial line, using a gdb-specific protocol. |
| [[gdb target record-btrace|target record-btrace]] | Collect control-flow trace and provide the execution history. |
| [[gdb target record-core|target record-core]] | Log program while executing and replay execution from log. |
| [[gdb target record-full|target record-full]] | Log program while executing and replay execution from log. |
| [[gdb target remote|target remote]] | Use a remote computer via a serial line, using a gdb-specific protocol. |
| [[gdb target tfile|target tfile]] | Use a trace file as a target. |
| [[gdb target|target]] | Connect to a target machine or process. |
| [[gdb task apply all|task apply all]] | Apply a command to all tasks in the current inferior. |
| [[gdb task apply|task apply]] | Apply a command to a list of tasks. |
| [[gdb tfaas|tfaas]] | Apply a command to all frames of all threads (ignoring errors and empty output). |
| [[gdb thread apply all|thread apply all]] | Apply a command to all threads. |
| [[gdb thread apply|thread apply]] | Apply a command to a list of threads. |
| [[gdb thread find|thread find]] | Find threads that match a regular expression. |
| [[gdb thread name|thread name]] | Set the current thread's name. |
| [[gdb thread|thread]] | Use this command to switch between threads. |
| [[gdb until|until]] | Execute until past the current line or past a LOCATION. |

## Related
- [[GDB]]
- [[Debugger]]

## My notes


## Sources
- `arm-none-eabi-gdb` `help all` output (GNU Tools for STM32); Debugging with GDB manual
