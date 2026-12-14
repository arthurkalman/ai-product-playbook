# Customize without forking the method

Optionally add `.product/config.yaml` at the product root. This is a human-readable preference file interpreted by the assistant. It is not executed. Omit keys to keep automatic selection.

```yaml
language: fr
providers:
  design.prototype: project
  testing.journey: project
  engineering.review: egm
artifacts:
  requirements: docs/requirements.md
  design: docs/design-system.md
constraints:
  - Keep all research local
  - Stop at release readiness
```

Use provider IDs from the [map](../registry/capabilities.yaml). Explicit user instructions and actual access take priority. A listed provider never grants permission to contact a service. Explain unavailable choices and use a local fallback unless the user requires that integration.

To change organization-wide defaults, edit the registry in a fork, validate and reinstall the bundles. Add a new stage only when it introduces a distinct decision or failure mode. See [contribution guidance](../CONTRIBUTING.md).
