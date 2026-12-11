# Montis MCP Resources

Public resource repository for the **Montis.icu Model Context Protocol (MCP) interface**.

This repository is intentionally separate from the Montis Python coaching engine and from the private Cloudflare Edge implementation.

## What this repository contains

Montis exposes a hosted MCP service at:

`https://montis.icu/mcp`

Human-readable MCP documentation is available at:

`https://montis.icu/mcp/docs`

This repository contains the public knowledge and instruction resources consumed by that hosted MCP service. It does **not** contain the MCP server implementation, authentication layer, Cloudflare configuration, credentials, KV/D1 state, or other private hosted-service infrastructure.

## Architecture boundary

```text
Intervals.icu
    ↓
Montis Cloudflare Edge Services       [private]
    ├─ OAuth / sessions 
    ├─ REST API
    ├─ MCP protocol + tool dispatch
    ├─ Intervals.icu data acquisition
    ├─ entitlement / service governance
    └─ Railway invocation
            ↓
Montis Python Engine                  [MIT]
            ↓
Governed semantic coaching output

MCP knowledge resources
    ↑
this repository                      [public]
```

The MCP interface is an Edge capability. The Montis Python engine does not implement the MCP protocol itself.

## MCP endpoint

The production MCP endpoint is:

```text
https://montis.icu/mcp
```

Transport: **Streamable HTTP**

### Authentication

OAuth (authorization code with PKCE `S256`) is handled by the hosted Montis Edge service. Discovery metadata is published at the standard well-known paths (`/.well-known/oauth-authorization-server` and `/.well-known/oauth-protected-resource`, also under `/mcp/`).

Supported AI clients identify themselves with a **Client ID Metadata Document (CIMD)**, so no client ID has to be entered when adding the connector. The server advertises `client_id_metadata_document_supported: true` and accepts these metadata documents, each only with its own redirect:

| Client | Client ID (metadata document URL) | Redirect |
|---|---|---|
| ChatGPT | `https://chatgpt.com/oauth/client.json` | `https://chatgpt.com/connector_platform_oauth_redirect` |
| Codex | `https://chatgpt.com/oauth/codex/client.json` | `http://localhost:<port>/callback` (any local port) |
| Claude (web, desktop, mobile) | `https://claude.ai/oauth/mcp-oauth-client-metadata` | `https://claude.ai/api/mcp/auth_callback` |
| Claude Code | `https://claude.ai/oauth/claude-code-client-metadata` | `http://localhost:<port>/callback` (any local port) |

Other MCP clients, and connections set up before CIMD, keep using the predefined public client (no client secret):

```text
intervals-mcp
```

#### Claude

Montis ICU Coach (MCP) is in Claude's connector directory. Open https://claude.ai/plugins/id/plugin_01RSnwooAnZywsVEbfuPSmKX?via=directory, add it to Claude and press **Connect**. If you already added Montis by hand, you can keep using it. You don't need both.

If you can't use the directory, add Montis by hand as a custom connector:

1. Open https://claude.ai/plugins?filter=connectors-only and choose **+ Custom**.
2. Add Name `Montis icu Coach MCP` and server URL: `https://montis.icu/mcp`
3. Choose Continue and select `Sign in now` (it wil default to CIMD) then `Add`

Either way, Claude will auto connect if you are already logged into Montis and Intervals.icu or prompt for authentication. Click `Allow` if prompted. 

Then add the two Montis Skills. Download them:

