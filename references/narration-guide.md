# Optional narration guide

Create this file only when the user selects `配合口播文案：需要` in the fast brief. It helps the creator explain what each still means; it never directs subtitle rendering, voice synthesis, or video production.

## Beat schema

| beat | spoken_claim | visible_relation | support_type | 可编辑口播 | 可选短叠字 | mismatch_fix |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | Water routes converge into one reservoir. | Three visible paths enter one shared basin. | `proof` | 三条水路最终汇聚到同一座水库。 | 三路汇聚 | `修改画面：补出路径与汇聚后状态` |

## support_type duties

`support_type` 表示画面对 `spoken_claim` 的主要支持职责。每镜单选一个 primary `support_type`，不得把多个职责并列成含糊标签。

| support_type | primary duty | short example |
| --- | --- | --- |
| `proof` | 画面 independently proves the core relation（独立证明核心关系）。 | 三条路径进入同一水库。 |
| `supplement` | 画面 adds fact-checked context but does not prove the claim（增加经事实确认的上下文，但不承担证明）。 | 在迁移路线旁补充已核实年代。 |
| `simplify` | 画面 compresses a complex relation without changing its meaning（压缩复杂关系而不改变意义）。 | 用三段箭头简化多步机制。 |
| `memory-point` | 画面 acts as a memory/emotion anchor, never factual proof（只作助记或情绪锚，不作为事实证明）。 | 用折纸灯塔提示“记住转折”。 |

## Matching rules

- 每镜一句可编辑口播；`spoken_claim` 必须与 approved claim 一致，不得增加未批准事实。
- creator 可修改或删除每一行口播；这些内容是建议稿，不是锁定台词。
- `visible_relation` 必须写出画面可见的动作、因果、方向、对比或其他动词或关系词，说明画面如何支撑 `spoken_claim`。
- 若画面只重复名词，却没有展示口播的动词或关系词，则判定语义 QA fail。例如口播说“汇聚”，画面必须出现路径或汇聚后状态，不能只摆多个物件。
- `mismatch_fix` 必须明确二选一：写 `修改口播：…` 或 `修改画面：…`，不能含糊，也不能同时把责任推给两边。

## Overlay boundary

`可选短叠字` is single-frame deterministic overlay copy（单帧确定性叠字文案）; it is not a verbatim transcript or timeline subtitle track（不是逐字稿，也不是时间轴字幕）。每镜只记录该静帧要放置的短 copy，可省略。若用户选择 `画面外叠字：需要`，以 `overlay-guide.md` 作为 copy、位置和出现意图的唯一交付源；不把文字写入图像提示词，也不要求模型生成文字。

## Production boundary

- 不生成字幕、语音、配音、视频、剪辑、时间线或成片；只交付静帧说明与可编辑文本。
