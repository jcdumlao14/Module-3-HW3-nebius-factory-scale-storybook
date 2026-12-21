
<div align="left">

# Module 3 — Factory Scale Challenge

### Final Homework Report

**Batch Media Generation at Scale**

<p>
  <strong>Region:</strong> eu-north1
  &nbsp;|&nbsp;
  <strong>Platform:</strong> Nebius AI Jobs
  &nbsp;|&nbsp;
  <strong>GPU:</strong> H100 SXM Spot / Preemptible
</p>

<p>
  <strong>Project Status: PARTIAL COMPLETION</strong>
</p>

</div>

---

## 1. Executive Summary

The live batch-generation portion of the Factory Scale Challenge successfully processed **200 orders across eight sequential H100 Spot Jobs**.

All eight Jobs completed successfully with exit code `0`. The worker logs recorded 200 illustration-generation events corresponding to 200 unique order IDs, with no missing or unexpected IDs in the verified manifest.

The measured wall-clock duration from the first Job submission to the completion of the final Job was **104.316 minutes**. The combined execution time of the eight Jobs was **1,571.536 seconds**, with a maximum concurrency of one Job.

However, the complete challenge was not demonstrated. A controlled Spot interruption and replacement Job, before-and-after image fingerprint comparison, and paid picture-review evaluation remain outstanding.

This report distinguishes verified execution evidence from estimates and requirements that have not yet been demonstrated.

## 2. Execution Summary

Eight sequential H100 SXM Spot Jobs processed the 200 orders in batches of 25.

### Batch Execution Results

<table>
  <thead>
    <tr>
      <th>Batch</th>
      <th>Orders</th>
      <th>Job ID</th>
      <th>Status</th>
      <th align="right">Runtime</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>01</td><td>k01–k25</td><td><code>aijob-e00pb19ky4dwydmf8z</code></td><td>Completed</td><td align="right">197.274 s</td></tr>
    <tr><td>02</td><td>k26–k50</td><td><code>aijob-e00mk19bhvm8nq47m2</code></td><td>Completed</td><td align="right">195.348 s</td></tr>
    <tr><td>03</td><td>k51–k75</td><td><code>aijob-e00tf1xmv07nbms1xc</code></td><td>Completed</td><td align="right">197.002 s</td></tr>
    <tr><td>04</td><td>k76–k100</td><td><code>aijob-e00x5fhdq0n7jfsknv</code></td><td>Completed</td><td align="right">195.167 s</td></tr>
    <tr><td>05</td><td>k101–k125</td><td><code>aijob-e00f4j54b0w52dtx63</code></td><td>Completed</td><td align="right">198.439 s</td></tr>
    <tr><td>06</td><td>k126–k150</td><td><code>aijob-e00ndx217kfpvrfjay</code></td><td>Completed</td><td align="right">197.134 s</td></tr>
    <tr><td>07</td><td>k151–k175</td><td><code>aijob-e00gqf0y515h9jbrc4</code></td><td>Completed</td><td align="right">194.457 s</td></tr>
    <tr><td>08</td><td>k176–k200</td><td><code>aijob-e00jtnajfvzzjs5xn3</code></td><td>Completed</td><td align="right">196.715 s</td></tr>
  </tbody>
</table>


<h2>Representative Illustration Results</h2>

<p>
  The following images are representative outputs from the
  Module 3 Factory Scale Challenge. Each image was selected
  from a different completed batch.
</p>

<div align="center">
  <table>
    <tr>
      <td align="center" width="50%">
        <strong>Batch 03 — Order k51</strong>
        <br><br>
        <img
          src="https://raw.githubusercontent.com/jcdumlao14/Module-3-HW3-nebius-factory-scale-storybook/main/illustration%20results/batch-03.png"
          alt="Representative illustration from Batch 03, Order k51"
          width="100%"
        />
      </td>
      <td align="center" width="50%">
        <strong>Batch 04 — Order k100</strong>
        <br><br>
        <img
          src="https://raw.githubusercontent.com/jcdumlao14/Module-3-HW3-nebius-factory-scale-storybook/main/illustration%20results/batch-04.png"
          alt="Representative illustration from Batch 04, Order k100"
          width="100%"
        />
      </td>
    </tr>
  </table>
</div>

<p align="center">
  <em>
    Representative illustration outputs from two of the eight
    successfully completed H100 Spot batches.
  </em>
</p>

### Execution Metrics

