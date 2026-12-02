---
name: wishlist
description: Read, deduplicate, and submit wishes to the public wishlist for frontier models at github.com/HudsonHuang/model-wishlist. Use when asked to check whether a model capability has already been wished for, to add a wish, to turn user complaints or support tickets into capability gaps, or to add a thumbs-up to an existing wish issue.
---

# Model Wishlist

Operating instructions for `HudsonHuang/model-wishlist`. `WISHLIST.md` is generated from issues, so never edit it and never open a pull request against it.

The list holds capabilities people want frontier models to have. `README.md` explains why it exists. This file explains how work gets in.

## Two jobs

Collecting turns a stream of complaints into deserved wishes. Submitting gets one onto the list as an issue. Do them in that order, and never skip the search step.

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
3. The cheapest test that shows it works today.

If you cannot write the third, the wish is not ready. Sharpen it or drop it.

Never say a capability shipped, or that a crowd wants something, without evidence. If you are inferring a need from one conversation, write that down as an inference.

## Deduplicating

Search the open issues before filing anything.

```bash
gh issue list --repo HudsonHuang/model-wishlist --state open --label wish --search "audio"
```

A wish is a duplicate if one training run would satisfy both. Same gap with better wording: do not open a second issue. Add a thumbs-up to the original and, if your phrasing is clearer, leave a comment saying so.

Do not close someone else's issue because you think the capability shipped, unless you can link the release notes, model card, or a reproducible test.

## Writing a wish

An issue has four fields, and a form that asks for them. The headings matter: the build script parses them.

- **What should the model be able to do?** One sentence, stated as an outcome.
- **Area**: Robotics, Audio, Vision, Language, Memory, Tool use, Agents, Long context, or Other.
- **Who is waiting on it?** Who needs this, and what they do today instead.
- **How would you know it works?** The cheapest test that would show it.
- **Anything else** (optional): a mechanism you think would work, or a constraint.

Rules:

- One wish per issue. Do not merge two gaps to save a number.
- Write in English, so a single search finds everything.
- No marketing language. No model names unless the gap only exists for that model.
- A link is not a wish. Say what the model cannot do.

## Safety

Do not propose wishes that would require a lab to break its own safety policy, the law, or someone's consent to privacy. The premise of this repo is that these labs have humans checking exactly that, and nothing here should tempt them to skip the check.

## Submitting

### With gh

```bash
gh issue create --repo HudsonHuang/model-wishlist \
  --title "wish: audio perception" \
  --label wish \
  --body "$(cat <<'EOF'
### What should the model be able to do?

Perceive sound the way these models already perceive images.

### Area

Audio

### Who is waiting on it?

Editors cutting to music, producers checking a mix.

### How would you know it works?

Multi-track clips scored against a human annotator.

### Anything else

A mel spectrogram is an image, so this may be a data problem.
EOF
)"
```

### Without gh

Post to the API directly:

```bash
curl -s -X POST \
  -H "Authorization: Bearer $GITHUB_TOKEN" \
  -H "Accept: application/vnd.github+json" \
  https://api.github.com/repos/HudsonHuang/model-wishlist/issues \
  -d '{"title":"wish: ...","labels":["wish"],"body":"### What should the model be able to do?\n\n...\n\n### Area\n\nAudio\n\n### Who is waiting on it?\n\n...\n\n### How would you know it works?\n\n..."}'
```

### Supporting an existing wish

One click in the browser, or:

```bash
gh api -X POST repos/HudsonHuang/model-wishlist/issues/<number>/reactions -f content=+1
```

### With no write access at all

Print the finished issue body in a fenced block, under the heading it belongs to, and say that it is unsubmitted. Do not claim you filed it.

## Before you file

- You searched open issues and the body names the issue you are duplicating, if any.
- The outcome is verifiable, not a noun.
- The body uses the four exact headings, so the build script can read it.
- One wish, not a list of wishes.

## How the list is built

`.github/workflows/wishlist.yml` runs on issue activity and once a day. It calls `scripts/build_wishlist.py`, which reads open issues labelled `wish`, counts 👍 reactions, and rewrites `WISHLIST.md` and `wishlist.json`. Closing an issue removes the wish from the list; that is how something gets marked done.
