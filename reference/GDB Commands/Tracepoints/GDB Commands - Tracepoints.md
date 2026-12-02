---
tags: [reference, index, gdb-command]
status: stub
gen: 3779186eeb5a
---
# GDB Commands - Tracepoints

gdb commands in the **Tracepoints** class.

| Command | What it does |
|---|---|
| [[gdb actions|actions]] | Specify the actions to be taken at a tracepoint. |
| [[gdb collect|collect]] | Specify one or more data items to be collected at a tracepoint. |
| [[gdb end|end]] | Ends a list of commands or actions. |
| [[gdb passcount|passcount]] | Set the passcount for a tracepoint. |
| [[gdb tdump|tdump]] | Print everything collected at the current tracepoint. |
| [[gdb teval|teval]] | Specify one or more expressions to be evaluated at a tracepoint. |
| [[gdb tfind end|tfind end]] | De-select any trace frame and resume 'live' debugging. |
| [[gdb tfind line|tfind line]] | Select a trace frame by source line. |
| [[gdb tfind outside|tfind outside]] | Select a trace frame whose PC is outside the given range (exclusive). |
| [[gdb tfind pc|tfind pc]] | Select a trace frame by PC. |
| [[gdb tfind range|tfind range]] | Select a trace frame whose PC is in the given range (inclusive). |
| [[gdb tfind start|tfind start]] | Select the first trace frame in the trace buffer. |
| [[gdb tfind tracepoint|tfind tracepoint]] | Select a trace frame by tracepoint number. |
| [[gdb tfind|tfind]] | Select a trace frame. |
| [[gdb tsave|tsave]] | Save the trace data to a file. |
| [[gdb tstart|tstart]] | Start trace data collection. |
| [[gdb tstatus|tstatus]] | Display the status of the current trace data collection. |
| [[gdb tstop|tstop]] | Stop trace data collection. |
| [[gdb tvariable|tvariable]] | Define a trace state variable. |
| [[gdb while-stepping|while-stepping]] | Specify single-stepping behavior at a tracepoint. |

## Related
- [[GDB]]
- [[Debugger]]

## My notes


## Sources
- `arm-none-eabi-gdb` `help all` output (GNU Tools for STM32); Debugging with GDB manual
