# batch-short-video-production-skill

一个通用的批量短视频生产 Skill / 项目模板，用来把一批原始素材整理成多条可发布短视频。

它的核心逻辑不是“自动拼接”，而是：

1. 先识别素材内容和表达价值；
2. 再选择素材组合，确定视频主题；
3. 先写脚本和分镜；
4. 再按照脚本剪辑；
5. 最后输出成片、字幕、音效、BGM、授权和剪辑说明。

适用场景包括运动训练、篮球训练、教育课程、本地门店、产品测评、企业品牌、活动回顾、知识科普等。

## 项目结构

```text
batch-short-video-production-skill/
  SKILL.md
  agents/openai.yaml
  references/
  references/industry-presets/
  templates/
  templates/hyperframes/
  scripts/
  examples/
  assets/
  config.example.json
  ASSET_LICENSES.md
  LICENSE
```

## 快速使用

1. 把需要分析的素材放到你自己的素材目录，不要提交到 GitHub。
2. 用 `scripts/analyze_videos.py` 生成素材清单。
3. 用 `scripts/create_contact_sheets.py` 生成抽帧预览图，方便筛选可用片段。
4. 参考 `templates/batch-plan-template.md` 先做批量选题计划。
5. 每条视频都先填写 `templates/video-script-template.md`。
6. 按脚本剪辑，输出 `edit_notes.md`。

示例：

```powershell
python scripts/analyze_videos.py ".\demo-source" --output output\asset_inventory.json
python scripts/create_contact_sheets.py ".\demo-source" --output output\contact_sheets
```

## 设计原则

- 主素材必须服务于主题，不做无意义拼接。
- 每条视频只讲一个重点。
- 开头 1-2 秒先给有效画面和明确钩子。
- 配音、字幕和画面必须同步。
- 字幕底部留安全区，不遮挡主体动作和平台按钮。
- 普通字幕和重点字幕用字号、字重、颜色区分。
- 转场以快切、动作顺接、速度切、遮罩滑动、轻微闪白、图形线条为主。
- 示例图或解释图建议用 AI 生成，避免在原视频上叠加粗糙图形。
- BGM 不盖过旁白。
- 外部素材必须免版权、可商用或拥有授权。

## 不提交到 GitHub 的内容

请不要提交：

- 原始人物视频；
- 未经授权的人物隐私素材；
- 未授权字体；
- 未授权音乐和音效；
- 商业素材库下载文件；
- 导出的临时大文件。

这些内容已在 `.gitignore` 中默认排除。

## GitHub 上传建议

第一次上传可以按这个顺序：

```powershell
git init
git add .
git commit -m "Initial batch short video production skill"
git branch -M main
git remote add origin https://github.com/YOUR_NAME/batch-short-video-production-skill.git
git push -u origin main
```

上传前请检查 `ASSET_LICENSES.md` 和 `PRIVACY.md`，确认项目中没有任何未授权媒体文件或个人信息。
