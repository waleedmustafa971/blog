# How articles on this blog are written

The standard is the first article, [How computers see](src/content/posts/how-computers-see.mdx). When in doubt, open it and do what it does.

A new article goes out **every Saturday**. Set `pubDate` to that Saturday.

## Who it's for

Someone curious and smart who doesn't work in tech. If a recruiter, a student or a relative can follow it from start to finish, it's right. Engineers should still learn something from the details.

## Shape of an article

1. **A personal opening.** Two or three short paragraphs in first person. Say what the article is about and why you're the one writing it, usually because you built something. No grand opening about "today's world".
2. **Build the idea from zero.** Start from what the reader already knows (a photo, a phone, a website) and add one idea at a time. Each section should need only the sections before it.
3. **The maths, explained in words.** Put a formula in only if it helps. Right after it, a paragraph reads the formula out in plain language and names every symbol. Show real numbers wherever possible (570, not "a large value").
4. **Your project.** What you built, where it runs, the decisions you made, and why. A short code sketch is welcome. Label it as simplified if it isn't the real code.
5. **The problems, honestly.** What went wrong and why, explained with the same ideas from earlier in the article. This is usually the best part.
6. **Try it yourself.** What a reader could build on a laptop, plus three to five links to real, well-known sources.
7. **A short close.** One or two plain sentences. Ask for feedback if you like. No summary of what was just said.

Target length is 10 to 16 minutes of reading. Use sentence case for headings, and make them describe the content: "Finding edges with multiply and add", not "The magic of convolution".

## Voice

- Write like you talk to a friend who asked a good question. Use contractions. Use "I" for things you did and "you" for the reader.
- Vary sentence length. Short sentences are allowed. So is the occasional longer one that walks through a chain of reasoning step by step.
- Use concrete examples from your own work: the gate, the barrier, the 11 seconds.
- Use British spelling, to match the portfolio (colour, licence, recognising).
- Write ranges and numbers plainly: "3 to 4 seconds", "about 11 seconds", "more than six million".

## Never

- **Em dashes or en dashes.** Use a full stop, a comma, a colon or brackets instead. Ranges use "to".
- **Invented facts.** Every claim about your own work must be true and confirmed. If a detail is unknown, ask, or write about the general case without claiming you did it.
- **AI writing patterns:**
  - words like delve, tapestry, landscape, realm, crucial, pivotal, robust, seamless, leverage, harness, unlock, empower, elevate, foster, navigate, journey, testament, intricate, nuanced, comprehensive, cutting-edge, game-changer, revolutionise, showcase, underscore, vibrant, embark, meticulous
  - filler like "it's worth noting", "interestingly", "importantly", "moreover", "furthermore", "additionally", "at its core", "in essence", "ultimately"
  - openers and closers like "In today's world", "Let's dive in", "In conclusion", "Key takeaways", "Happy coding"
  - "It's not just X, it's Y" and other "not X but Y" contrasts used for drama
  - bullet lists with a bold phrase at the start of every item. Write those as paragraphs.
  - lists of three used out of habit, especially three adjectives in a row
  - a question followed straight away by its answer ("The result? ...") as a style tic
  - emoji, and bold scattered through paragraphs
  - "magic" as a word for technology

## Figures

- One drawing for every idea that is easier to see than to read. The first article has 14.
- Make drawings in `scripts/` as SVG using the theme classes (`.ink`, `.acc`, `.soft`, `.warm`...), so they work in light and dark mode. Use fixed colours only for things that are photos.
- Every figure gets a caption that says what to notice, and `alt` text that describes what is drawn, including the numbers.
- Use real numbers in drawings and make the arithmetic correct.
- Check the figures in the browser at desktop width, in dark mode and on a narrow screen. Make sure no label is cut off or overlapping.

## Other elements

- One `Callout` near the top if it helps the reader, for example "how to read this".
- At most one `PullQuote`: a line from the article worth repeating.
- A quote from someone else goes in a `>` blockquote, only if the wording and the attribution are certain.
- Wrap Arabic words inside English sentences in `<bdi lang="ar">...</bdi>` so the text direction stays correct.
- Each post gets a 1200 x 630 cover image for link previews (`cover:` in the frontmatter).

## Before publishing

Run the check below. It should print nothing:

```sh
grep -n -i -E "—|–|delve|tapestry|landscape|realm|crucial|pivotal|robust|seamless|leverag|harness|unlock|empower|elevate|foster|navigat|journey|testament|intricate|nuanced|comprehensive|cutting-edge|game.changer|revolution|at its core|in essence|ultimately|worth noting|interestingly|importantly|moreover|furthermore|additionally|dive in|in conclusion|key takeaway|not just|magic|in today|showcase|underscore|vibrant|embark|meticulous" src/content/posts/*.mdx
```

Then:

- `npm run build` passes, and the post reads well at `npm run dev`
- every fact about your own work is confirmed
- every link opens
- the cover image looks right
- `draft: true` is removed

Push to `main` on Saturday.
