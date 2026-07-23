# Standalone SD2/豆包 adapter and README gallery

## Goal

Make `ray-broll` usable when installed by itself while retaining optional `aicg-video-director` quality enhancement. Expand the public README so a new user can understand the workflow, install the skill, choose a template, and inspect all 11 fixed style references.

## Dependency behavior

`ray-broll` owns a complete baseline SD2/豆包 adapter. After a still frame is approved, it always creates the user-selected `video-prompts/sd2-doubao.md` from the approved still and `motion-prompts.md`.

- **Baseline mode:** when `aicg-video-director` is not discoverable, write the existing low-ambiguity Chinese adapter skeleton and label the handoff `enhancement: unavailable; baseline adapter used`.
- **Enhanced mode:** when the optional skill is discoverable, read only its prompt architecture, Seedance adapter when relevant, output contract, and continuity checklist. Preserve the existing priority order: approved still, ray-broll knowledge/storyboard constraints, then optional model-expression rules. Label the handoff `enhancement: aicg-video-director applied`.
- In either mode, do not call a video model, execute a provider, add an unapproved fact, or alter approved duration, aspect, audio choice, reference role, or visual proof.

Google/Veo remains self-contained and unchanged. The optional narrator and all video-prompt files remain on-demand outputs.

## README structure

The README will contain, in this order:

1. A short positioning statement and strict still/prompt-only boundary.
2. Installation and first invocation example.
3. A five-step workflow: topic → template choice → scoped image approval → visible keyframes → motion and selected prompt handoff.
4. A compact delivery table distinguishing fixed and conditional artifacts.
5. Video-prompt modes: Google/Veo, SD2/豆包 baseline, SD2/豆包 enhanced; state that neither mode produces video.
6. A gallery with all 11 style cards. Every card includes the fixed local image, Chinese name, best-use case, topology, palette/material cue, and a one-sentence selection guide.
7. Validation, source attribution, and CC BY-NC 4.0 notice.

Images use repository-relative paths under `assets/style-gallery/`, allowing them to render on GitHub without external hosting.

## Files

- Modify `SKILL.md` to describe optional enhancement instead of a required sub-skill.
- Modify `references/video-prompt-adapters.md` to define baseline and enhanced SD2/豆包 behavior and output metadata.
- Modify `README.md` with the workflow, adapter modes, and 11-image gallery.
- Add/modify focused tests for the standalone adapter contract and README gallery contract.
- Update `evals/evals.json` only where its SD2/豆包 scenario still assumes a mandatory dependency.

## Acceptance criteria

- A standalone installation can generate `sd2-doubao.md` without `aicg-video-director`.
- An installed `aicg-video-director` is used only as an enhancement, never as a route to video execution.
- Both SD2/豆包 modes preserve the existing prompt locks and selected-user choices.
- README renders 11 distinct repository-relative PNGs and states the five-step workflow.
- Existing tests plus new focused tests pass; skill package validation passes.
- The public repository receives a single intentional follow-up commit after verification.
