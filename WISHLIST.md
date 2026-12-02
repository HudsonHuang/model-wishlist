# Model Wishlist

Built from 3 open issues labelled `wish`, with 1 thumbs up between them. To add a wish, open an issue. To support one, add 👍 to its issue. Entries are in English.

## Robotics

- Make a 500 km door-to-door trip faster than flying, cheaper than driving, and no less safe than a commercial flight. How it gets built is open; a nicer airport does not count. ([#1](https://github.com/HudsonHuang/model-wishlist/issues/1) · 👍 1)
  - who: People who skip trips today because the plane eats a whole day and a chunk of a paycheck.
  - test: Run the same 500 km trip three ways. Clock front door to front door, keep the receipts, compare incident rates per passenger-km.
  - note: Every human who builds or operates a road, an airport or a train is a cost and a constraint. A machine taking over one link of that chain, safely, would already count.

## Audio

- Perceive sound the way these models already perceive images: what is sounding, where it sits in the mix, and when, straight from raw audio. ([#2](https://github.com/HudsonHuang/model-wishlist/issues/2) · 👍 0)
  - who: Editors cutting to music, producers checking a mix, robots taking spoken orders.
  - test: Mixed multi-track clips with questions about source, position and timestamp. Score against a human annotator, and against the same model's vision accuracy on the same content drawn as a spectrogram.
  - note: A mel spectrogram is an image. If vision is this good, hearing may be a data and interface problem rather than a new architecture. Stack tracks as channels and the model can isolate one voice or zoom into two seconds.

## Animals

- Say what my pet wants from ten seconds of camera and mic, in plain words, and point at the behavior that gave it away. ([#3](https://github.com/HudsonHuang/model-wishlist/issues/3) · 👍 0)
  - who: Pet owners, shelter staff, vets handed a one-line description by an owner.
  - test: Clips with behaviorist labels. Score the named state against the labels, and check that the cited evidence is visibly in the clip. Include animals in pain, because that is the case that matters.
  - note: Vision, sound, the owner's history and the room around the animal all carry signal. Behavioral research already has ethograms; the gap is mapping them onto what owners actually ask.
