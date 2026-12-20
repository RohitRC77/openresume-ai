# OpenResume AI

A lightweight, local resume keyword comparison tool written in Python. No API keys or external dependencies are required. Despite the project name, the current implementation uses deterministic keyword matching, not a trained AI model.

## Usage

Requires Python 3.9 or newer. Save your resume and job description as plain text files, then run:

```sh
python app.py resume.txt job.txt
```

The output includes a keyword overlap percentage and matched and missing terms. This is a heuristic, not a validated ATS score or hiring prediction. Resume content remains local.

## Tests

`python -m unittest`

## Contributions

Bug reports, tests and improvements to keyword extraction are welcome. Do not submit personal resume data in issues.

## License

MIT.
