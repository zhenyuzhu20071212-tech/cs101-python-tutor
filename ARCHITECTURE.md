# Architecture

The tutor is a single self-contained web app so it can be opened from
anywhere, including restricted school networks.

## Pieces

- **Content**: 7 chapters of lessons, each ending with quizzes and
  auto-graded programming exercises (19 in total), plus curated links
  to 11 external video courses mapped per chapter.
- **Sandbox**: learner code runs in the browser via a WebAssembly
  Python runtime (Pyodide). Nothing is sent to a server, which keeps
  the site usable offline once loaded and avoids collecting any
  personal data.
- **Grading**: each exercise defines test inputs and expected stdout.
  On submit, the sandbox runs the code against every test and reports
  pass/fail per test, with a diff view planned for failures.
- **Progress**: stored in the browser's local storage per device.
  Export/import as JSON is on the roadmap for moving between devices.
- **Access**: per-user accounts gate the site so the material stays
  within the intended study group.

## Known issues being worked on

- Sandbox cold start can take a while on first load; preloading the
  runtime with a real progress indicator is in progress.
- No AI dialogue yet — learners only get pass/fail, not explanations.
  This is the main reason for applying to Grok for Builders: the plan
  is an API-backed tutor that explains *why* an answer is wrong and
  generates follow-up practice from the learner's error notebook.
