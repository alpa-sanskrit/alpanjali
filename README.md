# alpanjali

**How would you teach a child the word for green?**

A student can sing हरितः शुकः and still point to शुकः when you ask for “green”. One teacher lets the child paint the bird. Another sings the line, leaves three notes empty and lets the child take the lead.

Try both approaches. Then help us make one moment clearer.

[Share a classroom idea](https://github.com/alpa-sanskrit/alpanjali/issues/new?template=idea.md) · [Contribute a change](CONTRIBUTING.md) · [Visit the student library](https://learn.alpa.blog/)

### Play the local pilot

With Git and Python 3.10 or newer, run

```sh
git clone https://github.com/alpa-sanskrit/alpanjali.git
cd alpanjali
python -I -B tools/rehearse.py
```

Open the printed file link in a browser. No packages, server, sign-in or microphone required. Try the wrong answer in each version, then take the colour to a different animal. Switch between English and Hindi. The public starter plays guide tones. A maintainer can rehearse the final Sanskrit singing separately.

### Share an idea

Start with [a classroom observation](https://github.com/alpa-sanskrit/alpanjali/issues/new?template=idea.md), a change to the [Chapter 8 practice scene](chapters/06/dipakam/08/green.json) or a [pitch for another version](CONTRIBUTING.md). You can work by hand or ask your agent to follow the [Codex skill](.agents/skills/alpanjali-chapter/SKILL.md) or [Claude Code skill](.claude/skills/alpanjali-chapter/SKILL.md).

```text
$alpanjali-chapter My class taps the bird’s name when I ask for green.
Keep the song. Change the Hindi hint so it values what they noticed.
Leave the answer hidden. Show me how to try the old and new hints.
```

In Claude Code use `/alpanjali-chapter` with the same request. If the command is unavailable, ask your agent to read the skill file in this trusted checkout.

[Read the direction notes](STYLE.md) · [Review a change](.github/PULL_REQUEST_TEMPLATE.md)

### Scope

This contributor pilot covers one independently written practice moment related to Class VI Dīpakam Chapter 8. Both approaches are examples for review. We welcome issues and draft pull requests. Rehearsal runs locally. Hosted PR previews are planned. Student releases require a separate editorial decision.

Reuse licenses for the teaching material and tools are pending. Please include the source and permissions for anything you contribute.

Keep private models, recordings, textbook scans, student information, distribution files and credentials out of this repository. No change here can publish to the student site.
