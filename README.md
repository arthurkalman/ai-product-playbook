# AI Product Development Playbook

Two portable skills for deciding what to build, challenging what already exists and following the result through delivery. Run them in Claude Code or Codex, or follow the Markdown guides yourself.

| Start here | Use when | First decision |
| --- | --- | --- |
| [product-create](methodology/workflows/product-create.md) | You have an idea for a new product | Is the problem worth solving? |
| [product-rethink](methodology/workflows/product-rethink.md) | You have an existing product or journey | What should stay, change or disappear? |

Both paths share [nine delivery steps](methodology/workflows/product-create.md#shared-delivery) covering requirements, UX, UI, technical decisions, implementation, verification, release and learning. Stop at a recommendation or prototype when that is all you need.

## Install

Run this in your product directory with Node.js and npx available. No Python or manual checkout is required.

```sh
npx skills add arthurkalman/ai-product-playbook
```

Choose your skills and assistants in the prompts, or install both skills for Claude Code and Codex in this project with one command.

```sh
npx skills add arthurkalman/ai-product-playbook --project -a claude-code -a codex -y
```

Open a fresh session in your product directory. Each skill includes its own guides, templates and tool registry. Integrations are optional. If you already installed v1.0.0, [review the migration steps](docs/installation.md#migrate-from-v100) before replacing the old folders.

[Installation options](docs/installation.md) · [Offline ZIP](https://github.com/arthurkalman/ai-product-playbook/releases/latest) · [First session](docs/getting-started.md) · [Resume across assistants](docs/resuming-work.md)

## Try a cycle

**Claude Code**

```text
/product-create Tutors lose income after last-minute cancellations. Plan the cheapest test before we build anything. Save the decision rule.
```

**Codex CLI or IDE**

```text
$product-rethink Audit our monthly export. Finance depends on it despite low click counts. Recommend what to keep or change. No code edits.
```

Use the equivalent `/product-rethink` or `$product-create` in the other host. In a skill picker, select the skill and provide the same request. Write in your own language.

**Continue in another session**

```text
$product-create Resume from .product/STATE.md. Evaluate the new interview notes against the saved rule and stop at a recommendation.
```

Enter these requests in the assistant's chat. For a guided walkthrough, see [cancelled lessons](examples/product-create/README.md) and [the monthly export](examples/product-rethink/README.md). Both examples use explicitly fictional data.

## How it works

| Layer | Responsibility |
| --- | --- |
| [Method](methodology/execution.md) | Goals, inputs, prompts, checks, stop and return paths |
| [Registry](registry/README.md) | Capability lookup, optional tools, commands and fallback procedures |
| [Skills](skills) | Two short entry points sharing the same sources |
| [Templates](templates) | Reusable notes for evidence, decisions and deliverables |
| [Project checkpoint](methodology/workflow-state.md) | Portable scope, evidence status and next action under `.product/` |

No background process, remote account or third-party skill is needed to follow the method. Host permissions and access determine which checks can actually run. Automated tests, a design critique and observations of real users answer different questions.

## Maintain

Read [tool selection](docs/tool-selection.md), [customization](docs/customization.md), [contributing and testing](CONTRIBUTING.md) and [release notes](CHANGELOG.md).

[Apache License 2.0](LICENSE). Third-party integrations are referenced separately and retain their own licenses and terms.
