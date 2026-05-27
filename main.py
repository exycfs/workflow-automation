#!/usr/bin/env python3
"""Workflow Automation - Run automated workflows from YAML configs."""
import argparse, yaml
from engine import WorkflowEngine

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--workflow", required=True, help="YAML workflow file")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    with open(args.workflow) as f:
        config = yaml.safe_load(f)
    engine = WorkflowEngine(dry_run=args.dry_run)
    result = engine.execute(config)
    print(f"\nWorkflow '{config.get('name', 'unnamed')}' completed: {result['status']}")
    print(f"Steps executed: {result['steps_run']}/{result['steps_total']}")

if __name__ == "__main__":
    main()
