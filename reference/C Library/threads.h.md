---
tags: [reference, index, c-library]
status: stub
gen: d9d5623b0313
---
# threads.h

The C library header `<threads.h>` as provided by newlib (the C library in the ARM GNU toolchain).

| Function | What it does |
|---|---|
| [[call_once()]] | Run a function exactly once across threads |
| [[cnd_broadcast()]] | Wake all threads waiting on a condition variable |
| [[cnd_destroy()]] | Destroy a condition variable |
| [[cnd_init()]] | Create a condition variable |
| [[cnd_signal()]] | Wake one thread waiting on a condition variable |
| [[cnd_timedwait()]] | Wait on a condition variable until a deadline |
| [[cnd_wait()]] | Wait on a condition variable |
| [[mtx_destroy()]] | Destroy a mutex |
| [[mtx_init()]] | Create a mutex |
| [[mtx_lock()]] | Lock a mutex, waiting if needed |
| [[mtx_timedlock()]] | Lock a mutex, waiting up to a deadline |
| [[mtx_trylock()]] | Lock a mutex if it's free, without waiting |
| [[mtx_unlock()]] | Unlock a mutex |
| [[thrd_create()]] | Start a new thread |
| [[thrd_current()]] | ID of the calling thread |
| [[thrd_detach()]] | Let a thread clean up by itself when it ends |
| [[thrd_equal()]] | True if two thread IDs are the same thread |
| [[thrd_exit()]] | End the calling thread |
| [[thrd_join()]] | Wait for a thread to finish |
| [[thrd_sleep()]] | Sleep the calling thread |
| [[thrd_yield()]] | Let other threads run |
| [[tss_create()]] | Create thread-specific storage |
| [[tss_delete()]] | Delete thread-specific storage |
| [[tss_get()]] | Read this thread's thread-specific value |
| [[tss_set()]] | Set this thread's thread-specific value |

## Related
- [[C Standard Library]]
- [[newlib]]

## My notes


## Sources
- newlib C library headers (GNU Tools for STM32, `arm-none-eabi/include`); ISO C standard (C17), clause 7
