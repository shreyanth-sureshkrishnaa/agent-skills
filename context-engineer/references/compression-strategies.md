
# Context Compression Strategies

## 1. Extractive Compression

Select important statements from the original
content without changing their meaning.

Useful when:
- Exact wording matters.
- Technical identifiers must be preserved.
- Legal or security instructions are involved.

## 2. Abstractive Compression

Generate a shorter representation of the original
content using new wording.

Useful when:
- Conversations contain repetitive explanations.
- Multiple statements express the same idea.

Risk:
- The model may introduce unsupported conclusions.

## 3. Hierarchical Compression

Compress information in multiple stages.

Example:

Raw conversation
    ↓
Message summaries
    ↓
Topic summaries
    ↓
Project summary

Useful for long-running agent sessions.

## 4. Semantic Compression

Preserve meaning and relationships rather than
the original sentence structure.

## Selection Rules

Never remove:
- Critical security constraints.
- Confirmed architectural decisions.
- Exact error messages when debugging.
- Important unresolved questions.
