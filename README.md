# temp-files-management

An agent skill that keeps scratch work in a project tidy. Scratch files, logs, one-off scripts and their outputs go into a git-ignored `temp/` folder: disposable files at its top level, anything worth keeping in a folder named by date and purpose, and source documents with their text extractions in `temp/sources/`. The skill includes a small script that extracts PDF text with page markers, so pages can be cited later.

Written for Claude Code; the `SKILL.md` format is also read by other agents. The companion skill [sci-text-writing](https://github.com/Santuzius/sci-text-writing-skill) reads its source texts from `temp/sources/`.

## Contents

- `SKILL.md`: the folder layout, the rules for sources and how to extract text.
- `scripts/pdf_to_txt.py`: PDF to text with a `=== Page N ===` marker per page (requires `pypdf`).

## Installation

Clone the repository into the skills folder of your agent, under the skill's name:

```sh
git clone https://github.com/Santuzius/temp-files-management-skill.git ~/.claude/skills/temp-files-management
```

For a single project, use `<project>/.claude/skills/temp-files-management` instead. Start a new session and check that `temp-files-management` appears in `/skills`.

A symbolic link from `~/.claude/skills/temp-files-management` to a clone elsewhere also works in recent Claude Code CLI versions, but discovery of linked skills has varied between versions and is reported not to work in the desktop app. If the skill does not appear, clone or copy it instead.

## License

MIT, see [LICENSE](LICENSE).
