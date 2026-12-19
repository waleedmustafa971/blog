# Blog

Source for [waleedmustafa971.github.io/blog](https://waleedmustafa971.github.io/blog/), a technical article every Saturday. Built with [Astro](https://astro.build) and published to GitHub Pages by `.github/workflows/deploy.yml` on every push to `main`.

## Run it locally

```sh
npm install
npm run dev        # http://localhost:4321/blog/
npm run build      # static site in dist/
```

## Write a new post

Read [WRITING.md](WRITING.md) first: it is the writing standard for every article. Start from [docs/post-template.mdx](docs/post-template.mdx).

1. Add a file to `src/content/posts/`, for example `my-post.mdx`. The file name becomes the URL: `/blog/posts/my-post/`.
2. Start it with frontmatter:

   ```yaml
   ---
   title: The title
   description: One or two sentences for the article list and link previews.
   pubDate: 2026-12-26
   tags: [AI, React Native]
   cover: images/posts/my-post/cover.png   # optional, 1200 x 630, shown on LinkedIn/WhatsApp
   coverAlt: What the cover shows
   draft: true                              # hidden on the live site until you remove it
   ---
   ```

3. Write in Markdown. Put images in `public/images/posts/my-post/`.
4. Push to `main`. The site rebuilds in about a minute.

## What you can use in a post

Import the components at the top of an `.mdx` file:

```mdx
import Figure from '../../components/Figure.astro';
import Illustration from '../../components/Illustration.astro';
import Callout from '../../components/Callout.astro';
import PullQuote from '../../components/PullQuote.astro';
import CodeTitle from '../../components/CodeTitle.astro';
```

| What | How |
| --- | --- |
| Image with caption | `<Figure src="images/posts/my-post/photo.jpg" alt="..." caption="..." />` |
| Drawing that follows light/dark mode | `<Illustration name="pixels" alt="..." caption="..." />` (SVG in `src/assets/illustrations/`) |
| Note or warning box | `<Callout title="Note">text</Callout>`, `<Callout type="warn" title="Careful">text</Callout>` |
| Big quote from the article | `<PullQuote>text</PullQuote>` |
| Quote from someone | a Markdown `>` blockquote, with `<cite>Name</cite>` on its own line |
| Maths | `$x_i$` inline, or `$$ ... $$` on their own lines for a display formula |
| Code with a file name | wrap a fenced code block in `<CodeTitle name="file.py">` ... `</CodeTitle>` |

Add `wide` to `Figure` or `Illustration` to let it run wider than the text.

The drawings for the computer vision article come from `scripts/illustrations.py` (`python scripts/illustrations.py`).
