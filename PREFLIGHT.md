# Platform preflight evidence

Pinned source11198427a1170654ca646dd20d96c8f349bca2bd, kohler/masstree-beta.

1. Nativebootstrap.sh stopped because `aclocal` is not installed. No benchmark ran.
2. Direct `autoconf`, `autoheader`, and `configure` succeed without changing tracked upstream source. Configure macros are present in configure.ac.
3. Native ARM `make -j2 unit-mt` fails on x86 assembly constraints/instructions (`+q`, `rdpmc`, `rdtsc`) and stale active_epoch/globalepoch declarations in unit-mt.cc. This is a local build observation, not a tree-correctness result.
4. Existing Rosetta can execute x86_64. A separate same-pin checkout configured with Apple clang `-arch x86_64` builds the documented `mttest` target, and `mttest --help` runs.
5. The original application driver links unchanged source headers/library from this x86 build. It defines current relaxed_atomic epoch globals and exercises the binary-key API. It does not modify the upstream source or run the stale unit-mt target.

All sixteen first census executions complete. Native source matches its pin; source is not vendored and no executable is distributed. Compiler/bootstrap/configure logs remain in the private acquisition directory. The public deterministic inputs/stdout/stderr and hashes support the reported outcomes. No native ARM execution, performance, concurrency, network or durability claim is made.