- [montis-coaching-claude-skill.zip](https://raw.githubusercontent.com/revo2wheels/montis-mcp-resources/main/skills/montis-coaching-claude-skill.zip)
- [montis-plan-builder-claude-skill.zip](https://raw.githubusercontent.com/revo2wheels/montis-mcp-resources/main/skills/montis-plan-builder-claude-skill.zip)

1. Open https://claude.ai/plugins?filter=skills-only and click `Add` and `Upload Plugin`
2. Drop the each Montis skill into Claude Plugin file box and Upload. Type / or @ followed by the skill name in any chat to use it.


#### Gemini

The Gemini app connects with the predefined public client:

1. Open https://gemini.google.com/customize/connectors and choose **+ Custom**.
2. Add MCP server URL: `https://montis.icu/mcp`
3. Under **Additional settings**, set Client ID to `intervals-mcp` and leave Client secret empty.
4. Choose **Next**, sign in with Intervals.icu if prompted, then choose **Allow** on the Montis page.

Then add the two Montis Skills. Download them:

- [montis-coaching-gemini-skill.zip](https://raw.githubusercontent.com/revo2wheels/montis-mcp-resources/main/skills/montis-coaching-gemini-skill.zip)
- [montis-plan-builder-gemini-skill.zip](https://raw.githubusercontent.com/revo2wheels/montis-mcp-resources/main/skills/montis-plan-builder-gemini-skill.zip)

1. At https://gemini.google.com/customize/skills, Open Create/Upload.
2. Drag the skills files into the `Upload skill box` and click continue
3. Toggle the skill on, then type / or @ followed by the skill name in any chat to use it.

#### Cursor and VS Code

Both take the predefined public client in their MCP configuration file. These entries follow each editor's own documentation and have not yet been tested with Montis.

Cursor (`~/.cursor/mcp.json`):

```json
{
  "mcpServers": {
    "montis": {
      "url": "https://montis.icu/mcp",
      "auth": { "CLIENT_ID": "intervals-mcp" }
    }
  }
}
```

VS Code with GitHub Copilot (`.vscode/mcp.json`):

```json
{
  "servers": {
    "montis": {
      "type": "http",
      "url": "https://montis.icu/mcp",
      "oauth": { "clientId": "intervals-mcp" }
    }
  }
}
```

The MCP service currently exposes the standard protocol operations used by supported clients, including:

- `initialize`
- `tools/list`
- `tools/call`
- `resources/list`
- `resources/read`
- `prompts/list`
- `prompts/get`

For current connection and testing instructions, see the hosted documentation at `https://montis.icu/mcp/docs`.

## Public MCP resources

The Montis MCP service serves these public knowledge resources from the `skills/` folder, the same files the Claude and ChatGPT skills ship with:

| MCP resource URI | Repository file | Purpose |
|---|---|---|
| `knowledge://system/tooling` | `skills/montis-coaching/references/tools_mcp.md` | Tool orchestration rules and execution semantics |
| `knowledge://training/workout-builder` | `skills/montis-coaching/references/workoutsv2.md` | Workout generation and interval construction rules |
| `knowledge://training/strength` | `skills/montis-coaching/references/strength_skill.md` | Strength-training methodology, endurance integration and progression rules |
| `knowledge://coaching/question-bank` | `skills/montis-coaching/references/question_bank_coaching.md` | Adaptive coaching prompts and questioning logic |
| `knowledge://coaching/decision-tree` | `skills/montis-coaching/references/question_bank_what_next.md` | Progression and follow-up coaching decision logic |
| `knowledge://coaching/montis-icu-skill` | `skills/montis-coaching/SKILL.md` | The Montis coaching skill for MCP-capable AI clients |
| `knowledge://coaching/terrain-execution` | `skills/montis-coaching/references/terrain_execution.md` | Terrain-execution analysis, segmentation, limiter detection and confidence rules |
| `knowledge://training/plan-builder` | `skills/montis-plan-builder/SKILL.md` | The Montis plan builder skill: multi-week periodised plans and Run and Ride race plans for an A race |
| `knowledge://training/periodization` | `skills/montis-plan-builder/references/periodization.md` | Deterministic weekly ramp, block and recovery math, weekly reconciliation |
| `knowledge://training/race-plans` | `skills/montis-plan-builder/references/race_plans.md` | Run and Ride race plan rules per distance and event |

When serving a resource, the MCP service removes skill front matter and the zip-install note, and turns `references/<file>.md` paths into the matching `knowledge://` URI. The files themselves are not changed. The `scripts/*.js` files are not served: MCP clients follow the reference rules by hand.

The service also offers two prompts that load a whole skill:

| MCP prompt | Loads |
|---|---|
| `montis_coaching` | `knowledge://coaching/montis-icu-skill` |
| `montis_plan_builder` | `knowledge://training/plan-builder` |

Both take an optional `request` argument, added after the skill text. A third prompt, `calendar_assistant`, guides safe calendar changes.

These files are runtime knowledge resources. Their paths and resource mappings should therefore be treated as stable interface contracts unless the corresponding private Edge configuration is updated at the same time.

The older copies in the repository root (`tools_mcp.md`, `workoutsv2.md`, `strength_skill.md`, `question_bank_coaching.md`, `question_bank_what_next.md`, `montis_icu_claude_skill_mcp_resource.md`) are no longer served and will be removed.

## MCP tools

The hosted MCP service exposes Montis capabilities through tools rather than implementing coaching logic in the language model.

Tool groups include:

- governed Montis reports such as weekly, season, wellness and summary reports;
- Intervals.icu activity, wellness, profile, curve and training-plan reads;
- calendar reads and governed calendar writes/deletes;
- coached-athlete access where authorised;
- training-update checks and other Montis service functions.

The exact live tool schema is defined by the hosted service. Use `tools/list` against `https://montis.icu/mcp` or consult `https://montis.icu/mcp/docs` for the current interface.

## Relationship to the Montis Engine

The MIT-licensed Python coaching engine is maintained separately in:

`https://github.com/revo2wheels/intervalsicugptcoach-public`

The engine is responsible for deterministic coaching computation and governed semantic output. It can operate from locally acquired Intervals.icu data or from prefetched evidence supplied by the hosted Montis Edge service.

MCP is a presentation/integration layer above that engine:

```text
MCP client
   ↓
Montis Edge MCP service
   ↓
Montis APIs / Railway engine
   ↓
Governed coaching output
   ↓
AI dialogue
```

**Data access is not coaching intelligence.** MCP provides the interface; Montis provides the governed coaching intelligence behind it.

## What is not included here

The following remain private parts of the hosted Montis service and are not part of this repository:

- Cloudflare Worker implementation
- OAuth client secrets
- JWT signing secrets
- Internal service keys
- KV and D1 bindings/data
- Intervals.icu stored tokens
- browser session data
- webhook secrets
- hosted LLM API keys
- rate limiting, entitlement and push-notification infrastructure

No production secret values should ever be committed to this repository.

## Development rule

Changes to a resource file must remain compatible with the resource URI expected by the hosted MCP service. If a file under `skills/` is moved or renamed, or a resource URI changes, the corresponding Cloudflare `RESOURCE_MAP` must be updated before deployment.

## Related documentation

- Montis MCP documentation: `https://montis.icu/mcp/docs`
- Montis product: `https://www.montis.icu/`
- Montis science: `https://www.montis.icu/science.html`
- Montis technical design: `https://www.montis.icu/pipeline.html`
- Montis Python engine: `https://github.com/revo2wheels/intervalsicugptcoach-public`

## License

Unless otherwise stated in individual files, repository content is published under the repository licence. Hosted Montis services, private infrastructure, credentials, branding and service operation are not granted by the presence of these public MCP resources.
