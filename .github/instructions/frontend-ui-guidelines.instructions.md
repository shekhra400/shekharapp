---
description: "Use when creating or editing frontend UI code in HTML, CSS, or inline HTML/CSS in Python. Enforces blue primary buttons with pink borders and consistent button states."
name: "Frontend UI Guidelines"
applyTo:
  - "**/*.html"
  - "**/*.css"
  - "**/*.py"
---
# Frontend UI Guidelines

## Required Rules

- Before any frontend style edit, read this instruction file and apply all Required Rules.
- Treat blue as the default project primary button theme.
- Primary buttons must use a blue background with readable text contrast.
- Primary button borders must be pink (`#ec4899`).
- Define button colors via CSS variables/tokens, not repeated hardcoded values.
- All frontend class names must start with `shek-`.
- Provide consistent button states: default, hover, active, focus-visible, and disabled.
- Keep focus-visible styles clear and accessible.
- Do not replace token-based values with hardcoded colors for primary button styles.
- If a user request conflicts with these rules, keep these rules and call out the conflict explicitly.

## Enforcement (Strict)

- Treat these rules as MUST requirements, not suggestions.
- If a change affects primary buttons, verify all required states exist before completing the task.
- Primary button CSS must include and use these tokens:
  - `--btn-primary: #2563eb`
  - `--btn-hover: #1d4ed8`
  - `--btn-active: #1e40af`
  - `--btn-border: #ec4899`
  - `--btn-focus: #93c5fd`
  - `--btn-disabled: #93c5fd`
  - `--btn-text: #ffffff`
- Required selector coverage for primary buttons:
  - `.btn-primary`
  - `.btn-primary:hover`
  - `.btn-primary:active`
  - `.btn-primary:focus-visible`
  - `.btn-primary:disabled`
- Primary button border declaration must be token-based:
  - `border: 1px solid var(--btn-border);`
- Classname pattern requirement:
  - Use only class names matching `^shek-[a-z0-9-]+$`.
- Do not mark the task complete if any required token or selector coverage is missing.

## Guidance

- If secondary or ghost buttons exist, keep primary action visually dominant.
- Avoid unrelated primary button colors unless explicitly requested by the user.

## Suggested Defaults

- Primary background: `#2563eb`
- Hover background: `#1d4ed8`
- Active background: `#1e40af`
- Border color: `#ec4899`
- Focus ring: `#93c5fd`
- Disabled background: `#93c5fd`
- Primary text: `#ffffff`