<table>
  <thead>
    <tr>
      <th>Metric</th>
      <th align="right">Result</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Expected orders</td><td align="right">200</td></tr>
    <tr><td>Orders covered by eight batches</td><td align="right">200</td></tr>
    <tr><td>Successful Jobs</td><td align="right">8 of 8</td></tr>
    <tr><td>Jobs with exit code 0</td><td align="right">8 of 8</td></tr>
    <tr><td>Logged illustration events</td><td align="right">200</td></tr>
    <tr><td>Unique logged order IDs</td><td align="right">200</td></tr>
    <tr><td>Missing IDs in verified manifest</td><td align="right">0</td></tr>
    <tr><td>Unexpected IDs in verified manifest</td><td align="right">0</td></tr>
    <tr><td>Maximum concurrent Jobs</td><td align="right">1</td></tr>
    <tr><td>Combined Job execution time</td><td align="right">1,571.536 seconds</td></tr>
    <tr><td>Total run wall-clock time</td><td align="right">104.316 minutes</td></tr>
  </tbody>
</table>

Eight representative PNG files, one from each batch, were independently downloaded and verified, as recorded in the project summary.

**Evidence limitation:** The 200 illustration events are supported by worker logs and batch evidence. They represent worker-reported successful save operations; they are not an independent inventory and integrity verification of all 200 images in Object Storage.

## 3. Homework Questions and Answers

### Question 1 — How many minutes elapsed from the first Job submission to the end of the run?

<p><strong>Answer: 104.316 minutes.</strong></p>

This is the recorded wall-clock duration from the first Job submission to the completion of the eighth and final Job.

**Recorded timestamps:**

- First Job created: December 19, 2026, 21:16:45 UTC
- Final Job completed: December 19, 2026, 23:01:04 UTC
- Total elapsed time: approximately 104.316 minutes

This measurement includes the time between sequential Jobs. It differs from the sum of individual Job execution runtimes.

### Question 2 — What was the highest number of Spot Jobs running at the same time?

<p><strong>Answer: 1.</strong></p>

All eight Jobs were executed sequentially. No overlapping Job execution was recorded.

### Question 3 — What was the estimated cost of the illustration run, including recovery and reviews, in USD?

<p><strong>Answer: The exact all-inclusive cost has not been established.</strong></p>

The eight measured Job runtimes totalled 1,571.536 seconds, equivalent to approximately 0.4365 GPU-hours.

Two runtime-based estimates can be calculated using the available pricing references.

<details>
  <summary><strong>Estimate A — Quoted planning rate of US$0.81 per hour</strong></summary>

  <p>Calculation:</p>

  <pre>
1,571.536 / 3,600 × US$0.81
= US$0.3536
≈ US$0.35
  </pre>

  This is an estimate using the quoted planning rate, not a verified provider charge.

</details>

<details>
  <summary><strong>Estimate B — Effective H100 rate derived from displayed usage</strong></summary>

  <p>The Nebius Usage page for November 20–December 20, 2026, displayed approximately 2.10 preemptible H100 GPU-hours costing US$3.31.</p>

  <pre>
US$3.31 / 2.10 GPU-hours
≈ US$1.576 per GPU-hour

0.4365 GPU-hours × US$1.576
≈ US$0.69
  </pre>

  This is an indicative runtime-based GPU estimate, not a verified charge for this specific homework run.

</details>

The two estimates use different pricing bases. They should not be treated as interchangeable or as verified charges for this particular homework run.

### Account-Level Billing Reference

The Nebius Usage page displayed the following figures for the selected billing period:

<table>
  <tbody>
    <tr><td>Subtotal</td><td align="right">US$5.76</td></tr>
    <tr><td>VAT</td><td align="right">US$1.09</td></tr>
    <tr><td><strong>Displayed total</strong></td><td align="right"><strong>US$6.84</strong></td></tr>
    <tr><td>Preemptible H100 GPU usage</td><td align="right">2.10 GPU-hours</td></tr>
    <tr><td>Preemptible H100 GPU charge</td><td align="right">US$3.31</td></tr>
  </tbody>
</table>

These are account-level billing figures for the selected period, not the attributable cost of the eight homework Jobs. Other compute, disk, storage, and GPU usage may be included.

**Cost limitation:** Neither runtime estimate includes verified charges for a live recovery experiment or paid picture reviews. No paid picture reviews were verified, and the actual all-inclusive provider cost attributable to this challenge remains unknown.

### Question 4 — How many previously saved pictures did the replacement Job generate again?

