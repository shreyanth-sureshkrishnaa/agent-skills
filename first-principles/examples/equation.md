# Example: equation

Shows: the full equation protocol. Target: softmax.
Use this file when the target is an equation or a formula.

---

## Softmax in one line
Softmax turns a list of scores into a list of probabilities.

## Why it exists
A model gives raw scores. They can be any number: 2, -5, 100.
You need numbers that are positive and add up to 1. Then you can read them as chances.

## The atoms
- **Score:** one raw number from the model. Example: 2.
- **Probability:** a number from 0 to 1. It states how likely an event is.
- **Sum:** the result of adding numbers.
- **Exponential:** e raised to a power. e is a fixed number. e ≈ 2.718.
- **Ratio:** one number divided by another. It states a share.

## Build-up
Example thread: the model gives 3 scores, one for each of 3 classes.

z = [2, 1, 0]

1. **Make every score positive.** Raise e to each score.
   - e² = 7.389
   - e¹ = 2.718
   - e⁰ = 1
   A power of e is always more than 0. Negative scores also become positive.
2. **Add the results.** 7.389 + 2.718 + 1 = 11.107.
3. **Find each share.** Divide each result by the sum.
   - 7.389 ÷ 11.107 = 0.665
   - 2.718 ÷ 11.107 = 0.245
   - 1 ÷ 11.107 = 0.090

The 3 shares add up to 1. They are probabilities.

## The equation

```
softmax(z)ᵢ = e^(zᵢ) ÷ Σⱼ e^(zⱼ)
```

Read aloud: "The softmax of z at position i equals e to the power of z-i, divided by the sum over all j of e to the power of z-j."

| Symbol | Name | Kind | Unit | Meaning |
|---|---|---|---|---|
| softmax(z)ᵢ | softmax of z, at i | function output | none | The probability for class i. This is the answer. |
| z | z | vector | none | The list of all scores. |
| zᵢ | z sub i | variable | none | The score for class i. |
| zⱼ | z sub j | variable | none | A score for any class j. j takes every position. |
| i | i | index | none | The class you want the probability for. |
| j | j | index | none | A counter. It goes over all classes. |
| e | Euler's number | constant | none | The fixed number 2.718... |
| e^(·) | exponential | function | none | Raise e to the power in the brackets. |
| Σⱼ | sigma over j | operator | none | Add the terms for every j. |
| ÷ | divide | operator | none | Share the top by the bottom. |

**Structure:**
- The top is the exponential of one score.
- The bottom is the sum of the exponentials of all scores.
- The top is one of the terms in the bottom. So the result is always between 0 and 1.

**What each part does:**
- e^(zᵢ) makes the score positive. A larger score gives a much larger result.
- The sum Σ makes the shares add up to 1.
- If zᵢ grows, its probability grows. The other probabilities shrink.

**Units:** The scores have no unit. The probabilities have no unit. Both sides match.

**Edges:**
- All scores equal: z = [1, 1, 1]. Each probability is 1 ÷ 3 = 0.333.
- Add the same number c to all scores. Nothing changes. e^(z+c) = e^c × e^z. The e^c cancels on the top and the bottom.
- One large gap: z = [10, 0, 0]. The result is [0.9999, 0.00005, 0.00005]. The largest score takes almost all the probability.
- A very large score, such as 1000, makes e^1000 too big for a computer. To fix this, subtract the largest score from every score first. The result does not change (see the rule above).

**Worked example:** z = [2, 1, 0]. Find the probability for i = 2 (score 1).
- Top: e¹ = 2.718.
- Bottom: e² + e¹ + e⁰ = 7.389 + 2.718 + 1 = 11.107.
- Result: 2.718 ÷ 11.107 = 0.245.

**Common mistake:** Reading softmax output as confidence. A model can give 0.99 and still be wrong. The output states how the scores compare. It does not state how sure the model is.

## Non-example
Dividing each score by the sum of scores is not softmax.
z = [2, 1, 0] gives [0.667, 0.333, 0]. The result adds up to 1.
But it fails for negative scores. z = [2, -1, 0] gives a negative share. A probability cannot be negative.

## Check yourself
1. What is softmax of [0, 0]? *([0.5, 0.5])*
2. What is softmax of [3, 3, 3, 3]? *([0.25, 0.25, 0.25, 0.25])*
3. You add 5 to every score. What happens to the output? *(Nothing. It does not change.)*

## Next
Cross-entropy loss. It measures how far these probabilities are from the correct answer.