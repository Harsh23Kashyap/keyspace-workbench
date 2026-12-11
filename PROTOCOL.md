# Prospective binary tuple-key and prefix-query audit

Frozen before corpus generation and real-tree execution. This is an application-layer correctness/encoded-size extension using unchanged Masstree; not a claim to improve its tree algorithm or reproduce historical throughput.

Question: can a compact zero-escaping tuple codec retain exact point lookup, tuple order and first-component prefix queries while using fewer encoded bytes than an ordinary hex codec? Include weak delimiter and injective-but-not-order-preserving length-prefix controls. Strong hex control is required; ties on correctness are expected by construction, not a new capability claim.

Finite authored census: every byte string of length0..3 overalphabet{0x00,0x01,0x2f,0xff},85strings; every orderedpair ofstrings,7225logicaltuples. Sort tuples by unsigned byte lexicographic order, then assign IDs0..7224. Fourcodecs:
- delimiter: rawfirst+0x00+rawsecond+0x00 (unsafe if fields contain zero).
- length: onebytelength+rawfirst+onebytelength+rawsecond (injective but sorts by length first).
- hex: lower-caseASCIIhex(first)+ASCII'/' +hex(second)+ASCII'/' (order-preserving reference;separator'/' sorts belowallhexcharacters).
- escape: replaceeveryfield0x00with0x00ff, terminateeachfieldwith0x0000; concatenatefields (order-preserving binary reference candidate).

For each codec, prepend a fixed common byteprefix of length0,8,32,64 (byte0x70 repeated);16trees total. Insert all7225tuples in logical-ID order, storingIDasuint64value. Count preexisting encoded keys/overwrites; read every logical key back; scan entire tree; execute85queries, one per first component, beginning at commonprefix+encodedfirstfield and collecting the contiguous encodedprefix range. Compare query IDs/order with all logical tuples having that exact first field. If collisions overwrite IDs, retain the observed result; do not silently drop failing tuples.

Primary: all pointlookup/scan/prefix-query outputs from escape must equal hex and the independent logical oracle acrossallfourlayouts. An observed mismatch refutes the claim for this census; no retuning/reexecution on adjustedcases. Secondary: exact encoded-keybytes for allsubmittedlogicalrecords and for unique stored keys; compare escape-minus-hex at each commonprefix length. These are keypayloadbytes, not measured resident memory, throughput, scalability or serializedwirecost. Rawcase-levelrecords and failures retained. No statistical interval needed for a deterministic finitecensus.

Real execution: pinnedkohler/masstree-beta11198427a1170654ca646dd20d96c8f349bca2bd, unchangedheaders/library, assertionsenabled; own single-threadedC++driver builtx86_64Appleclang and executed under existingRosetta onarm64macOS. Freshprocess/tree percodec/layout. No concurrentupdates/disk/network/durabilityexperiment. NativeARMpreflightfailures retained. Independentvalidator reconstructs the corpus, codecs, final overwrite map, allpoint/scan/queryoutcomes and sizecounts without importing generatorlogic. Eachtree'sinput,stdout andstderr retained and hashed. Originalresults cannot be overwritten.

No human/userstudy, SOTAclaim, Masstreebugclaim, speedgain or endorsement. The paper's scans are explicitly nonatomic under concurrentwrites; that property is outside this single-threaded census.
