# Contributing

Thanks for helping. The full guide is [docs/authoring.md](docs/authoring.md);
this page is the short version.

## Adding or changing a page

1. Copy the matching template from [templates/](templates/) into `_docs/`, at
   the path that should become the page's URL.
2. Fill in the front matter (`title`, `description`, `level`, `time`,
   `prereqs`, `next`, and `requires` if the examples use packages).
3. Add the page to `_data/navigation.yml`, in learning order.
4. Write the required sections for the page type. For data structures and
   algorithms, that includes where it's used, when to use it, its drawbacks,
   and what to use instead.
5. Make every example a complete Python, Rust and Go program with its expected
   output in comments, and check it with
   `python3 scripts/check_examples.py --show _docs/your/page.md`.
6. Topic pages need an interactive visual; see "Writing a visualization" in
   the authoring guide.

## Before opening a pull request

```bash
python3 scripts/validate_content.py --strict
python3 scripts/check_examples.py _docs/your/page.md
npx markdownlint-cli2 "_docs/**/*.md"
bundle exec jekyll build
node scripts/smoke_visuals.js /your/page/   # if it has a visual
```

## Style in one paragraph

Write for a capable person meeting the idea for the first time. Start from a
concrete problem, build the model in small steps, show before you name, and
say why, not only what. Use plain words and full sentences, be honest about
trade-offs, and check every output and claim by running the code or reading
the official documentation.
