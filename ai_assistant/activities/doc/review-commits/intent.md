# Review commits that fold into a clean history

**Author:** Ibrahim  
**Category:** `doc`  
**Date:** 2026-12-11

## 🌍 Intent

Ibrahim designs commits as small, focused containers of work, so a reviewer can follow each one. During a review, each fix is a `review` commit, like any other activity: a short headline, the commit it addresses and a link to the review comment. Once the review is approved, the review commits fold into the commits they address. Main gets a clean history of the designed commits, and their hashes never change. AI agents help with the folding.

GitHub is how the owner and reviewers talk. Every PR shows its epic as the milestone, a label for each kind of change, and its owner as the assignee.

## ✅ What does success look like?

- Each review fix is easy to trace to its review comment and to the commit it fixes.
- Main shows the designed commits, not the review back-and-forth.
- A commit hash on main never changes.
- Every PR shows its epic, its kinds of change and its owner at a glance.

## 🤝 Review

**Status:** Approved  
**Contributor decision:** Requested in conversation on 2026-12-11. The wording of the guidance remains for review.