<p><strong>Answer: Unknown; a verified live replacement-Job comparison is unavailable.</strong></p>

The initial eight Jobs completed successfully, but the required controlled interruption and live replacement-Job recovery experiment were not demonstrated.

The project contains an offline recovery rehearsal. However, an offline simulation is not evidence of an actual Spot interruption, cancellation, replacement Job, or recovery execution.

No verified before-and-after image fingerprint comparison is available to establish how many previously saved pictures were generated again.

Therefore, the answer must remain **unknown, not zero**.

## 4. Illustration Generation Verification

The combined worker logs and batch evidence report:

<table>
  <thead>
    <tr>
      <th>Verification Item</th>
      <th align="right">Result</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Expected orders</td><td align="right">200</td></tr>
    <tr><td>Logged illustration events</td><td align="right">200</td></tr>
    <tr><td>Unique order IDs</td><td align="right">200</td></tr>
    <tr><td>Missing IDs in logs</td><td align="right">0</td></tr>
    <tr><td>Unexpected IDs</td><td align="right">0</td></tr>
    <tr><td>Successful batches</td><td align="right">8 of 8</td></tr>
    <tr><td>Errors reported by batch verification</td><td align="right">0</td></tr>
  </tbody>
</table>

The worker logs record each illustration step after the PNG save operation returns.

Eight representative PNG files, one per batch, were independently downloaded and verified.

These results support 200 successful worker-reported illustration save operations. They do not independently establish that every expected image is present, readable, and intact in Object Storage.

## 5. Picture-Review Evaluation

The homework requires evaluating each generated picture against its corresponding order brief.

The review criteria include:

- The image should match the order's prompt and wishlist.
- The scene should show a child using the requested gift.
- The image should not contain lettering or logos.
- Each picture should be judged against its own order requirements.

The available evidence does not establish completed paid picture reviews, judge acceptance counts, or review charges.

### Review Results

<table>
  <thead>
    <tr>
      <th>Review Metric</th>
      <th>Result</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Verified paid picture reviews</td><td>0 recorded</td></tr>
    <tr><td>Verified accepted illustrations</td><td>Not established</td></tr>
    <tr><td>Verified review costs</td><td>Not established</td></tr>
  </tbody>
</table>

A zero recorded review count means that no completed reviews are verified in the available evidence. It does not mean that all pictures failed evaluation.

## 6. Homework Requirement Status

<table>
  <thead>
    <tr>
      <th>Requirement</th>
      <th>Evidence or Result</th>
      <th>Status</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Process 200 orders</td><td>200 illustration events logged</td><td>Verified</td></tr>
    <tr><td>Execute text and illustration worker steps</td><td>Both steps used in the eight Jobs</td><td>Verified</td></tr>
    <tr><td>Divide work into quota-sized batches</td><td>Eight batches of 25 orders</td><td>Verified</td></tr>
    <tr><td>Use Spot GPU Jobs</td><td>Eight H100 SXM Spot Jobs</td><td>Verified</td></tr>
    <tr><td>Complete all initial batch Jobs</td><td>Eight Jobs returned exit code 0</td><td>Verified</td></tr>
    <tr><td>Record runtime and concurrency</td><td>Execution evidence and timestamps available</td><td>Verified</td></tr>
    <tr><td>Demonstrate controlled Spot interruption</td><td>No live interruption demonstrated</td><td>Outstanding</td></tr>
    <tr><td>Cancel and wait for interrupted Job</td><td>Not demonstrated</td><td>Outstanding</td></tr>
    <tr><td>Capture saved-image IDs and fingerprints before recovery</td><td>No verified recovery snapshot</td><td>Outstanding</td></tr>
    <tr><td>Submit a replacement Job for missing IDs only</td><td>No replacement Job completed</td><td>Outstanding</td></tr>
    <tr><td>Compare original and replacement image fingerprints</td><td>No verified comparison available</td><td>Outstanding</td></tr>
    <tr><td>Establish the number of regenerated pictures</td><td>Cannot be established</td><td>Unknown</td></tr>
    <tr><td>Perform paid picture reviews</td><td>No verified reviews recorded</td><td>Outstanding</td></tr>
    <tr><td>Establish judge acceptance count</td><td>No verified acceptance results</td><td>Outstanding</td></tr>
    <tr><td>Establish actual all-inclusive provider billing</td><td>Exact attributable cost not isolated</td><td>Outstanding</td></tr>
  </tbody>
