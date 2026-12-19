# Module 3 – HW3: Nebius Factory Scale Storybook

A batched AI storybook-generation workflow for the Nebius Production AI Agents course, Module 3 Factory Scale Challenge.

## Project objectives

- Process 200 personalized children's storybook orders.
- Prepare text and illustration prompts for each order.
- Split orders into eight batches of 25.
- Run text and illustration generation using Nebius Spot GPU Jobs.
- Demonstrate intentional interruption and recovery.
- Verify image integrity and prevent unnecessary regeneration.
- Review illustrations and measure acceptance rate.
- Record runtime, GPU costs, review costs, and recovery evidence.

## Repository contents

- `module3-homework/kids_module3.csv` – prepared order data.
- `module3-homework/batches/` – eight batches of 25 orders.
- `module3-homework/course_code/` – course workflow and recovery scripts.
- `module3-homework/config.json` – execution configuration.
- `module3-homework/final-evidence/` – offline test and rehearsal evidence.
- Verification and recovery rehearsal scripts.

## Current status

Offline preparation and automated tests have passed.

**Live cloud execution is pending.** The 200 cloud illustrations, intentional live interruption, replacement Job, live picture reviews, actual runtime, and final all-in cost have not yet been recorded.

Offline simulation results are not represented as live cloud results.

## Budget guard

The planned maximum budget is USD 5.00. Live execution and paid reviews require a verified cost estimate and explicit approval before launch.

## Safety

Do not commit API keys, access keys, tokens, `.env` files, or private credentials.
