# FitBudgetPrints

Static blog for [FitBudgetPrints](https://www.etsy.com/shop/FitBudgetPrints), built with Jekyll so GitHub Pages can publish it with the default builder (no custom plugins beyond the Pages whitelist).

The live site is a project site:

**https://lucasvita.github.io/fitbudget/**

`url` is `https://lucasvita.github.io` and `baseurl` is `/fitbudget`. Every internal link and asset has to keep that prefix. Use the `relative_url` and `absolute_url` filters. A link written as `/blog/my-post/` will 404 on the project site, because the real path is `/fitbudget/blog/my-post/`.

## Add a post

1. Create a file in `_posts/` named `YYYY-MM-DD-slug.md`. The slug becomes the URL: `/blog/slug/`.
2. Copy the front matter below. The date in the filename and the `date` field should match.
3. Write the article in Markdown. Use `##` and `###` headings. Do not add an H1; the layout prints the title.
4. Drop in one or two product callouts (see ids below).
5. Add a 1000×1500 PNG under `assets/images/pins/` and point `image.path` at it. You can draw one yourself or add an entry to `scripts/build_pin_images.py` and run `python3 scripts/build_pin_images.py`.
6. Build locally and open a few pages before you push.

```yaml
---
layout: post
title: "Post title with the main keyword"
description: "One or two sentences, about 140 to 160 characters, used as the meta description and social preview."
pin_description: "Sentence Pinterest receives when someone uses the Pin it button."
date: 2026-11-28
tags:
  - tracking
image:
  path: /assets/images/pins/your-image.png
  width: 1000
  height: 1500
  alt: "Describe the Pinterest image, including the topic."
faqs:
  - q: "A question a reader would actually search?"
    a: "A plain-text answer. The layout prints these as an FAQ and adds FAQ schema. Do not use Markdown or quotes inside the answer."
---

Opening paragraphs go here. Link to another guide like this:

[how to take body measurements]({{ '/blog/how-to-take-body-measurements-for-progress-tracking/' | relative_url }})

{% include product-callout.html id="calorie-budget" %}
```

In a real post, leave a blank line before and after the `{% include %}`.

The FAQ block in front matter is the only FAQ you need to write. The post layout renders the heading, the questions, and the schema.

### Product callout ids

Defined in `_data/products.yml`:

| id | Listing |
| --- | --- |
| `calorie-budget` | Calorie Budget Weight Loss Tracker |
| `measurements` | Body Measurements & Weight Loss Tracker |
| `grocery` | Grocery Budget Tracker |
| `habits` | Habit Tracker & Workout Log |

```liquid
{% include product-callout.html id="grocery" %}
```

To change a shop URL, edit `_data/products.yml`. Callouts and the home page both read that file.

### Tone

Stay with general how-to: columns, formulas, landmarks, weekly reviews. Do not add meal plans, recipes, prescribed calorie targets, medical claims, or promised results. The footer disclaimer stays as written.

## Local build

```bash
bundle install
bundle exec jekyll build
```

The `github-pages` gem in the Gemfile pulls the same dependency set GitHub Pages uses, including `jekyll-seo-tag`, `jekyll-sitemap`, and `jekyll-feed`.

Preview (the site is mounted under the base URL):

```bash
bundle exec jekyll serve
```

Then open `http://127.0.0.1:4000/fitbudget/`.

Generated files land in `_site/`, which is gitignored. Do not commit that folder, and do not add a `.nojekyll` file. A `.nojekyll` file would stop GitHub Pages from running Jekyll.

## Enable GitHub Pages

On the repository: **Settings → Pages → Build and deployment → Source: Deploy from a branch**.

- Branch: `main`
- Folder: `/ (root)`

Save, wait for the Pages build, then confirm:

- https://lucasvita.github.io/fitbudget/
- https://lucasvita.github.io/fitbudget/sitemap.xml
- https://lucasvita.github.io/fitbudget/feed.xml
- https://lucasvita.github.io/fitbudget/robots.txt

The repository needs to be public for free GitHub Pages on a user site. After the first successful deploy you can submit `https://lucasvita.github.io/fitbudget/sitemap.xml` in Google Search Console, and use the Pin it button on any guide to save the 1000×1500 image.

Plugins are limited to the GitHub Pages whitelist already listed in `_config.yml`. Adding any other plugin will fail the default Pages build.