</table>

## 7. Supporting Evidence and Project Artifacts

The repository contains supporting evidence for the completed batch-generation work.

### Live Execution Evidence

- `live-evidence/execution_evidence.md` — Human-readable Job execution verification.
- `live-evidence/execution_evidence.csv` — Job IDs, states, exit codes, timestamps, and runtime.
- `live-evidence/execution_evidence.json` — Machine-readable execution evidence.
- `live-evidence/illustration_generation_evidence.md` — Illustration event counts and batch verification.
- `live-evidence/illustration_generation_manifest.csv` — Batch-level generation manifest.

### Job Receipts and Logs

- `live-evidence/receipts/` — Individual JSON receipts for batches 01–08.
- `live-evidence/logs/all_batches_combined.log` — Combined worker logs.
- `live-evidence/logs/log_analysis_summary.txt` — Summary of log verification.
- `live-evidence/shards/` — Batch-level CSV evidence for batches 02–08.

### Submission and Results

- `submission/final-homework-summary.json` — Machine-readable final homework results.
- `submission/illustration-results.csv` — Batch-level illustration results.
- `submission/illustration-results.md` — Human-readable illustration results.
- `illustration-results.ipynb` — Notebook displaying representative generated illustrations.
- `final-evidence/illustration-results-gallery.png` — Illustration gallery.
- `summary.json` — Consolidated project execution and verification summary.

## 8. Conclusion

The live batch-generation portion of the Module 3 Factory Scale Challenge successfully processed 200 orders using eight sequential H100 SXM Spot Jobs. All eight Jobs completed with exit code 0, and the available worker logs and batch evidence support 200 unique illustration-generation events.

The measured wall-clock duration was approximately **104.316 minutes**, with a maximum concurrency of one Job.

The runtime-based cost estimates are approximately **US$0.35** using the quoted US$0.81/hour planning rate and **US$0.69** using the effective H100 rate derived from the displayed usage figures. Neither amount is a verified all-inclusive project bill.

The live interruption-and-recovery experiment, no-redraw fingerprint comparison, and paid picture-review evaluation remain outstanding based on the available evidence. These requirements are explicitly identified as incomplete rather than represented as successful.

**Final Assessment**

The initial 200-order batch-generation workload was completed and documented.

The full Factory Scale Challenge remains partially completed pending:

1. Live Spot interruption and recovery verification.
2. Image-integrity and no-redraw fingerprint comparison.
3. Picture-review evaluation.
4. Actual attributable provider-cost reconciliation.

## 🎄 Christmas Video Showcase

In addition to the Factory Scale Challenge, here are two Christmas video projects created using AI media-generation tools.

### 🎶 1. Christmas Caroling with Music

[▶ Watch Christmas Caroling with Music](https://storage.eu-north1.nebius.cloud/production-ai-agents-media-jcd-2026/christmas-video-audio/christmas-caroling-with-music.mp4?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=NAKII4HWKU2JXZJ17JE1%2F20261221%2Feu-north1%2Fs3%2Faws4_request&X-Amz-Date=20261221T084121Z&X-Amz-Expires=3600&X-Amz-Signature=646fea692b187f02a71b19aea346481eb48b176a4ecbe16f0ab6a9dbc6158ad2&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject)

### 🕯️ 2. Simbang Gabi with Music

[▶ Watch Simbang Gabi with Music](https://storage.eu-north1.nebius.cloud/production-ai-agents-media-jcd-2026/christmas-video-audio/simbang-gabi-with-music.mp4?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Content-Sha256=UNSIGNED-PAYLOAD&X-Amz-Credential=NAKI3C3XO2H41DTQDKUC%2F20261221%2Feu-north1%2Fs3%2Faws4_request&X-Amz-Date=20261221T084153Z&X-Amz-Expires=3600&X-Amz-Signature=f7c3f167efa856f493167cac058a41094385bf77f3019f6628ac116b7aeeda17&X-Amz-SignedHeaders=host&x-amz-checksum-mode=ENABLED&x-id=GetObject)

## Acknowledgment

Songs MP3

Silent Night (choral).ogg 
https://commons.wikimedia.org/wiki/File:Silent_Night_(choral).ogg

Ang Pasko ay Sumapit -MP3
https://audio.com/nyl-anuj/audio/ang-pasko-ay-sumapit


<div align="left">

**Module 3 — Factory Scale Challenge**

*Final Homework Report · Batch Media Generation at Scale*

</div>
