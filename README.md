# Vibe PRD Writer Skill

帮你快速写出一页纸 PRD，专门给 vibe coding 用的——喂给 AI 就能直接开干的那种。

## 安装位置

`~/.claude/skills/prd-assistant/`

## 如何使用

### 触发方式

说这些话就能触发：

- "帮我写个PRD"
- "我想做一个XX"
- "帮我梳理需求"
- "我要vibe code一个产品"

### 工作流程

```
第一步：判断你的状态
    ├─ 想法模糊 → 一步步引导你想清楚
    └─ 需求清晰 → 快速确认关键点，直接出 PRD

第二步：5 个问题锁定范围（一个一个问，别急）
    1. 为什么要做这个？（最重要）
    2. 给谁用？（不接受"所有人"）
    3. 核心功能是什么？（只能选一件事）
    4. 明确不做什么？（比"做什么"更重要）
    5. 怎么算成功？（验收标准）

第三步：推荐技术方案
    └─ 根据你的需求自动判断，推荐合适的方案

第四步：生成一页纸 PRD
    └─ 产品定位、目标用户、核心功能、不做什么、技术方案、执行指令

第五步：质量自检
    └─ 对照清单检查，不通过就提建议
```

## 文件结构

```
prd-assistant/
├── SKILL.md              # 核心 Skill 文件（AI 会读取）
├── README.md             # 这个文件
├── templates/
│   ├── prd-template.md   # PRD 模板（参考用）
│   └── example-prd.md    # 示例 PRD（笔记应用）
└── scripts/
    ├── check_prd.py      # 检查 PRD 完整性
    └── prd_to_prompt.py  # 转换为 AI 执行指令
```

## 5 个核心问题

| 问题 | 为什么问 |
|-----|---------|
| 为什么要做这个？ | 如果"为什么"说不清楚，后面都是空的 |
| 给谁用？ | "所有人"等于"没人"，要具体场景 |
| 核心功能是什么？ | 只能选一件事，帮你砍需求 |
| 明确不做什么？ | 没有边界的 PRD 会失控 |
| 怎么算成功？ | 没有验收标准就是许愿清单 |

## 技术方案推荐

| 产品类型 | 推荐方案 |
|---------|---------|
| 纯展示类 | HTML + Tailwind + 静态部署 |
| 有 AI 交互 | Next.js + AI API + Vercel |
| 需要存数据 | Next.js + Supabase + Vercel |
| 不确定 | Next.js + Tailwind + Vercel（默认） |

## 使用脚本

```bash
# 检查 PRD 完整性
python ~/.claude/skills/prd-assistant/scripts/check_prd.py ./my-prd.md

# 转换为 AI 执行指令
python ~/.claude/skills/prd-assistant/scripts/prd_to_prompt.py ./my-prd.md
```

## 注意事项

✅ **适合：**
- vibe coding 前的准备
- 澄清产品想法
- 快速原型

❌ **不适合：**
- 给老板看的汇报 PRD
- 市场分析和竞品调研
- 做与不做的方向决策

## 这个 Skill 的风格

- 语气像朋友，不太正式
- 重点是"可执行"，不是"专业"
- 帮你把想法变清晰，不是审查你的想法
- 一步步来，不着急
