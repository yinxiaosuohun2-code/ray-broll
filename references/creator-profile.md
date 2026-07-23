# Creator profile

This document is **user-owned**. It captures reusable preferences, not assumptions about a creator.

## Optional fields

```yaml
density: null
palette: null
composition: null
materials: null
aspect: null
manual_video_tool: null
references: []
avoid: []
```

- `density`: preferred visual fullness, such as sparse, medium, or dense.
- `palette`: preferred colors or constraints.
- `composition`: recurring layout preferences.
- `materials`: preferred paper, ink, print, or cut-out qualities.
- `aspect`: canvas or aspect-ratio preference.
- `manual_video_tool`: the user's optional handoff target for formatting motion prompts. This skill never calls or configures that tool.
- `references`: user-supplied style references or notes.
- `avoid`: visual elements the creator does not want.

**Only update this file with an explicit user request.** Do not infer a profile from a single brief, generated frame, or prior project without explicit permission.
