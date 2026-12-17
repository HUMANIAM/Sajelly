# 🌱 Intent

The intent is the contributor’s goal. [Zorba](zorba.md) owns the conversation; any specialist can help clarify and capture it with the contributor.

- **It's simple.** A few lines in the owner's own words: what's wrong or what
  they want, and why. No plan, no solution, no scope list.
- **It's their mental model.** We all come to a system with a picture in our
  head. The intent writes down where the owner starts, so everyone starts from
  the same place.
- **It keeps the owner in the work.** AI takes the intent into architecture and
  design. Because the intent is in the owner's words, they can follow every
  step and steer it.

## 🪶 Writing one

1. 👂 **Listen.** Ask only what you need to understand. Questions and informal exploration need no persisted intent. An experiment that changes artifacts is work and needs an agreed intent.
2. ✍️ **Write their words** in the [project workspace](engineering_activity.md#activity-contract) using its intent format. Add nothing they didn't say.
3. 👀 **Show it in full** and ask: "Is this what you want?" Silence or "go
   ahead" isn't approval.
4. ✅ **Record their approval.** Tasks, design and plans go elsewhere.

```markdown
# <What the owner wants, in a few words>

**Contributor:** [<name>](https://github.com/<username>) · **Category:** <activity> · **Date:** <YYYY-MM-DD>

## 🌍 Intent

<What is wrong, or what they want, and why. A few lines, in their words.>

## 💭 Assumptions

<Optional: what we assume but have not yet agreed or verified.>

## ❓ Open questions

<Optional: what we still need to understand or decide.>

## 🤝 Review

**Status:** <Awaiting approval / Approved on YYYY-MM-DD>
```

Link the contributor's name to their GitHub profile when known. Otherwise, use their name without a link.

Keep assumptions and open questions separate from the owner's words. Omit empty sections. Do not treat unresolved assumptions as agreed decisions.

## 🔁 After approval

- Everyone who works on it starts from the approved intent. A change to what
  the owner wants needs their approval.
- Continuing work reuses the approved intent; it doesn't get a new one.
- Approving an intent doesn't approve the work, its PR or its merge.
