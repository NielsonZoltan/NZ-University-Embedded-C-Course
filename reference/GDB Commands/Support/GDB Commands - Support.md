---
tags: [reference, index, gdb-command]
status: stub
gen: 2ffbe98f1f04
---
# GDB Commands - Support

gdb commands in the **Support** class.

| Command | What it does |
|---|---|
| [[gdb add-auto-load-safe-path|add-auto-load-safe-path]] | Add entries to the list of directories from which it is safe to auto-load files. |
| [[gdb add-auto-load-scripts-directory|add-auto-load-scripts-directory]] | Add entries to the list of directories from which to load auto-loaded scripts. |
| [[gdb alias|alias]] | Define a new command that is an alias of an existing command. |
| [[gdb apropos|apropos]] | Search for commands matching a REGEXP. |
| [[gdb define-prefix|define-prefix]] | Define or mark a command as a user-defined prefix command. |
| [[gdb define|define]] | Define a new command name.  Command name is argument. |
| [[gdb demangle|demangle]] | Demangle a mangled name. |
| [[gdb document|document]] | Document a user-defined command or user-defined alias. |
| [[gdb dont-repeat|dont-repeat]] | Don't repeat this command. |
| [[gdb down-silently|down-silently]] | Same as the `down' command, but does not print anything. |
| [[gdb echo|echo]] | Print a constant string.  Give string as argument. |
| [[gdb help|help]] | Print list of commands. |
| [[gdb if|if]] | Execute nested commands once IF the conditional expression is non zero. |
| [[gdb interpreter-exec|interpreter-exec]] | Execute a command in an interpreter. |
| [[gdb make|make]] | Run the ``make'' program using the rest of the line as arguments. |
| [[gdb new-ui|new-ui]] | Create a new UI. |
| [[gdb overlay auto|overlay auto]] | Enable automatic overlay debugging. |
| [[gdb overlay list-overlays|overlay list-overlays]] | List mappings of overlay sections. |
| [[gdb overlay load-target|overlay load-target]] | Read the overlay mapping state from the target. |
| [[gdb overlay manual|overlay manual]] | Enable overlay debugging. |
| [[gdb overlay map-overlay|overlay map-overlay]] | Assert that an overlay section is mapped. |
| [[gdb overlay off|overlay off]] | Disable overlay debugging. |
| [[gdb overlay unmap-overlay|overlay unmap-overlay]] | Assert that an overlay section is unmapped. |
| [[gdb overlay|overlay]] | Commands for debugging overlays. |
| [[gdb pipe|pipe]] | Send the output of a gdb command to a shell command. |
| [[gdb quit|quit]] | Exit gdb. |
| [[gdb shell|shell]] | Execute the rest of the line as a shell command. |
| [[gdb source|source]] | Read commands from a file named FILE. |
| [[gdb up-silently|up-silently]] | Same as the `up' command, but does not print anything. |
| [[gdb while|while]] | Execute nested commands WHILE the conditional expression is non zero. |

## Related
- [[GDB]]
- [[Debugger]]

## My notes


## Sources
- `arm-none-eabi-gdb` `help all` output (GNU Tools for STM32); Debugging with GDB manual
