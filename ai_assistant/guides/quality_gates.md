# Quality gates

A quality gate checks whether a proposed revision meets a project requirement. Use the project’s registered CI workflow for required checks, triggers and reports. Tool configuration owns the rules and thresholds. The component design explains what each test level verifies.

Run the project’s documented checks in its supported environment. If a check runs only in CI, link its result in the review. The [DevOps guide](devops.md) covers environment setup.

## Before approving a contribution

- Check every required gate on the latest proposed revision. Only a passing run counts as evidence.
- Open a failed job’s output and available reports, fix the cause and rerun the gate.
- Report missing, pending, skipped or cancelled checks as unverified. A passing job with a skipped test still leaves that behavior unverified.
- Keep required security checks and tests in force. A successful fallback cannot supply missing evidence.
- The reviewer confirms the evidence before approval.
