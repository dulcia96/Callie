# Category Rich Text Skill

SEO-rich text content block generator for e-commerce category pages.

## Overview

This skill generates engaging content blocks with natural anchor text for category pages. It creates 3 content blocks per category with 6-9 contextual anchor text links, designed to improve internal linking structure and SEO performance.

## Installation

### Claude Code (user-level)

```bash
git clone https://github.com/your-org/category-rich-text-skill.git ~/.claude/skills/category-rich-text-skill
```

### Claude Code (project-level)

```bash
git clone https://github.com/your-org/category-rich-text-skill.git .claude/skills/category-rich-text-skill
```

### Cursor

```bash
git clone https://github.com/your-org/category-rich-text-skill.git .cursor/rules/category-rich-text-skill
```

### VS Code Copilot

```bash
git clone https://github.com/your-org/category-rich-text-skill.git .github/skills/category-rich-text-skill
```

### Universal (Codex CLI, Gemini CLI, Kiro, etc.)

```bash
git clone https://github.com/your-org/category-rich-text-skill.git ~/.agents/skills/category-rich-text-skill
```

## Usage

```
/category-rich-text-skill Generate rich text for 活动/mother's day/mothers_day_categories.tsv
/category-rich-text-skill Create anchor text content for 父亲节/father's day/fathers_day_categories.tsv
/category-rich-text-skill Build category page rich text for all categories in categories.tsv
/category-rich-text-skill 为珠宝分类页创建富文本内容
```

## Input Format

The skill expects a TSV file with these columns:
- `Id` - Unique category identifier
- `Level` - Category hierarchy level (1=parent, 2=sub-category)
- `Pid` - Parent category ID
- `Name` - Category display name
- `Url` - URL slug
- `Sort` - Sorting/ranking priority (higher = more important)

## Output

For each Level 2 sub-category, the skill generates:
- Category title
- Full URL
- 3 content blocks with 2-3 anchor text links each
- All links include tracking parameter: `?callie_ref=category_page&section=rich_text`

## Content Structure

- **Block 1**: Direct product/category relevance
- **Block 2**: Use case, occasion, or recipient expansion
- **Block 3**: Cross-category exploration or complementary suggestions

## Files

```
category-rich-text-skill/
├── SKILL.md          # Skill definition and trigger
├── scripts/
│   └── parse_category.py   # TSV parser
├── references/
│   ├── category-tsv-format.md    # Column format documentation
│   └── writing-guide.md          # Tone and style guide
├── install.sh        # Cross-platform installer
└── README.md         # This file
```
