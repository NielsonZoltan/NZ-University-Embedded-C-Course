---
tags: [reference, index, gcc-option]
status: stub
gen: e6f2037d0c1d
---
# GCC Options - Optimisation

gcc options: Optimisation. From `arm-none-eabi-gcc --help`.

| Option | What it does |
|---|---|
| [[gcc -Ofast|-Ofast]] | Optimize for speed disregarding exact standards compliance. |
| [[gcc -Og|-Og]] | Optimize for debugging experience rather than speed or size. |
| [[gcc -Os|-Os]] | Optimize for space rather than speed. |
| [[gcc -Oz|-Oz]] | Optimize for space aggressively rather than speed. |
| [[gcc -O|-O]] | Set optimization level to <number>. |
| [[gcc -faggressive-loop-optimizations|-faggressive-loop-optimizations]] | Aggressively optimize loops using language constraints. |
| [[gcc -falign-functions|-falign-functions]] | Align the start of functions. |
| [[gcc -falign-jumps|-falign-jumps]] | Align labels which are only reached by jumping. |
| [[gcc -falign-labels|-falign-labels]] | Align all labels. |
| [[gcc -falign-loops|-falign-loops]] | Align the start of loops. |
| [[gcc -fallocation-dce|-fallocation-dce]] | Tell DCE to remove unused C++ allocations. |
| [[gcc -fallow-store-data-races|-fallow-store-data-races]] | Allow the compiler to introduce new data races on stores. |
| [[gcc -fassociative-math|-fassociative-math]] | Allow optimization for floating-point arithmetic which may change the result of the operation due to rounding. |
| [[gcc -fasynchronous-unwind-tables|-fasynchronous-unwind-tables]] | Generate unwind tables that are exact at each instruction boundary. |
| [[gcc -fauto-inc-dec|-fauto-inc-dec]] | Generate auto-inc/dec instructions. |
| [[gcc -fbit-tests|-fbit-tests]] | Use bit tests for sufficiently large switch statements. |
| [[gcc -fbranch-count-reg|-fbranch-count-reg]] | Replace add, compare, branch with branch on count register. |
| [[gcc -fbranch-probabilities|-fbranch-probabilities]] | Use profiling information for branch probabilities. |
| [[gcc -fcaller-saves|-fcaller-saves]] | Save registers around function calls. |
| [[gcc -fcode-hoisting|-fcode-hoisting]] | Enable code hoisting. |
| [[gcc -fcombine-stack-adjustments|-fcombine-stack-adjustments]] | Looks for opportunities to reduce stack adjustments and stack references. |
| [[gcc -fcompare-elim|-fcompare-elim]] | Perform comparison elimination after register allocation has finished. |
| [[gcc -fconserve-stack|-fconserve-stack]] | Do not perform optimizations increasing noticeably stack usage. |
| [[gcc -fcprop-registers|-fcprop-registers]] | Perform a register copy-propagation optimization pass. |
| [[gcc -fcrossjumping|-fcrossjumping]] | Perform cross-jumping optimization. |
| [[gcc -fcse-follow-jumps|-fcse-follow-jumps]] | When running CSE, follow jumps to their targets. |
| [[gcc -fcx-fortran-rules|-fcx-fortran-rules]] | Complex multiplication and division follow Fortran rules. |
| [[gcc -fcx-limited-range|-fcx-limited-range]] | Omit range reduction step when performing complex division. |
| [[gcc -fdce|-fdce]] | Use the RTL dead code elimination pass. |
| [[gcc -fdefer-pop|-fdefer-pop]] | Defer popping functions args from stack until later. |
| [[gcc -fdelayed-branch|-fdelayed-branch]] | Attempt to fill delay slots of branch instructions. |
| [[gcc -fdelete-dead-exceptions|-fdelete-dead-exceptions]] | Delete dead instructions that may throw exceptions. |
| [[gcc -fdelete-null-pointer-checks|-fdelete-null-pointer-checks]] | Delete useless null pointer checks. |
| [[gcc -fdevirtualize-speculatively|-fdevirtualize-speculatively]] | Perform speculative devirtualization. |
| [[gcc -fdevirtualize|-fdevirtualize]] | Try to convert virtual calls to direct ones. |
| [[gcc -fdse|-fdse]] | Use the RTL dead store elimination pass. |
| [[gcc -fearly-inlining|-fearly-inlining]] | Perform early inlining. |
| [[gcc -fexceptions|-fexceptions]] | Enable exception handling. |
| [[gcc -fexcess-precision|-fexcess-precision=]] | Specify handling of excess floating- point precision. |
| [[gcc -fexpensive-optimizations|-fexpensive-optimizations]] | Perform a number of minor, expensive optimizations. |
| [[gcc -ffinite-loops|-ffinite-loops]] | Assume that loops with an exit will terminate and not loop indefinitely. |
| [[gcc -ffinite-math-only|-ffinite-math-only]] | Assume no NaNs or infinities are generated. |
| [[gcc -ffloat-store|-ffloat-store]] | Don't allocate floats and doubles in extended- precision registers. |
| [[gcc -ffold-simple-inlines|-ffold-simple-inlines]] | Fold calls to simple inline functions. |
| [[gcc -fforward-propagate|-fforward-propagate]] | Perform a forward propagation pass on RTL. |
| [[gcc -ffp-contract|-ffp-contract=]] | Perform floating-point expression contraction. |
| [[gcc -ffp-int-builtin-inexact|-ffp-int-builtin-inexact]] | Allow built-in functions ceil, floor, round, trunc to raise "inexact" exceptions. |
| [[gcc -ffunction-cse|-ffunction-cse]] | Allow function addresses to be held in registers. |
| [[gcc -fgcse-after-reload|-fgcse-after-reload]] | Perform global common subexpression elimination after register allocation has finished. |
| [[gcc -fgcse-las|-fgcse-las]] | Perform redundant load after store elimination in global common subexpression elimination. |
| [[gcc -fgcse-lm|-fgcse-lm]] | Perform enhanced load motion during global common subexpression elimination. |
| [[gcc -fgcse-sm|-fgcse-sm]] | Perform store motion after global common subexpression elimination. |
| [[gcc -fgcse|-fgcse]] | Perform global common subexpression elimination. |
| [[gcc -fgraphite-identity|-fgraphite-identity]] | Enable Graphite Identity transformation. |
| [[gcc -fgraphite|-fgraphite]] | Enable in and out of Graphite representation. |
| [[gcc -fguess-branch-probability|-fguess-branch-probability]] | Enable guessing of branch probabilities. |
| [[gcc -fharden-compares|-fharden-compares]] | Harden conditionals not used in branches, checking reversed conditions. |
| [[gcc -fharden-conditional-branches|-fharden-conditional-branches]] | Harden conditional branches by checking reversed conditions. |
| [[gcc -fhoist-adjacent-loads|-fhoist-adjacent-loads]] | Enable hoisting adjacent loads to encourage generating conditional move instructions. |
| [[gcc -fif-conversion2|-fif-conversion2]] | Perform conversion of conditional jumps to conditional execution. |
| [[gcc -fif-conversion|-fif-conversion]] | Perform conversion of conditional jumps to branchless equivalents. |
| [[gcc -findirect-inlining|-findirect-inlining]] | Perform indirect inlining. |
| [[gcc -finline-atomics|-finline-atomics]] | Inline __atomic operations when a lock free instruction sequence is available. |
| [[gcc -finline-functions-called-once|-finline-functions-called-once]] | Integrate functions only required by their single caller. |
| [[gcc -finline-functions|-finline-functions]] | Integrate functions not declared "inline" into their callers when profitable. |
| [[gcc -finline-small-functions|-finline-small-functions]] | Integrate functions into their callers when code size is known not to grow. |
| [[gcc -finline|-finline]] | Enable inlining of function declared "inline", disabling disables all inlining. |
| [[gcc -fipa-bit-cp|-fipa-bit-cp]] | Perform interprocedural bitwise constant propagation. |
| [[gcc -fipa-cp-clone|-fipa-cp-clone]] | Perform cloning to make Interprocedural constant propagation stronger. |
| [[gcc -fipa-cp|-fipa-cp]] | Perform interprocedural constant propagation. |
| [[gcc -fipa-icf-functions|-fipa-icf-functions]] | Perform Identical Code Folding for functions. |
| [[gcc -fipa-icf-variables|-fipa-icf-variables]] | Perform Identical Code Folding for variables. |
| [[gcc -fipa-icf|-fipa-icf]] | Perform Identical Code Folding for functions and read-only variables. |
| [[gcc -fipa-modref|-fipa-modref]] | Perform interprocedural modref analysis. |
| [[gcc -fipa-profile|-fipa-profile]] | Perform interprocedural profile propagation. |
| [[gcc -fipa-pta|-fipa-pta]] | Perform interprocedural points-to analysis. |
| [[gcc -fipa-pure-const|-fipa-pure-const]] | Discover pure and const functions. |
| [[gcc -fipa-ra|-fipa-ra]] | Use caller save register across calls if possible. |
| [[gcc -fipa-reference-addressable|-fipa-reference-addressable]] | Discover read-only, write-only and non- addressable static variables. |
| [[gcc -fipa-reference|-fipa-reference]] | Discover read-only and non addressable static variables. |
| [[gcc -fipa-sra|-fipa-sra]] | Perform interprocedural reduction of aggregates. |
| [[gcc -fipa-stack-alignment|-fipa-stack-alignment]] | Reduce stack alignment on call sites if possible. |
| [[gcc -fipa-strict-aliasing|-fipa-strict-aliasing]] | Assume strict aliasing rules apply across (uninlined) function boundaries. |
| [[gcc -fipa-vrp|-fipa-vrp]] | Perform IPA Value Range Propagation. |
| [[gcc -fira-algorithm|-fira-algorithm=]] | Set the used IRA algorithm. |
| [[gcc -fira-hoist-pressure|-fira-hoist-pressure]] | Use IRA based register pressure calculation in RTL hoist optimizations. |
| [[gcc -fira-loop-pressure|-fira-loop-pressure]] | Use IRA based register pressure calculation in RTL loop optimizations. |
| [[gcc -fira-region|-fira-region=]] | Set regions for IRA. |
| [[gcc -fira-share-save-slots|-fira-share-save-slots]] | Share slots for saving different hard registers. |
| [[gcc -fira-share-spill-slots|-fira-share-spill-slots]] | Share stack slots for spilled pseudo-registers. |
| [[gcc -fisolate-erroneous-paths-attribute|-fisolate-erroneous-paths-attribute]] | Detect paths that trigger erroneous or undefined behavior due to a null value being used in a way forbidden by a returns_nonnull or nonnull attribute. Isolate those paths from the main control flow and turn the statement with erroneous or undefined behavior into a trap. |
| [[gcc -fisolate-erroneous-paths-dereference|-fisolate-erroneous-paths-dereference]] | Detect paths that trigger erroneous or undefined behavior due to dereferencing a null pointer. Isolate those paths from the main control flow and turn the statement with erroneous or undefined behavior into a trap. |
| [[gcc -fivopts|-fivopts]] | Optimize induction variables on trees. |
| [[gcc -fjump-tables|-fjump-tables]] | Use jump tables for sufficiently large switch statements. |
| [[gcc -flifetime-dse|-flifetime-dse]] | Tell DSE that the storage for a C++ object is dead when the constructor starts and when the destructor finishes. |
| [[gcc -flive-patching|-flive-patching=]] | Control IPA optimizations to provide a safe compilation for live-patching. At the same time, provides multiple-level control on the enabled IPA optimizations. |
| [[gcc -flive-range-shrinkage|-flive-range-shrinkage]] | Relief of register pressure through live range shrinkage. |
| [[gcc -floop-interchange|-floop-interchange]] | Enable loop interchange on trees. |
| [[gcc -floop-nest-optimize|-floop-nest-optimize]] | Enable the loop nest optimizer. |
| [[gcc -floop-parallelize-all|-floop-parallelize-all]] | Mark all loops as parallel. |
| [[gcc -floop-unroll-and-jam|-floop-unroll-and-jam]] | Perform unroll-and-jam on loops. |
| [[gcc -flra-remat|-flra-remat]] | Do CFG-sensitive rematerialization in LRA. |
| [[gcc -fmath-errno|-fmath-errno]] | Set errno after built-in math functions. |
| [[gcc -fmodulo-sched-allow-regmoves|-fmodulo-sched-allow-regmoves]] | Perform SMS based modulo scheduling with register moves allowed. |
| [[gcc -fmodulo-sched|-fmodulo-sched]] | Perform SMS based modulo scheduling before the first scheduling pass. |
| [[gcc -fmove-loop-invariants|-fmove-loop-invariants]] | Move loop invariant computations out of loops. |
| [[gcc -fmove-loop-stores|-fmove-loop-stores]] | Move stores out of loops. |
| [[gcc -fno-threadsafe-statics|-fno-threadsafe-statics]] | Do not generate thread-safe code for initializing local statics. |
| [[gcc -fnon-call-exceptions|-fnon-call-exceptions]] | Support synchronous non-call exceptions. |
| [[gcc -fnothrow-opt|-fnothrow-opt]] | Treat a throw() exception specification as noexcept to improve code size. |
| [[gcc -fomit-frame-pointer|-fomit-frame-pointer]] | When possible do not generate stack frames. |
| [[gcc -fopenmp-target-simd-clone|-fopenmp-target-simd-clone=]] | Generate SIMD clones for functions with the OpenMP declare target directive. |
| [[gcc -fopt-info|-fopt-info]] | Enable all optimization info dumps on stderr. |
| [[gcc -foptimize-sibling-calls|-foptimize-sibling-calls]] | Optimize sibling and tail recursive calls. |
| [[gcc -foptimize-strlen|-foptimize-strlen]] | Enable string length optimizations on trees. |
| [[gcc -fpack-struct|-fpack-struct]] | Pack structure members together without holes. |
| [[gcc -fpartial-inlining|-fpartial-inlining]] | Perform partial inlining. |
| [[gcc -fpatchable-function-entry|-fpatchable-function-entry=]] | Insert NOP instructions at each function entry. |
| [[gcc -fpeel-loops|-fpeel-loops]] | Perform loop peeling. |
| [[gcc -fpeephole2|-fpeephole2]] | Enable an RTL peephole pass before sched2. |
| [[gcc -fpeephole|-fpeephole]] | Enable machine specific peephole optimizations. |
| [[gcc -fplt|-fplt]] | Use PLT for PIC calls (-fno-plt: load the address from GOT at call site). |
| [[gcc -fpredictive-commoning|-fpredictive-commoning]] | Run predictive commoning optimization. |
| [[gcc -fprefetch-loop-arrays|-fprefetch-loop-arrays]] | Generate prefetch instructions, if available, for arrays in loops. |
| [[gcc -fprintf-return-value|-fprintf-return-value]] | Treat known sprintf return values as constants. |
| [[gcc -fprofile-partial-training|-fprofile-partial-training]] | Do not assume that functions never executed during the train run are cold. |
| [[gcc -fprofile-reorder-functions|-fprofile-reorder-functions]] | Enable function reordering that improves code placement. |
| [[gcc -free|-free]] | Turn on Redundant Extensions Elimination pass. |
| [[gcc -freg-struct-return|-freg-struct-return]] | Return small aggregates in registers. |
| [[gcc -frename-registers|-frename-registers]] | Perform a register renaming optimization pass. |
| [[gcc -freorder-blocks-algorithm|-freorder-blocks-algorithm=]] | Set the used basic block reordering algorithm. |
| [[gcc -freorder-blocks-and-partition|-freorder-blocks-and-partition]] | Reorder basic blocks and partition into hot and cold sections. |
| [[gcc -freorder-blocks|-freorder-blocks]] | Reorder basic blocks to improve code placement. |
| [[gcc -freorder-functions|-freorder-functions]] | Reorder functions to improve code placement. |
| [[gcc -frerun-cse-after-loop|-frerun-cse-after-loop]] | Add a common subexpression elimination pass after loop optimizations. |
| [[gcc -freschedule-modulo-scheduled-loops|-freschedule-modulo-scheduled-loops]] | Enable/Disable the traditional scheduling in loops that already passed modulo scheduling. |
| [[gcc -frounding-math|-frounding-math]] | Disable optimizations that assume default FP rounding behavior. |
| [[gcc -frtti|-frtti]] | Generate run time type descriptor information. |
| [[gcc -fsave-optimization-record|-fsave-optimization-record]] | Write a SRCFILE.opt-record.json file detailing what optimizations were performed. |
| [[gcc -fsched-critical-path-heuristic|-fsched-critical-path-heuristic]] | Enable the critical path heuristic in the scheduler. |
| [[gcc -fsched-dep-count-heuristic|-fsched-dep-count-heuristic]] | Enable the dependent count heuristic in the scheduler. |
| [[gcc -fsched-group-heuristic|-fsched-group-heuristic]] | Enable the group heuristic in the scheduler. |
| [[gcc -fsched-interblock|-fsched-interblock]] | Enable scheduling across basic blocks. |
| [[gcc -fsched-last-insn-heuristic|-fsched-last-insn-heuristic]] | Enable the last instruction heuristic in the scheduler. |
| [[gcc -fsched-pressure|-fsched-pressure]] | Enable register pressure sensitive insn scheduling. |
| [[gcc -fsched-rank-heuristic|-fsched-rank-heuristic]] | Enable the rank heuristic in the scheduler. |
| [[gcc -fsched-spec-insn-heuristic|-fsched-spec-insn-heuristic]] | Enable the speculative instruction heuristic in the scheduler. |
| [[gcc -fsched-spec-load-dangerous|-fsched-spec-load-dangerous]] | Allow speculative motion of more loads. |
| [[gcc -fsched-spec-load|-fsched-spec-load]] | Allow speculative motion of some loads. |
| [[gcc -fsched-spec|-fsched-spec]] | Allow speculative motion of non-loads. |
| [[gcc -fsched-stalled-insns-dep|-fsched-stalled-insns-dep]] | Set dependence distance checking in premature scheduling of queued insns. |
| [[gcc -fsched-stalled-insns|-fsched-stalled-insns]] | Allow premature scheduling of queued insns. |
| [[gcc -fsched2-use-superblocks|-fsched2-use-superblocks]] | If scheduling post reload, do superblock scheduling. |
| [[gcc -fschedule-fusion|-fschedule-fusion]] | Perform a target dependent instruction fusion optimization pass. |
| [[gcc -fschedule-insns2|-fschedule-insns2]] | Reschedule instructions after register allocation. |
| [[gcc -fschedule-insns|-fschedule-insns]] | Reschedule instructions before register allocation. |
| [[gcc -fsection-anchors|-fsection-anchors]] | Access data in the same section from shared anchor points. |
| [[gcc -fsel-sched-pipelining-outer-loops|-fsel-sched-pipelining-outer-loops]] | Perform software pipelining of outer loops during selective scheduling. |
| [[gcc -fsel-sched-pipelining|-fsel-sched-pipelining]] | Perform software pipelining of inner loops during selective scheduling. |
| [[gcc -fsel-sched-reschedule-pipelined|-fsel-sched-reschedule-pipelined]] | Reschedule pipelined regions without pipelining. |
| [[gcc -fselective-scheduling2|-fselective-scheduling2]] | Run selective scheduling after reload. |
| [[gcc -fselective-scheduling|-fselective-scheduling]] | Schedule instructions using selective scheduling algorithm. |
| [[gcc -fsemantic-interposition|-fsemantic-interposition]] | Allow interposing function (or variables) by ones with different semantics (or initializer) respectively by dynamic linker. |
| [[gcc -fshort-enums|-fshort-enums]] | Use the narrowest integer type possible for enumeration types. |
| [[gcc -fshort-wchar|-fshort-wchar]] | Force the underlying type for "wchar_t" to be "unsigned short". |
| [[gcc -fshrink-wrap-separate|-fshrink-wrap-separate]] | Shrink-wrap parts of the prologue and epilogue separately. |
| [[gcc -fshrink-wrap|-fshrink-wrap]] | Emit function prologues only before parts of the function that need it, rather than at the top of the function. |
| [[gcc -fsignaling-nans|-fsignaling-nans]] | Disable optimizations observable by IEEE signaling NaNs. |
| [[gcc -fsigned-zeros|-fsigned-zeros]] | Disable floating point optimizations that ignore the IEEE signedness of zero. |
| [[gcc -fsimd-cost-model|-fsimd-cost-model=]] | Specifies the vectorization cost model for code marked with a simd directive. |
| [[gcc -fsingle-precision-constant|-fsingle-precision-constant]] | Convert floating point constants to single precision constants. |
| [[gcc -fsplit-ivs-in-unroller|-fsplit-ivs-in-unroller]] | Split lifetimes of induction variables when loops are unrolled. |
| [[gcc -fsplit-loops|-fsplit-loops]] | Perform loop splitting. |
| [[gcc -fsplit-paths|-fsplit-paths]] | Split paths leading to loop backedges. |
| [[gcc -fsplit-wide-types-early|-fsplit-wide-types-early]] | Split wide types into independent registers earlier. |
| [[gcc -fsplit-wide-types|-fsplit-wide-types]] | Split wide types into independent registers. |
| [[gcc -fssa-backprop|-fssa-backprop]] | Enable backward propagation of use properties at the SSA level. |
| [[gcc -fssa-phiopt|-fssa-phiopt]] | Optimize conditional patterns using SSA PHI nodes. |
| [[gcc -fstack-check|-fstack-check=]] | Insert stack checking code into the program. |
| [[gcc -fstack-clash-protection|-fstack-clash-protection]] | Insert code to probe each page of stack space as it is allocated to protect from stack-clash style attacks. |
| [[gcc -fstack-protector-all|-fstack-protector-all]] | Use a stack protection method for every function. |
| [[gcc -fstack-protector-explicit|-fstack-protector-explicit]] | Use stack protection method only for functions with the stack_protect attribute. |
| [[gcc -fstack-protector-strong|-fstack-protector-strong]] | Use a smart stack protection method for certain functions. |
| [[gcc -fstack-protector|-fstack-protector]] | Use propolice as a stack protection method. |
| [[gcc -fstack-reuse|-fstack-reuse=]] | Set stack reuse level for local variables. |
| [[gcc -fstdarg-opt|-fstdarg-opt]] | Optimize amount of stdarg registers saved to stack at start of function. |
| [[gcc -fstore-merging|-fstore-merging]] | Merge adjacent stores. |
| [[gcc -fstrict-aliasing|-fstrict-aliasing]] | Assume strict aliasing rules apply. |
| [[gcc -fstrict-enums|-fstrict-enums]] | Assume that values of enumeration type are always within the minimum range of that type. |
| [[gcc -fstrict-volatile-bitfields|-fstrict-volatile-bitfields]] | Force bitfield accesses to match their type width. |
| [[gcc -fthread-jumps|-fthread-jumps]] | Perform jump threading optimizations. |
| [[gcc -ftoplevel-reorder|-ftoplevel-reorder]] | Reorder top level functions, variables, and asms. |
| [[gcc -ftracer|-ftracer]] | Perform superblock formation via tail duplication. |
| [[gcc -ftrapping-math|-ftrapping-math]] | Assume floating-point operations can trap. |
| [[gcc -ftrapv|-ftrapv]] | Trap for signed overflow in addition, subtraction and multiplication. |
| [[gcc -ftree-bit-ccp|-ftree-bit-ccp]] | Enable SSA-BIT-CCP optimization on trees. |
| [[gcc -ftree-builtin-call-dce|-ftree-builtin-call-dce]] | Enable conditional dead code elimination for builtin calls. |
| [[gcc -ftree-ccp|-ftree-ccp]] | Enable SSA-CCP optimization on trees. |
| [[gcc -ftree-ch|-ftree-ch]] | Enable loop header copying on trees. |
| [[gcc -ftree-coalesce-vars|-ftree-coalesce-vars]] | Enable SSA coalescing of user variables. |
| [[gcc -ftree-copy-prop|-ftree-copy-prop]] | Enable copy propagation on trees. |
| [[gcc -ftree-cselim|-ftree-cselim]] | Transform condition stores into unconditional ones. |
| [[gcc -ftree-dce|-ftree-dce]] | Enable SSA dead code elimination optimization on trees. |
| [[gcc -ftree-dominator-opts|-ftree-dominator-opts]] | Enable dominator optimizations. |
| [[gcc -ftree-dse|-ftree-dse]] | Enable dead store elimination. |
| [[gcc -ftree-forwprop|-ftree-forwprop]] | Enable forward propagation on trees. |
| [[gcc -ftree-fre|-ftree-fre]] | Enable Full Redundancy Elimination (FRE) on trees. |
| [[gcc -ftree-loop-distribute-patterns|-ftree-loop-distribute-patterns]] | Enable loop distribution for patterns transformed into a library call. |
| [[gcc -ftree-loop-distribution|-ftree-loop-distribution]] | Enable loop distribution on trees. |
| [[gcc -ftree-loop-if-convert|-ftree-loop-if-convert]] | Convert conditional jumps in innermost loops to branchless equivalents. |
| [[gcc -ftree-loop-im|-ftree-loop-im]] | Enable loop invariant motion on trees. |
| [[gcc -ftree-loop-ivcanon|-ftree-loop-ivcanon]] | Create canonical induction variables in loops. |
| [[gcc -ftree-loop-optimize|-ftree-loop-optimize]] | Enable loop optimizations on tree level. |
| [[gcc -ftree-loop-vectorize|-ftree-loop-vectorize]] | Enable loop vectorization on trees. |
| [[gcc -ftree-lrs|-ftree-lrs]] | Perform live range splitting during the SSA- >normal pass. |
| [[gcc -ftree-parallelize-loops|-ftree-parallelize-loops=]] | Enable automatic parallelization of loops. |
| [[gcc -ftree-partial-pre|-ftree-partial-pre]] | In SSA-PRE optimization on trees, enable partial- partial redundancy elimination. |
| [[gcc -ftree-phiprop|-ftree-phiprop]] | Enable hoisting loads from conditional pointers. |
| [[gcc -ftree-pre|-ftree-pre]] | Enable SSA-PRE optimization on trees. |
| [[gcc -ftree-pta|-ftree-pta]] | Perform function-local points-to analysis on trees. |
| [[gcc -ftree-reassoc|-ftree-reassoc]] | Enable reassociation on tree level. |
| [[gcc -ftree-scev-cprop|-ftree-scev-cprop]] | Enable copy propagation of scalar-evolution information. |
| [[gcc -ftree-sink|-ftree-sink]] | Enable SSA code sinking on trees. |
| [[gcc -ftree-slp-vectorize|-ftree-slp-vectorize]] | Enable basic block vectorization (SLP) on trees. |
| [[gcc -ftree-slsr|-ftree-slsr]] | Perform straight-line strength reduction. |
| [[gcc -ftree-sra|-ftree-sra]] | Perform scalar replacement of aggregates. |
| [[gcc -ftree-switch-conversion|-ftree-switch-conversion]] | Perform conversions of switch initializations. |
| [[gcc -ftree-tail-merge|-ftree-tail-merge]] | Enable tail merging on trees. |
| [[gcc -ftree-ter|-ftree-ter]] | Replace temporary expressions in the SSA->normal pass. |
| [[gcc -ftree-vectorize|-ftree-vectorize]] | Enable vectorization on trees. |
| [[gcc -ftree-vrp|-ftree-vrp]] | Perform Value Range Propagation on trees. |
| [[gcc -ftrivial-auto-var-init|-ftrivial-auto-var-init=]] | Add initializations to automatic variables. |
| [[gcc -funconstrained-commons|-funconstrained-commons]] | Assume common declarations may be overridden with ones with a larger trailing array. |
| [[gcc -funreachable-traps|-funreachable-traps]] | Trap on __builtin_unreachable instead of using it for optimization. |
| [[gcc -funroll-all-loops|-funroll-all-loops]] | Perform loop unrolling for all loops. |
| [[gcc -funroll-loops|-funroll-loops]] | Perform loop unrolling when iteration count is known. |
| [[gcc -funsafe-math-optimizations|-funsafe-math-optimizations]] | Allow math optimizations that may violate IEEE or ISO standards. |
| [[gcc -funswitch-loops|-funswitch-loops]] | Perform loop unswitching. |
| [[gcc -funwind-tables|-funwind-tables]] | Just generate unwind tables for exception handling. |
| [[gcc -fvar-tracking-assignments-toggle|-fvar-tracking-assignments-toggle]] | Toggle -fvar-tracking-assignments. |
| [[gcc -fvar-tracking-assignments|-fvar-tracking-assignments]] | Perform variable tracking by annotating assignments. |
| [[gcc -fvar-tracking-uninit|-fvar-tracking-uninit]] | Perform variable tracking and also tag variables that are uninitialized. |
| [[gcc -fvar-tracking|-fvar-tracking]] | Perform variable tracking. |
| [[gcc -fvariable-expansion-in-unroller|-fvariable-expansion-in-unroller]] | Apply variable expansion when loops are unrolled. |
| [[gcc -fvect-cost-model|-fvect-cost-model=]] | Specifies the cost model for vectorization. |
| [[gcc -fversion-loops-for-strides|-fversion-loops-for-strides]] | Version loops based on whether indices have a stride of one. |
| [[gcc -fvpt|-fvpt]] | Use expression value profiles in optimizations. |
| [[gcc -fweb|-fweb]] | Construct webs and split unrelated uses of single variable. |
| [[gcc -fwrapv-pointer|-fwrapv-pointer]] | Assume pointer overflow wraps around. |
| [[gcc -fwrapv|-fwrapv]] | Assume signed arithmetic overflow wraps around. |
| [[gcc -gstatement-frontiers|-gstatement-frontiers]] | Emit progressive recommended breakpoint locations. |

## Related
- [[GCC]]
- [[Compiler Flags]]

## My notes


## Sources
- `arm-none-eabi-gcc 13.3.1` `--help=CLASS` output (GNU Tools for STM32); GCC manual, Invoking GCC
