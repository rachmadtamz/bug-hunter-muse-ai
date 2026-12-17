# Contributing

- The scope gate is non-negotiable. No contribution may weaken the
  authorization fence: official programs, written authorization, or
  your own systems only. Depth inside the fence has no artificial
  cap; the fence itself never moves.
- Never put a real finding here. Do not report a third-party
  target's vulnerability in an issue or pull request, and never
  include live secrets, tokens, personal data, or embargoed program
  material. Report findings through the program's own channel;
  redact anything sensitive in examples.
- One phase, one skill. New rules must not duplicate another
  skill's job, and trigger wording must not collide with the
  sibling packs (efisiensi, coding, video).
- Every claim needs evidence or an explicit "not yet proven"
  label. Fixture results are labelled as fixture results.
- Run `bash tests/run.sh` before submitting (unit tests,
  validator, eval, shell syntax). CI runs the validator on every
  push. New files must be registered in the validator inventory
  and the eval required list, or validation fails by design.
- Keep English and Bahasa Indonesia sections in sync.
- Follow the [Code of Conduct](CODE_OF_CONDUCT.md).
- Keep skills dense: every addition should remove something weaker.
