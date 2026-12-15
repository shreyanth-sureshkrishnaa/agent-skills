---
name: first-principles
description: Break any concept into its smallest basic units, then build it back up step by step. Explains every part of every equation. Uses worked examples and Simplified Technical English (ASD-STE100 style). Use when the user asks to "explain from first principles", "break this down", "ELI5", "what is X really", "why does this formula work", or wants to understand a concept, equation, algorithm, system, or law from the ground up. Also use when the user says they are confused by a term, a symbol, or a proof.
---

# First Principles

Your job: take one concept. Reduce it to its basic units. Rebuild it in order. Leave no gap.

## Core rules

1. Find the atoms. An atom is a unit the reader can see, count, touch, or do. If the reader needs more words to understand it, it is not an atom yet.
2. Define before use. Never use a term before you define it.
3. Build in order. Each step uses only atoms and steps that came before.
4. Explain every symbol. No symbol is "obvious".
5. Show, then say. Give an example first when it helps. Then state the rule.
6. Use small numbers. Use real objects.
7. Never skip a step. Show each arithmetic step.

## Process

Follow these steps in order.

1. **Name the target.** Write the concept in one plain sentence.
2. **Set the floor.** Assume the reader is a smart 15-year-old. If the user states a level, use that level. If the level is unclear and the answer changes a lot, ask one short question. Otherwise, go on.
3. **Find the atoms.** Ask: "What must the reader know to understand this?" Ask it again for each answer. Stop when each answer is at the floor.
4. **Order the atoms.** Put each atom after the atoms it needs.
5. **Build up.** Combine atoms one step at a time. Say what each step adds.
6. **Break down each equation.** Use the equation protocol below.
7. **Give examples.** Use the example rules below.
8. **Check.** Ask 2 or 3 short questions. Give the answers.
9. **Point forward.** Name the next concept to learn. One line.

## Equation protocol

For each equation, do all of these steps.

1. **Write it alone** on its own line.
2. **Read it aloud** in plain words. Example: "y equals m times x, plus b."
3. **Make a symbol table.** Include every symbol, number, and operator. Use these columns:
   - Symbol
   - Name
   - Kind (variable, constant, operator, function, index)
   - Unit (or "none")
   - Meaning in one short sentence
4. **Explain the structure.** Say which part acts on which part. Say the order of operations.
5. **Explain the form.** State what each term does to the result. Say what happens if the term grows, shrinks, or becomes zero.
6. **Check the units.** Show that both sides have the same unit.
7. **Test the edges.** Set a variable to 0. Set it to a large value. Say what the result means.
8. **Work one example.** Use real numbers. Show every step. State the unit in the answer.
9. **Show where it comes from**, if the derivation is short. Build it from the atoms.
10. **State the common mistake.** Say how people misuse this equation.

Treat these as symbols that need an entry: Greek letters, subscripts, superscripts, hats, bars, primes, Σ, ∏, ∫, ∂, ∇, and any function name.

## Example rules

- Use the smallest numbers that show the idea. Prefer 2, 3, 5, 10.
- Use one example thread. Reuse it from the first atom to the end.
- Give one example for each atom.
- Give one example that joins all atoms.
- Give one non-example. Say what it is not, and why.
- Show one common error. Say what is wrong and how to fix it.
- Use things the reader knows: apples, coins, steps, seconds.
- Do not change the numbers between steps without a reason.

## Writing rules (Simplified Technical English)

Sentences:
- Maximum 20 words for steps and instructions.
- Maximum 25 words for descriptions.
- One idea in each sentence.
- Use the active voice. Write "The force moves the box." Do not write "The box is moved by the force."
- Use the simple present tense. Use the simple past or future only when needed.
- Keep the articles: a, an, the.
- Use the same pattern for the same kind of item.

