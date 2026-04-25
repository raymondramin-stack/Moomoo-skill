# Moomoo OpenAPI Skills Installation

Installed following the [Quick Start guide](https://openapi.moomoo.com/moomoo-api-doc/en/file/moomoo-openapi-skills-EN.html) from [moomoo-agent-hub](https://github.com/MoomooOpen/moomoo-agent-hub).

## Skills Installed

| Skill | Location | Description |
|-------|----------|-------------|
| `install-opend` | `~/.claude/skills/install-opend/SKILL.md` | OpenD installation assistant for Windows/macOS/Linux |
| `moomooapi` | `~/.claude/skills/moomooapi/SKILL.md` | Trading & market data assistant |

## OpenD

- **Version**: 10.4.6408
- **Platform**: Ubuntu 18.04 (compatible with Ubuntu 24.04)
- **Location**: `/opt/moomoo-opend/moomoo_OpenD_10.4.6408_Ubuntu18.04/`
- **GUI AppImage**: `moomoo_OpenD-GUI_10.4.6408_Ubuntu18.04/moomoo_OpenD-GUI_10.4.6408_Ubuntu18.04.AppImage`

To launch OpenD (requires a display):
```bash
/opt/moomoo-opend/moomoo_OpenD_10.4.6408_Ubuntu18.04/moomoo_OpenD-GUI_10.4.6408_Ubuntu18.04/moomoo_OpenD-GUI_10.4.6408_Ubuntu18.04.AppImage
```

Default connection: `127.0.0.1:11111`

## Python SDK

- **Package**: `moomoo-api` v10.4.6408
- **Virtual environment**: `/opt/moomoo-venv/`

```bash
source /opt/moomoo-venv/bin/activate
python -c "from moomoo import *; print('Ready')"
```

## Usage

Once OpenD is running, use the `/moomooapi` skill in Claude Code for trading and market data queries.
