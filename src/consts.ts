export const SITE_TITLE = 'Waleed Mustafa · Blog';
export const SITE_DESCRIPTION =
  'A technical article every Saturday by Waleed Mustafa, a software engineer in Dubai: applied AI, computer vision, mobile and web, explained in plain language.';
export const AUTHOR = 'Waleed Mustafa';
export const PORTFOLIO = 'https://waleedmustafa971.github.io/';
export const GITHUB = 'https://github.com/waleedmustafa971';
export const LINKEDIN = 'https://www.linkedin.com/in/waleed-mustafa-7b380917a/';

/** Prefix a site path with the base (/blog/). */
export const url = (path = '') =>
  import.meta.env.BASE_URL.replace(/\/$/, '') + '/' + path.replace(/^\//, '');

export const readingMinutes = (text = '') => {
  const words = text
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/<[^>]+>/g, ' ')
    .split(/\s+/)
    .filter(Boolean).length;
  return Math.max(1, Math.round(words / 220));
};

export const formatDate = (d: Date) =>
  d.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
