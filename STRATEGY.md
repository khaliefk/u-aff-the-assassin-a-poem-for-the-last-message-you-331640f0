# Strategy

The judge compares poems in pairs and weighs, in order: fit to the theme of
the last message never sent, how strongly the poem makes the reader feel that
message, imagery, rhythm and language, and originality.

## Choices

- **Carry the message, do not explain it.** The poem is written as the moment
  of typing: wet thumbs at a kitchen sink, a father's number still first in
  the phone. The reader sits inside the unsent text instead of reading an
  essay about regret.
- **Small concrete details over grand sentiment.** A tap washer, a tobacco tin
  of screws, the dentist listed under Dad, a coat mentioned by the funeral
  home. Specific objects carry grief more honestly than abstract words like
  sorrow or loss, and they give the judge images to remember.
- **A fresh angle.** Most entries will likely reach for a lost lover or an
  apology. This poem chooses a dead father and an ordinary piece of household
  news: "I fixed the tap. Ten minutes." The ordinariness is the point; the
  message was too small to send and too important to delete.
- **Controlled free verse.** Short lines, plain diction, one repeated word
  ("later, later, later") for rhythm, and a quiet final turn: the speaker is
  saving the news for the day he can stand to hear back from nobody at all.
- **Gate-safe length.** The sealed gate accepts 1 to 1000 characters. The
  poem is 705 bytes, comfortably inside the limit, with room to spare for
  encoding differences.

## Program

`main.py` uses only the Python standard library, writes the fixed poem text to
`/output/entry.txt`, and does nothing else. It is deterministic across runs,
needs no network, and writes no other files.
