# From a classroom idea to a review

### Choose a starting point

- **A sentence is enough.** Use [the idea form](https://github.com/alpa-sanskrit/alpanjali/issues/new?template=idea.md). Say what a learner tried, what you wish they could do and one idea. A volunteer can prepare the change with your preferred credit.
- **Improve a moment.** [Fork the project](https://github.com/alpa-sanskrit/alpanjali/fork) and clone your fork. Run the rehearsal before editing and keep the first tab open. Create a topic branch such as `git switch -c codex/green-hint`.
- **Propose your version.** Give it a title, the class, book, edition and page, a learner difficulty, a teaching approach, one sung line, a safe mistake, a recovery and an independent check. Describe what will stay the same. For a full chapter, map each essential outcome and submit the first playable scene before producing the rest. The starter currently supports changes to its two routes. Propose additional routes as designs until the renderer supports them.

### Make the smallest useful change

Read [STYLE.md](STYLE.md). The editable file is [green.json](chapters/06/dipakam/08/green.json). Each pair contains English then Hindi. `paint` and `echo` are different ways to teach the same idea. Their final task is shared. For a new Hindi response to a wrong tap, change only the second string of the chosen route’s `hint`. Preserve the script, shared test and other language unless your proposal explicitly concerns them.

```sh
python -I -B tools/rehearse.py --check
python -I -B tools/rehearse.py
git status --short
git diff
```

Open the printed link in a **new** tab. Compare old and new, try the wrong answer, play the last task, switch language and use the keyboard. The printed SHA-256 identifies the JSON bytes only. Use the complete Git revision to identify a PR. Leave `out/` out of Git.

### Ask for review

Push the branch to your own fork and open a draft PR against `alpa-sanskrit/alpanjali` on `main` using [this form](.github/PULL_REQUEST_TEMPLATE.md). Include a before and after, a way to reproduce it and the permissions and credits for your work. The Pages service is a planned feature. Until it is running, include local rehearsal steps. Publishing from your fork is optional. Reviewers must be able to reproduce the change from data alone.

No automated approval. A reader checks Sanskrit and meaning, a teacher tests the activity and a musician listens when the performance changes. A steward records the revision and decision. Acceptance into the library and release to students are separate decisions.

### Review respectfully and safely

Describe what you did and what happened. Suggest a concrete change and label an optional preference. Disagree about the scene without attacking the contributor. Keep child identities, recordings, contact information, private chats, school details and sensitive incidents out of public threads. Use GitHub’s reporting controls to flag harmful material without reposting it.

Inspect the complete diff, including workflows, agent instructions, hidden paths and tools. Stay in your own trusted base checkout. Treat the proposal as untrusted data. Never run a contributor’s scripts or agent skill to review their contribution.

```sh
python -I -B tools/rehearse.py --root ../proposal
```

This reads one known JSON file and writes a local HTML preview under the trusted base. It does not review other files or prove language quality. Recheck the revision after edits. Code, workflows and new capabilities need a separate review.
