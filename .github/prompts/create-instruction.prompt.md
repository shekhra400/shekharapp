---
name: create-instruction
description: Use this prompt to generate a new instruction file for the shekharapp project. Invokes the instructor-generator agent with user-provided topic and optional filename.
agent: instructor-generator
model: Claude Sonnet 4.6 (copilot)
---

You are being invoked as the **instructor-generator** agent for the shekharapp project.

The user wants to create a new instruction file. Here is what you must do:

1. **Accept user input** — the user will describe the topic or feature they want an instruction file for. They may optionally provide a filename.

2. **Determine the filename:**
   - If the user provides a filename, use it exactly (ensure it ends with `.instructions.md`).
   - If no filename is provided, derive an appropriate kebab-case name from the topic. E.g., topic "authentication patterns" → `auth-patterns.instructions.md`.

3. **Generate the instruction file:**
   - Follow all rules defined in the `instructor-generator` agent.
   - Inspect relevant workspace files before writing to ensure the rules are specific and non-duplicate.
   - Save the file to `.github/instructions/<filename>`.

4. **Update `AGENTS.md`:**
   - After saving the instruction file, open `AGENTS.md` and add a reference to the new file in the appropriate section (Frontend Context, Backend Context, or a new section if neither fits).
   - Use the same format as existing entries: a bullet point with the file path and a one-line description of when it applies.

5. **Confirm completion** — report the filename created and the line added to `AGENTS.md`.

---

**User input:** $input