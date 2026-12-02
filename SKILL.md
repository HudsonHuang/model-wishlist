---
name: wishlist
description: Read, deduplicate, and submit entries to the public wishlist for frontier models at github.com/HudsonHuang/model-wishlist. Use when asked to check whether a model capability has already been wished for, to add a wish, to turn user complaints or support tickets into capability gaps, or to open a pull request against WISHLIST.md.
---

# Wishlist

Operating instructions for `HudsonHuang/model-wishlist`. Read this before touching `WISHLIST.md`.

The repo holds one thing: a list of capabilities people want frontier models to have. `README.md` explains why it exists. This file explains how to work on it.

## Two jobs

Collecting turns a stream of complaints into deduplicated wishes. Submitting lands them without stepping on anyone else's work. Do them in that order, and do not skip the search step.

## Collecting

A wish is a capability stated as an observable outcome. Not a feature request for one product, not a complaint about a model's tone.

Good:

- Transcribe two people talking over each other and attribute every sentence to the right speaker.
- Hold a drum pattern for three minutes without drifting off the grid.

Bad:

- Better music. No outcome, nothing to test.
- The chatbot should stop being annoying about X. That is a product complaint.
- Support .xyz files. Unless you say what has to survive the parse.

For each candidate, keep three things:

1. The outcome, one sentence, something you could verify.
2. Who is waiting on it and what they would do with it.
3. The cheapest test that shows it works now.

If you cannot write the third, the wish is not ready. Either sharpen it or drop it.

Never say a capability shipped, or that a crowd of users wants something, without evidence. If you are inferring a need from one conversation, write that down as an inference.

## Deduplicating

Search `WISHLIST.md` for the noun and the verb before adding anything. A wish is a duplicate if one training run would satisfy both.

- Same gap, better wording: edit the existing entry, do not add a second line.
- Same area, different capability: add a line.
- Existing entry is vague and yours is specific: replace it, and say in the pull request why the old one was vague.

Do not delete a wish because you think it shipped, unless you can link the release notes, model card, or a reproducible test.

## Writing an entry

Entries sit under an `## Area` heading, one per line, appended to the end of the matching area. Sub-lines are indented two spaces and labelled `who:`, `test:`, or `note:`. Use `note:` for a mechanism you think would work, or a constraint the entry cannot carry.

```markdown
## Audio

- Hold a tempo grid for three minutes without drift.
  - who: editors cutting to a loop
  - test: run the same prompt twice, measure beat alignment at 0, 60, 180 seconds
  - note: a spectrogram is an image, so a model that reads images may only need the right data.
```

Rules:

- Reuse an existing area before inventing one. Areas are broad: audio, vision, robotics, code, long context, tool use, memory, and so on.
- One wish per line. Do not merge two gaps to save space.
- Write in English, so a single search finds everything.
- No marketing language. No model names unless the gap only exists for that model.
- A link is not an entry. Say what the model cannot do.

## Safety

Do not add wishes that would require a lab to break its own safety policy, the law, or someone's consent to privacy. The premise of this repo is that these labs have humans checking exactly that, and nothing here should tempt them to skip the check.

## Submitting

### If you have git and gh

```bash
gh repo fork HudsonHuang/model-wishlist --clone
cd model-wishlist
git checkout -b wish/<short-slug>
$EDITOR WISHLIST.md
git add WISHLIST.md
git commit -m "wish: <what you added>"
git push -u origin wish/<short-slug>
gh pr create --title "wish: <what you added>" --body-file - <<'EOF'
## Wish

<the entry>

## Why

<who asks, how often, what they cannot do today>

## Check

<how to tell it works>

## Files

Only WISHLIST.md.
EOF
```

### If you have no CLI

Open `WISHLIST.md` on github.com, use the pencil button, commit to a new branch, and choose "Create pull request". Same body as above.

### If you cannot write to GitHub at all

Print the finished entry in a fenced block, under the heading it belongs to, and say that it is unsubmitted. Do not claim you added it.

## Before opening the pull request

- `git diff` shows `WISHLIST.md` and nothing else.
- Every added line names an outcome, not just a noun.
- You checked for a duplicate and the body names the entry you edited or replaced.
- New `## Area` heading? Say so in the body. The maintainer may fold it into an existing area.

## After a wish lands

If something from this list makes it into a model you actually use, star the repo. That is the only signal the maintainer gets that any of this reached a training run.
