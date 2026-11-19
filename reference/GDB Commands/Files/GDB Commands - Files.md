---
tags: [reference, index, gdb-command]
status: stub
gen: 69e8ea91a9f5
---
# GDB Commands - Files

gdb commands in the **Files** class.

| Command | What it does |
|---|---|
| [[gdb add-symbol-file|add-symbol-file]] | Load symbols from FILE, assuming FILE has been dynamically loaded. |
| [[gdb cd|cd]] | Set working directory to DIR for debugger. |
| [[gdb core-file|core-file]] | Use FILE as core dump for examining memory and registers. |
| [[gdb directory|directory]] | Add directory DIR to beginning of search path for source files. |
| [[gdb edit|edit]] | Edit specified file or function. |
| [[gdb exec-file|exec-file]] | Use FILE as program for getting contents of pure memory. |
| [[gdb file|file]] | Use FILE as program to be debugged. |
| [[gdb forward-search|forward-search]] | Search for regular expression (see regex(3)) from last line listed. |
| [[gdb generate-core-file|generate-core-file]] | Save a core file with the current state of the debugged process. |
| [[gdb list|list]] | List specified function or line. |
| [[gdb load|load]] | Dynamically load FILE into the running program. |
| [[gdb nosharedlibrary|nosharedlibrary]] | Unload all shared object library symbols. |
| [[gdb path|path]] | Add directory DIR(s) to beginning of search path for object files. |
| [[gdb pwd|pwd]] | Print working directory. |
| [[gdb remote delete|remote delete]] | Delete a remote file. |
| [[gdb remote get|remote get]] | Copy a remote file to the local system. |
| [[gdb remote put|remote put]] | Copy a local file to the remote system. |
| [[gdb remote|remote]] | Manipulate files on the remote system. |
| [[gdb remove-symbol-file|remove-symbol-file]] | Remove a symbol file added via the add-symbol-file command. |
| [[gdb reverse-search|reverse-search]] | Search backward for regular expression (see regex(3)) from last line listed. |
| [[gdb section|section]] | Change the base address of section SECTION of the exec file to ADDR. |
| [[gdb sharedlibrary|sharedlibrary]] | Load shared object library symbols for files matching REGEXP. |
| [[gdb symbol-file|symbol-file]] | Load symbol table from executable file FILE. |

## Related
- [[GDB]]
- [[Debugger]]

## My notes


## Sources
- `arm-none-eabi-gdb` `help all` output (GNU Tools for STM32); Debugging with GDB manual
