# Binary-safe application keys, checked against a real ordered tree

The strong compact escape and ordinary hex codecs both retain exact logical point identity, full tuple order and every ordered first-field query in this authored census. Both work on all four common-prefix layouts. The unchanged Masstree implementation returns exactly what an independent encoded-byte oracle predicts, including the unsafe codecs' undesirable application outcomes. No Masstree defect is claimed.

At zero common-prefix bytes, escape uses77,350submittedkeybytes versus91,970forhex:14,620fewer,15.896%less. At commonprefix lengths8,32,64 the same absolute saving becomes9.762%,4.524%,2.637%. These are encoded keypayload counts across7225logicalrecords, not measured resident memory, cache behavior, throughput or compressedwirecost. The escape codec need not be smaller for every input (zero-heavy fields can cost more than hex).

Unsafe delimiter encoding overwrites525logical identities per layout and returns27/85orderedqueriesexactly. The length-prefix control is injective with no point-identity loss, but changes tuple ordering; all85querymemberships are correct while none has the exact logical second-field order. Distinguish membership from ordering instead of calling these empty or missing queries.

Independent checks cover16actualsource-tree executions,115600pointlookups,113500returnedfullscanrows and1360prefixqueries, plus all input/stdout hashes. Every native output agrees with the encoded-byte oracle. The primary strong-codec logical-equality claim passes this finite census; it is not a novel tree algorithm or general empirical performance result.

Execution uses pinnedupstream11198427a1170654ca646dd20d96c8f349bca2bd compiledx86_64 and run under existingRosetta onarm64macOS, assertionsenabled, singlethreaded, no disk/network/concurrency experiment. Fullpaper/README/license read; nativeportabilitypreflightfailures retained. No human experiment or author endorsement.
