# Keyspace Workbench

A binary tuple-key and ordered-query application audit using unchanged Masstree.

[Interactive workbench](https://harsh23kashyap.github.io/keyspace-workbench/) · [Findings](FINDINGS.md) · [Prospective protocol](PROTOCOL.md) · [Paper notes](PAPER_NOTES.md) · [Platform preflight](PREFLIGHT.md)

Both zero escape and the ordinary hex reference preserve logical point identity, full tuple order and every ordered first-field query across four shared-prefix layouts. Escape uses77,350keybytes versus91,970forhex without a commonprefix:15.9%fewer here. The same absolute14,620bytesaving shrinks to2.64%with a64byteprefix. It is not always smaller for individual inputs; zero-heavy fields can cost more.

This is encoded keypayload size, not measured resident memory or speed. No new Masstree algorithm or correctness defect is claimed. Raw delimiter encoding loses525logicalidentities perlayout. Lengthprefix preservesidentity/membership but changes logical tuple ordering. The native tree exactly matches the independent encoded-byte oracle even for these unsafe application outcomes.

## Verify the saved evidence and run the site

Python3.14standard library; no language-model or API dependencies.

```sh
python3 study/validate.py --check
python3 study/project_site.py
node --check website/app.js
python3 -m http.server 4420 --directory website
```

The independent checker reconstructs the85byte-string/7225tuple census, every codec, final overwrite map, all115600pointlookups,113500returnedscanrows and1360prefixqueries. It checks every execution input/stdout hash and payload count. The site fetches one hash-checked condition at a time and exports a complete saved query brief. The local encoder is a visitor-input utility, not a live Masstree server. Eight-byte slice drawings are representation guides, not measured internal nodes.

## Reproduce the real-tree execution

The original run uses Apple Silicon macOS with existing Rosetta and Apple Clang x86_64. Native ARM portability limits are recorded in PREFLIGHT.md. It is singlethreaded with assertionsenabled. No throughput/scalability comparison is made.

In a fresh checkout, acquire the pinned upstream into `sources/upstream-x86`, generate its configure files and build its documented `mttest` target:

```sh
mkdir -p sources
git clone https://github.com/kohler/masstree-beta.git sources/upstream-x86
git -C sources/upstream-x86 checkout 11198427a1170654ca646dd20d96c8f349bca2bd
cd sources/upstream-x86
autoconf
autoheader
./configure CC='clang -arch x86_64' CXX='clang++ -arch x86_64 -std=c++14'
make -j2 mttest
cd ../..
```

Move the existing `results` directory to a distinct reference directory and create an empty `results`. Then run `python3 study/run.py`, `python3 study/validate.py`, `python3 study/project_site.py`. The driver is compiled against the unchanged pinned library; all16processes get fresh trees. It refuses to overwrite the first result. Keep all failures and reference results; do not tune the corpus after inspecting outcomes.

## Sources

Mao, Kohler and Morris, [Cache Craftiness for Fast Multicore Key-Value Storage](https://read.seas.harvard.edu/~kohler/pubs/mao12cache.pdf), EuroSys2012. All14pagesread; this is a methodological foundation, not the latest-paper claim. [Official source](https://github.com/kohler/masstree-beta), pinned11198427a1170654ca646dd20d96c8f349bca2bd. Upstream license/copyright attribution is retained in THIRD_PARTY_NOTICES.md. No source PDF, upstream source or executable is redistributed here, and no author endorsement is implied.

By Harsh Kashyap.
