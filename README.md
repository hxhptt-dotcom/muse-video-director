[中文](README.md) | [English](README_EN.md)

# MUSE Video Director (`muse-video-director`)

> **装进 MUSE 无脑直出 MP4；装进 AGY / Codex / Claude Code / Cursor 自动出首帧图 + 纯复制 13 段式提示词。**

基于 X 平台清理后的 **81 条真实 MUSE 真人实拍主样本** 与 **20 个精选标杆案例** 提炼而成的 AI 视频导演系统（不是提示词搬运库）。

---

## 🚀 快速安装（复制一句话发给你的 AI 即可）

不用自己敲命令，直接把下面对应的一句话发给你的 AI 助手，它会自动装好：

### 1. MUSE 安装（推荐 · 全自动出 MP4）
```text
帮我安装这个 Skill：https://github.com/hxhptt-dotcom/muse-video-director ，安装完成后告诉我怎么用。
```

### 2. Antigravity (AGY) 安装（出首帧图 + 提示词）
```text
帮我把 https://github.com/hxhptt-dotcom/muse-video-director 克隆安装到 ~/.gemini/config/skills/muse-video-director/，并运行 python scripts/validate_skill.py 验证安装成功。
```

### 3. Claude Code 安装（出首帧图 + 提示词）
```text
帮我把 https://github.com/hxhptt-dotcom/muse-video-director 克隆安装到 ~/.claude/skills/muse-video-director/，并确认 SKILL.md 可以正常激活。
```

### 4. Codex / Cursor / 通用 `.agents` 宿主安装
```text
帮我把 https://github.com/hxhptt-dotcom/muse-video-director 克隆安装到 .agents/skills/muse-video-director/，并确认可用。
```

<details>
<summary>开发者手动命令行安装（可选）</summary>

```bash
# Antigravity (AGY)
git clone https://github.com/hxhptt-dotcom/muse-video-director.git ~/.gemini/config/skills/muse-video-director

# Claude Code
git clone https://github.com/hxhptt-dotcom/muse-video-director.git ~/.claude/skills/muse-video-director

# Codex / Cursor（项目级）
git clone https://github.com/hxhptt-dotcom/muse-video-director.git .agents/skills/muse-video-director
```

</details>

---

## 🎬 装好怎么用（复制一句直接开拍）

- **日常抓拍**：`用 muse-video-director 拍一条：西湖美女回头的真实手机抓拍视频`
- **美女日常 Vlog（默认 12 秒随机）**：`用 muse-video-director 启动 T08，随机来一条 12 秒美女日常 Vlog`
- **美女日常 Vlog（20 秒分段连剪）**：`用 muse-video-director 启动 T08，拍一条 20 秒咖啡馆+逛街日常 Vlog`
- **高难度运镜**：`用 muse-video-director 做一个复杂 360 度甩转运镜的 10 秒视频`
- **懒人模式**：`用 muse-video-director，随便发挥，给我一个真人实拍视频`

---

## 双宿主自适应能力矩阵

| 运行宿主 | 探测到的能力 | 自动执行结果 |
|---|---|---|
| **MUSE 原生环境** | 原生生图 + 原生视频工具 | 策划分镜 → 生第 001 帧 → 调原生视频工具 **直出 MP4** → 9 维质检 |
| **AGY / Codex / Claude Code / Cursor** | 有生图、无原生视频工具 | 策划分镜 → 调宿主生图出高清首帧 → 输出 **纯复制 13 段式提示词 + 参数建议** |
| **纯文本聊天模型** | 无生图、无视频工具 | 输出 **完整首帧生图提示词 + 13 段式 MUSE 提示词**（明示未出图） |

---

## 八大导演模板（T01–T08）

| 模板 | 名称 | 核心适用场景 |
|---|---|---|
| **T01** | 手机生活抓拍 | 日常 Vlog、街角回头、咖啡馆、随手拍 |
| **T02** | 复杂摄影机运镜 | 360° 光轴滚转、暴力甩镜、真视差动态模糊 |
| **T03** | 多镜头剧情短片 | 3～5 镜硬切、跨空间切换、卡点与隐藏转场 |
| **T04** | 自拍与 POV 互动 | 男友第一视角（不露脸）、枕边/车内前置自拍 |
| **T05** | 微表情与情绪特写 | 眼神先动、光线触发反应、克制浅笑、不定格收尾 |
| **T06** | 古风与氛围实拍 | 宋代/历史建筑与服饰考据、自然光影、重力花瓣 |
| **T07** | 自定义创作 | 自由创意、跨模板融合、一句话补全或「随便」模式 |
| **T08** | 美女日常生活 Vlog | 19–24 岁中国成年女性日常（80% 真实干活 + 20% 瞄镜头，默认 12 秒、10–30 秒干净硬切禁白闪） |

---

## 自检与验证

```bash
python scripts/validate_skill.py
```

---

## ⚖️ 开源协议与免责声明

1. **开源协议**：本项目采用 **MIT License** 开源，详见 [LICENSE](LICENSE)。
2. **非官方声明**：本项目为独立社区开源项目，与 Meta / MUSE、OpenAI / Codex、Anthropic / Claude、Google / Antigravity 或任何其他 AI 厂商均**无官方隶属、授权或背书关系**。
3. **资料与版权说明**：摄影规律提炼自公开社区讨论的方法论统计；本仓库**不包含**任何第三方原始视频文件，也未分发受版权保护的商业素材。案例索引仅记录公开帖子 ID 供学习研究，若涉及权益问题请提 Issue 联系删除。
4. **合规与肖像权警告**：严禁将本 Skill 用于生成违法违规内容、未经授权的真实人物换脸/深度伪造（Deepfake）、侵犯他人肖像权或隐私权、未成年人不当内容或色情低俗内容。发布至抖音、小红书等平台时，请按平台规范主动勾选「AI 生成」内容标识。使用者须自行遵守所在地区法律法规及各 AI 平台的服务条款（ToS）。
5. **无效果担保（AS IS）**：AI 视频生成具有随机性，高频写法不代表 100% 出片保证。本软件按「现状」提供，不附带任何明示或暗示的担保，作者不对任何使用后果承担连带责任。
