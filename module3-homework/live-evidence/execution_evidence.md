# Module 3 ? Live Execution Evidence

Verification time: 2026-12-20T07:03:13.124547+08:00
Project: project-e00h0kf3pr003szk4n7ndp
Run: hw3-pilot-20261220

Orders planned: 200
Jobs verified successful: 8/8
All Jobs successful: True

| Batch | Orders | Job ID | State | Exit | Runtime (s) |
|---|---|---|---|---:|---:|
| batch-01 | k01-k25 | aijob-e00pb19ky4dwydmf8z | COMPLETED | 0 | 197.273818 |
| batch-02 | k26-k50 | aijob-e00mk19bhvm8nq47m2 | COMPLETED | 0 | 195.34761 |
| batch-03 | k51-k75 | aijob-e00tf1xmv07nbms1xc | COMPLETED | 0 | 197.002224 |
| batch-04 | k76-k100 | aijob-e00x5fhdq0n7jfsknv | COMPLETED | 0 | 195.167187 |
| batch-05 | k101-k125 | aijob-e00f4j54b0w52dtx63 | COMPLETED | 0 | 198.439211 |
| batch-06 | k126-k150 | aijob-e00ndx217kfpvrfjay | COMPLETED | 0 | 197.134316 |
| batch-07 | k151-k175 | aijob-e00gqf0y515h9jbrc4 | COMPLETED | 0 | 194.456512 |
| batch-08 | k176-k200 | aijob-e00jtnajfvzzjs5xn3 | COMPLETED | 0 | 196.715233 |

## Scope and limitations

Each Job was configured for H100 SXM Spot/preemptible execution, using the same worker image and Object Storage bucket volume.
The worker command ran text and illustration steps.
This report verifies Job states and metadata; it does not independently count every stored PNG or establish interruption/recovery.
Paid picture-review acceptance and actual billed cost are not measured here.
