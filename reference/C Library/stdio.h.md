---
tags: [reference, index, c-library]
status: stub
gen: cd47d949f4a3
---
# stdio.h

The C library header `<stdio.h>` as provided by newlib (the C library in the ARM GNU toolchain).

| Function | What it does |
|---|---|
| [[asiprintf()]] |  |
| [[asniprintf()]] |  |
| [[asnprintf()]] |  |
| [[asprintf()]] |  |
| [[clearerr()]] | Clear a stream's end-of-file and error flags |
| [[clearerr_unlocked()]] |  |
| [[cookie_close_function_t()]] |  |
| [[cookie_read_function_t()]] |  |
| [[cookie_seek_function_t()]] |  |
| [[cookie_write_function_t()]] |  |
| [[ctermid()]] |  |
| [[cuserid()]] |  |
| [[diprintf()]] |  |
| [[dprintf()]] |  |
| [[fclose()]] | Close a stream |
| [[fcloseall()]] |  |
| [[fdopen()]] |  |
| [[fdopen64()]] |  |
| [[feof()]] | True if a stream has hit end-of-file |
| [[feof_unlocked()]] |  |
| [[ferror()]] | True if a stream has had an error |
| [[ferror_unlocked()]] |  |
| [[fflush()]] | Write out a stream's buffered data |
| [[fflush_unlocked()]] |  |
| [[fgetc()]] | Read one character from a stream |
| [[fgetc_unlocked()]] |  |
| [[fgetpos()]] | Save the current position in a stream |
| [[fgetpos64()]] |  |
| [[fgets()]] | Read a line from a stream into a buffer, with a size limit |
| [[fgets_unlocked()]] |  |
| [[fileno()]] |  |
| [[fileno_unlocked()]] |  |
| [[fiprintf()]] |  |
| [[fiscanf()]] |  |
| [[flockfile()]] |  |
| [[fmemopen()]] |  |
| [[fopen()]] | Open a file as a stream |
| [[fopen64()]] |  |
| [[fopencookie()]] |  |
| [[fprintf()]] | Formatted output to a stream |
| [[fpurge()]] |  |
| [[fputc()]] | Write one character to a stream |
| [[fputc_unlocked()]] |  |
| [[fputs()]] | Write a string to a stream |
| [[fputs_unlocked()]] |  |
| [[fread()]] | Read binary data from a stream |
| [[fread_unlocked()]] |  |
| [[freopen()]] | Reopen a stream on a different file |
| [[freopen64()]] |  |
| [[fscanf()]] | Formatted input from a stream |
| [[fseek()]] | Move to a position in a stream |
| [[fseeko()]] |  |
| [[fseeko64()]] |  |
| [[fsetpos()]] | Restore a saved position in a stream |
| [[fsetpos64()]] |  |
| [[ftell()]] | Current position in a stream |
| [[ftello()]] |  |
| [[ftello64()]] |  |
| [[ftrylockfile()]] |  |
| [[funlockfile()]] |  |
| [[funopen()]] |  |
| [[fwrite()]] | Write binary data to a stream |
| [[fwrite_unlocked()]] |  |
| [[getc()]] | Read one character from a stream (may be a macro) |
| [[getc_unlocked()]] |  |
| [[getchar()]] | Read one character from stdin |
| [[getchar_unlocked()]] |  |
| [[gets()]] |  |
| [[getw()]] |  |
| [[iprintf()]] |  |
| [[iscanf()]] |  |
| [[open_memstream()]] |  |
| [[pclose()]] |  |
| [[perror()]] | Print a message for the current errno to stderr |
| [[popen()]] |  |
| [[printf()]] | Formatted output to stdout |
| [[putc()]] | Write one character to a stream (may be a macro) |
| [[putc_unlocked()]] |  |
| [[putchar()]] | Write one character to stdout |
| [[putchar_unlocked()]] |  |
| [[puts()]] | Write a string and a newline to stdout |
| [[putw()]] |  |
| [[remove()]] | Delete a file |
| [[rename()]] | Rename a file |
| [[renameat()]] |  |
| [[renameat2()]] |  |
| [[return()]] |  |
| [[rewind()]] | Go back to the start of a stream |
| [[scanf()]] | Formatted input from stdin |
| [[setbuf()]] | Set a stream's buffer |
| [[setbuffer()]] |  |
| [[setlinebuf()]] |  |
| [[setvbuf()]] | Set a stream's buffer and buffering mode |
| [[siprintf()]] |  |
| [[siscanf()]] |  |
| [[sniprintf()]] |  |
| [[snprintf()]] | Formatted output to a buffer, never writing past its size |
| [[sprintf()]] | Formatted output to a buffer (can overflow: prefer snprintf) |
| [[sscanf()]] | Formatted input from a string |
| [[tempnam()]] |  |
| [[tmpfile()]] | Create a temporary file |
| [[tmpfile64()]] |  |
| [[tmpnam()]] | Generate a unique temporary file name |
| [[ungetc()]] | Push a character back onto a stream |
| [[vasiprintf()]] |  |
| [[vasniprintf()]] |  |
| [[vasnprintf()]] |  |
| [[vasprintf()]] |  |
| [[vdiprintf()]] |  |
| [[vdprintf()]] |  |
| [[vfiprintf()]] |  |
| [[vfiscanf()]] |  |
| [[vfprintf()]] | fprintf with a va_list argument |
| [[vfscanf()]] | fscanf with a va_list argument |
| [[viprintf()]] |  |
| [[viscanf()]] |  |
| [[vprintf()]] | printf with a va_list argument |
| [[vscanf()]] | scanf with a va_list argument |
| [[vsiprintf()]] |  |
| [[vsiscanf()]] |  |
| [[vsniprintf()]] |  |
| [[vsnprintf()]] | snprintf with a va_list argument |
| [[vsprintf()]] | sprintf with a va_list argument |
| [[vsscanf()]] | sscanf with a va_list argument |

## Related
- [[C Standard Library]]
- [[newlib]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
