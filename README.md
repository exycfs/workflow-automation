# Workflow Automation

Build and run automated workflows with triggers, conditions, and actions.

## Features
- YAML-based workflow definitions
- Cron and webhook triggers
- Conditional branching
- HTTP, email, and script actions
- MiMo V2.5 for intelligent routing

## Usage
```yaml
# workflow.yaml
name: deploy
trigger: webhook
steps:
  - run: "npm test"
  - if: "exit_code == 0"
    run: "npm run build"
  - notify: "Deploy complete!"
```

```bash
python main.py --workflow workflow.yaml
```
