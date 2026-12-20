# Module 3 — Factory Scale Challenge
## Final Homework Report

**Status: Partial completion — batch generation verified; recovery and paid-review evidence outstanding.**

### Execution results

The live run processed 200 records across eight sequential H100 Spot/preemptible jobs. All eight jobs completed successfully with exit code 0.

| Batch | Orders | Job ID | Status | Runtime (seconds) |
|---|---|---|---|---:|
| 01 | k01–k25 | aijob-e00pb19ky4dwydmf8z | Completed | 197.274 |
| 02 | k26–k50 | aijob-e00mk19bhvm8nq47m2 | Completed | 195.348 |
| 03 | k51–k75 | aijob-e00tf1xmv07nbms1xc | Completed | 197.002 |
| 04 | k76–k100 | aijob-e00x5fhdq0n7jfsknv | Completed | 195.167 |
| 05 | k101–k125 | aijob-e00f4j54b0w52dtx63 | Completed | 198.439 |
| 06 | k126–k150 | aijob-e00ndx217kfpvrfjay | Completed | 197.134 |
| 07 | k151–k175 | aijob-e00gqf0y515h9jbrc4 | Completed | 194.457 |
| 08 | k176–k200 | aijob-e00jtnajfvzzjs5xn3 | Completed | 196.715 |

- Completed records: **200/200**
- Successful jobs: **8/8**
- Logged illustration events: **200**
- Unique logged illustration IDs: **200**
- Missing or unexpected IDs in the verified manifest: **0**
- Maximum parallel jobs: **1**
- Sum of individual job runtimes: **1,571.536 seconds (26 minutes, 11.536 seconds)**
- First submission to end of run: **104.315621 minutes wall-clock time**
- Eight representative PNGs were independently downloaded and verified, according to the project summary.

### Question 1 — How many minutes elapsed from the first Job submission to the end of your run?

**Answer: 104.315621 minutes.**

This is the recorded wall-clock span. It includes time between sequential jobs and is different from the sum of individual job execution runtimes.

### Question 2 — What was the highest number of Spot Jobs running at the same time?

**Answer: 1.**

The eight jobs ran sequentially.

### Question 3 — What was the estimated cost of the illustration run, including recovery and reviews, in USD?

**Answer: Approximately US$0.35 for the eight measured jobs.**

Calculation:

`1,571.536 / 3,600 × US$0.81 = US$0.3536`

The estimate uses the quoted US$0.81/hour planning rate. It is not an actual provider invoice and does not include verified charges for live recovery, paid picture reviews, storage, disks, networking, or other project activity. The actual all-inclusive project cost remains unverified.

### Question 4 — How many previously saved pictures did the replacement Job draw again?

**Answer: Unknown; no verified live replacement-job comparison is available.**

The offline recovery rehearsal is not equivalent to a live interruption and recovery. No verified before-and-after SHA-256 comparison is available to establish a regenerated-picture count. Therefore, zero is not claimed.

### Picture-review evaluation

The homework specifies judging each illustration against its own order brief, including the requested child-and-gift scene and the absence of lettering or logos.

The available evidence does not establish completed paid picture reviews, judge acceptance counts, or review charges. These results are not claimed.

### Requirement status

| Requirement | Status |
|---|---|
| Process 200 records | Verified |
| Generate illustrations using Spot jobs | Verified |
| Eight successful jobs | Verified |
| Record runtime and parallelism | Verified |
| Live interruption and recovery | Not demonstrated |
| Before-and-after no-redraw fingerprint proof | Not verified |
| Paid picture reviews | Not verified |
| Actual total provider billing | Not verified |

### Conclusion

The live batch-generation run successfully processed all 200 records through eight sequential H100 Spot jobs. Execution logs and the manifest support the reported completion, coverage, and runtime results.

The live interruption-and-recovery experiment, no-redraw fingerprint comparison, and paid picture-review evaluation remain outstanding based on the available evidence.

The US$0.35 figure is an estimate for the measured runtime of the eight listed jobs only. It is not the actual total project bill.
