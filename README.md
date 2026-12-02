# MCP Filesystem Server

A filesystem MCP tool that stays inside one root. Paths that escape the folder are refused.

People look this up as `mcp filesystem server github` when they want source code they can run, read, and change.

## Features

- Reads and writes use paths relative to the root.
- Parent segments and absolute paths are refused.
- A write then a read returns the same text.
- Missing files raise FileNotFoundError.

## Quick start

```bash
python mcp_filesystem.py
python test_mcp_filesystem.py
```

## Example

```python
from mcp_filesystem import Root
print("use Root(path) in a folder you control")
```

## How it fits together

Point Root at a folder you choose. The agent can only see files under that folder.

## Limits

The tool does not follow symlinks outside the root. Tests use a temporary directory.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
