# LLM log

This suite was built with an agentic coding assistant (Claude Code), in one
extended interactive session driven by a single detailed brief rather than
many short back-and-forth prompts. A literal session export was considered,
but it would have carried this machine's local file paths, the operator's
email address and other incidental personal details into what must be a
public repository — so instead this folder has:

- `001-initial-prompt.md` — the verbatim prompt that kicked off the whole
  session, unedited (including its loose, shorthand parts — see the brief's
  own request to keep prompts unedited, "including the ones that did not
  work or led you in the wrong direction").
- `002-session-notes.md` — the key decisions, discoveries and dead ends from
  the session, in the order they happened, each noting the commit(s) it led
  to.

There was no follow-up back-and-forth beyond this one brief: the assistant
explored the app itself (browser + API calls) to resolve every open
question (which data-test attributes exist, whether category/product ids
are stable, what each locale's button text is, etc.) rather than asking the
operator, since this was being run largely autonomously.
