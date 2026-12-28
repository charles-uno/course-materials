# CSCI 241 -- Foundations of Computer Systems

Course materials by Charles Fyfe. Adapted in part from materials by Melissa Lynn. This course was formerly called Hardware Design

Course listing [here](https://catalog.stolaf.edu/academic-programs/computer-science)

## Just The PDFs Please!

PDFs are built automatically using GitHub Actions. Check out the `Actions` tab up top. 

## Repo Summary

- `content` -- Markdown source files for the course syllabus, slides, homework, etc
- `scripts` -- Scripts (mostly Python) for converting Markdown content over to LaTeX
- `templates` -- LaTeX templates. Import the raw content and apply formatting
- `code` -- Source code for assignments. Little programs to get a handle on stack vs heap assignments, caching, multithreading, etc
- `Makefile` -- Recipes and instructions for running all the builds
- `outline.md` -- Course outline for reference and validation
- `vars.yaml` -- Course title, authors, due dates, etc. Easier to keep this stuff here rather than edit many files every semester

## Building Locally

Typesetting is done via LaTeX. Source code for LaTeX is pretty ugly, so much of the content is written in Markdown and converted over at build time. If you want to run that process locally, you'll need:

- MikTex, MacTex, or similar. The big install
- Python 3, plus the packages in `build/requirements.txt`
- Make

These requirements are for Mac OS. Linux is probably pretty much the same. If you need it to run on Windows, I'll bet an LLM can figure it out

# TODO

- Figure out how to create tagged PDFs for accessibility
- Switch from `word` to `long` in the Assembly examples? This would avoid weirdness around 64-bit comparisons on 32-bit values
- Handle block quotes in md2tex
- Formalize group work structure. Each group has a captain/speaker? Can volunteer or choose randomly. Mix it up over time. Speaker does *not* lead discussion, *does* escalate questions to the prof when stuck, *does* present to the class.

# Shout-Outs

Circuit diagrams created using [this tool](https://www.circuit2tikz.tf.fau.de/designer/)