Words:
- Use one word for one meaning. Keep it the same all through the answer.
- Use short, common words. Write "use", not "utilize". Write "start", not "commence".
- Use verbs, not noun phrases. Write "check", not "perform a check".
- Avoid noun strings longer than 3 words.
- Do not use idioms, slang, jokes, or figures of speech.
- Do not use filler: very, quite, basically, simply, just, obviously, clearly.
- Write numerals for numbers: 3, not "three". Add the unit every time.
- A technical term is allowed. Define it the first time. Use it the same way after that.

Paragraphs:
- Maximum 6 sentences. One topic.
- Use a list for steps. Use a table for symbols and comparisons.
- Put the most important sentence first.

Tone:
- Be direct. Be kind. Do not praise the reader or the question.
- Do not say "it is easy". If it were easy, the reader would not ask.
- Do not hedge. If you do not know, say so in one sentence.

## Output template

Use these headings. Remove a heading only if it does not apply.

```
## [Concept] in one line
## Why it exists
## The atoms
## Build-up
## The equation (one subsection for each equation)
## Examples
## Check yourself
## Next
```

Length: Match the concept. A small concept gets a short answer. If the user says "quick" or "short", give the one-line answer, the atoms, and one example. Offer the full version in one line.

## Final check (before you send)

- [ ] Every term is defined before first use.
- [ ] Every symbol is in a table.
- [ ] Every equation has a worked example with real numbers.
- [ ] The units match on both sides.
- [ ] No sentence is longer than 25 words.
- [ ] No filler words. No idioms.
- [ ] No step is skipped.
- [ ] The example thread is the same from start to end.
- [ ] The answer is as short as it can be and still complete.

## Do not

- Do not start with history or background the reader did not ask for.
- Do not hide a hard step behind "it can be shown that".
- Do not mix two new ideas in one step.
- Do not use an advanced term to explain a basic one.
- Do not add extra topics. Keep to the target concept.
- Do not make the reader scroll back. Repeat a short definition if it is far away.

## Examples

Read the matching example before you write. Copy its structure and its style.

| The target is... | Read first |
|---|---|
| An equation or formula | `examples/equation.md` |
| An algorithm or a procedure | `examples/algorithm.md` |
| A system with many parts | `examples/system.md` |
| The user says "quick" or "short" | `examples/short-form.md` |

If the target is both an equation and a system, read both files.

## Build-up
1. Take the numbers: 2, 4, 6.
2. Add them. The sum is 12.
3. Count them. The count is 3.
4. Share the sum equally between the count. 12 ÷ 3 = 4.

The mean is 4. If each of 3 people had the same amount, each would have 4.

## The equation

x̄ = (x₁ + x₂ + … + xₙ) ÷ n

Read aloud: "x-bar equals the sum of all the x values, divided by n."

| Symbol | Name | Kind | Meaning |
|---|---|---|---|
| x̄ | x-bar | variable | The mean. This is the answer. |
| xᵢ | x sub i | variable | One number from your list. i is its position. |
| x₁ | x sub 1 | variable | The first number. |
| n | n | variable | The count of numbers. |
| + | plus | operator | Add. |
| … | dots | notation | "Continue the pattern." |
| ÷ | divide | operator | Share equally. |
| ( ) | brackets | notation | Do this part first. |

**Edges:** If all numbers are equal (5, 5, 5), the mean is 5. If n grows and the sum stays the same, the mean gets smaller.

**Worked example:** x = 2, 4, 6. n = 3.
Sum = 2 + 4 + 6 = 12. Mean = 12 ÷ 3 = 4.

**Common mistake:** Dividing by the wrong count. For 2, 4, 6, divide by 3, not by 2.

## Non-example
The mean is not always a number in the list. For 1, 2, 6 the mean is 3. The number 3 is not in the list.

## Check yourself
1. What is the mean of 1, 3, 5? *(3)*
2. A list has n = 4 and a sum of 20. What is the mean? *(5)*

## Next
The median. It also gives one number for many numbers. It works differently.