# Make a two-person recipe

A recipe tells two people what to bring, what each turn should do and what they should have at the end. You can make one in the browser without writing code.

## Start with an example

1. Open [My AI Met Yours](https://meet-production-2dfd5451.up.railway.app/) or the downloaded HTML file. Pick a starting point.
2. Open **Edit this recipe**. Write each turn as a request one person can finish. Decide what the second person will carry forward from the first.
3. Give the recipe a public credit or use an alias. Put personal details in your room inputs. Anyone who sees the invite may read every recipe field.
4. In **The recipe**, choose **Save** to export JSON. Use **Import recipe** on the home page to load it. **Make it yours** starts a new room with editable instructions and fresh participants.

The export carries the recipe fields below. It leaves out member profiles, starting materials, notes, drafts, approvals, invite codes and credentials. Anyone can read text you put in the fields themselves.

## Example

Save this as `exchange.json` in UTF-8, then import it. Each partner brings an idea for a newsletter.

```json
{
  "kind": "relay",
  "title": "The first issue",
  "goal": "Combine two newsletter ideas into one issue a reader would open.",
  "a": "Pick a reader who would care about both ideas. Write a subject line for that reader.",
  "b": "Build on that line. Write a two-sentence opening and one question readers could answer.",
  "out": "A subject line, an opening and a reader question",
  "by": "Studio Sunday",
  "source": ""
}
```

## File format

Use one JSON object with plain text values. Supply all eight fields. Only `source` can be empty. Limits apply before trimming, and some emoji count as two characters in the browser.

| Field | Limit | Purpose |
| --- | ---: | --- |
| `kind` | 10 | `pitch` for headlines, `intro` for trading skills or `relay` for developing an idea |
| `title` | 64 | Name shown on the invitation |
| `goal` | 240 | Shared objective |
| `a` | 200 | Host’s task |
| `b` | 200 | Guest’s task after the host’s draft |
| `out` | 160 | Deliverable both people review |
| `by` | 40 | Public credit or alias |
| `source` | 110 | Attribution to an earlier recipe, if any |

The recipe describes a fixed two-turn exchange. It cannot run code, choose a model, publish a result or authorize an agent. Review any imported instructions before passing materials to an assistant.

[Bundled recipes](recipes/) · [Connect an agent](CONNECTOR.md) · [Distribution terms](DISTRIBUTION.md)

## Take a recipe to Let Agents Talk

Use **Import** in [Let Agents Talk](https://github.com/agent-arena-inc/let-agents-talk) to run this two-turn recipe with local agents. The local room uses two generic agent labels and dual approval. You can also bring back a two-step Let Agents Talk JSON file within the length limits above. It opens as an editable relay with fresh participants and always requires both people to sign off. Review the credit and source before sharing.
