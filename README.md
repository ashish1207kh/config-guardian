# ConfigGuardian

**Secure configuration · Python 3.10+ · Standard library only**

Check a local dotenv-style configuration for risky flags and missing deployment controls.

## Quick start

From this project directory:

```bash
python tool.py examples/config.env
```

Findings contain key names, never configuration values.

## Verify the project

```bash
python -m unittest discover -v
```

## Scope and limitations

This is an educational, offline defensive security utility. Process files you own
or are authorized to analyze. It does not send data to external services, perform
live reconnaissance, or automatically remediate production systems. Use human
review and appropriate organizational controls before relying on findings.
