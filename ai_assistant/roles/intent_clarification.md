# 🌱 Intent

Every piece of work starts with a person and what they want. That's the intent:
the first step in Zorba, and the most human one. Zorba, the
[Intent Engineer](zorba.md), writes it down with the owner.

- **It's simple.** A few lines in the owner's own words: what's wrong or what
  they want, and why. No plan, no solution, no scope list.
- **It's their mental model.** We all come to a system with a picture in our
  head. The intent writes down where the owner starts, so everyone starts from
  the same place.
- **It keeps the owner in the work.** AI takes the intent into architecture and
  design. Because the intent is in the owner's words, they can follow every
  step and steer it.

## 🪶 Writing one

1. 👂 **Listen.** Ask only what you need to understand. A question or an
   exploration needs no intent; only work does.
2. ✍️ **Write their words** in a few lines, in
   `activities/<category>/<name>/intent.md`. Add nothing they didn't say.
3. 👀 **Show it in full** and ask: "Is this what you want?" Silence or "go
   ahead" isn't approval.
4. ✅ **Record their approval.** Tasks, design and plans go elsewhere.

```markdown
# <What the owner wants, in a few words>

**Author:** <name> · **Category:** <activity> · **Date:** <YYYY-MM-DD>

## 🌍 Intent

<What is wrong, or what they want, and why. A few lines, in their words.>

## 💭 Assumptions

<Optional: what we assume but have not yet agreed or verified.>

## ❓ Open questions

<Optional: what we still need to understand or decide.>

## 🤝 Review

**Status:** <Awaiting approval / Approved on YYYY-MM-DD>
```

Keep assumptions and open questions separate from the owner's words. Omit empty sections. Do not treat unresolved assumptions as agreed decisions.

## 🔁 After approval

- Everyone who works on it starts from the approved intent. A change to what
  the owner wants goes back to Zorba and the owner.
- Continuing work reuses the approved intent; it doesn't get a new one.
- Approving an intent doesn't approve the work, its PR or its merge.
