# Agent swarms in 2026

*A field guide to LLM orchestration · 31 December 2026 · UTC*

[Interactive guide](agent-swarms-2026.html) · [Filterable CSV](swarm-catalog.csv) · [Tested Python example](try_swarms.py)

The survey covers 140 profiles across 139 repositories. There are 79 reusable libraries and SDKs. Of 37 repositories created in 2026, eight are in the library category. Four more package names first appear in 2026 in earlier repositories. All 140 have a dated update this year. The catalog includes 128 release records, one preview record and eleven code commits.

## Which library to start with

### A specialist should take over

Use Strands for a team that decides where to hand off. Choose the OpenAI SDK for a concise manager-versus-transfer API. For TypeScript and persistent active-agent state, check LangGraph Swarm JS.

[Strands Agents SDK](https://github.com/strands-agents/harness-sdk) · [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) · [LangGraph Swarm JS](https://github.com/langchain-ai/langgraphjs)

### Branches must run together or resume

LangGraph is my first pick when joins, approval points and replay matter. Choose ADK for Google infrastructure or Microsoft Agent Framework for .NET and Python teams.

[LangGraph](https://github.com/langchain-ai/langgraph) · [Google ADK](https://github.com/google/adk-python) · [Microsoft Agent Framework](https://github.com/microsoft/agent-framework)

### Roles and ownership matter most

CrewAI is a straightforward first prototype with named deliverables. Agno exposes different team modes. AgentScope fits a leader that creates workers at runtime.

[CrewAI](https://github.com/crewAIInc/crewAI) · [Agno](https://github.com/agno-agi/agno) · [AgentScope](https://github.com/agentscope-ai/agentscope)

### A parent needs tightly scoped specialists

Deep Agents keeps long research out of the main context. Pydantic AI suits typed Python and shared usage limits. Mastra gives TypeScript teams subagents and workflows.

[Deep Agents](https://github.com/langchain-ai/deepagents) · [Pydantic AI](https://github.com/pydantic/pydantic-ai) · [Mastra](https://github.com/mastra-ai/mastra)

### Run several coding agents

For programmatic control, start with Sandcastle. Gas City is useful for persistent mixed-CLI teams. Symphony suits a tracker that already defines the work. Keep repository writes isolated.

[Sandcastle](https://github.com/mattpocock/sandcastle) · [Gas City](https://github.com/gastownhall/gascity) · [Symphony](https://github.com/openai/symphony)

### Prefer Go, Rust or the JVM

Eino has a host and specialist pattern. Rig ships runnable Rust examples. LangChain4j offers agentic interfaces for Java. For typed Rust messaging, compare AutoAgents.

[Eino](https://github.com/cloudwego/eino) · [Rig](https://github.com/0xPlaygrounds/rig) · [LangChain4j Agentic](https://github.com/langchain4j/langchain4j)

### Only projects with 2026 repositories

MASFactory makes the graph inspectable. Open Multi-Agent offers a local approval demo. OpenCollab lets you compare collaboration patterns under the same coding runtime.

[MASFactory](https://github.com/BUPT-GAMMA/MASFactory) · [Open Multi-Agent](https://github.com/open-multi-agent/open-multi-agent) · [OpenCollab](https://github.com/RISE-X-Lab/OpenCollab)

### Train or study the team itself

SmolSwarm collects training traces and compares against serial work. RecursiveMAS requires model internals. OASIS is for simulated societies, a different use from delegating business tasks.

[SmolSwarm](https://github.com/huggingface/smol-swarm) · [RecursiveMAS](https://github.com/RecursiveMAS/RecursiveMAS) · [OASIS](https://github.com/camel-ai/oasis)

## 2026 chronology

The dates in the first column identify the first artifact found in the selected distribution or an explicit announcement. A project may have circulated earlier. The second date is an update chosen as evidence of 2026 activity. A release can include unrelated changes. An entry in the earlier repository group may have its first formal GitHub release this year.

The interactive guide also sorts by update or repository date. Links in the table open the original evidence.

### Repositories created in 2026

| First record | Project · GitHub | Type | 2026 update | License |
|---|---|---|---|---|
| [2026-01-09](https://registry.npmjs.org/oh-my-claude-sisyphus/1.0.0) | [Oh My ClaudeCode](https://github.com/Yeachan-Heo/oh-my-claudecode) | Coding tool | [2026-12-30 · 5.31.1](https://registry.npmjs.org/oh-my-claude-sisyphus/5.31.1) | [MIT](https://github.com/Yeachan-Heo/oh-my-claudecode/blob/main/LICENSE) |
| [2026-01-14](https://github.com/microsoft/copilot-sdk/releases/tag/v0.1.10) | [Microsoft Copilot SDK](https://github.com/microsoft/copilot-sdk) | Library | [2026-12-18 · v2.0.16](https://github.com/microsoft/copilot-sdk/releases/tag/v2.0.16) | [MIT](https://github.com/microsoft/copilot-sdk/blob/main/LICENSE) |
| [2026-01-26](https://registry.npmjs.org/opencode-swarm/1.0.0) | [OpenCode Swarm](https://github.com/ZaxbyHub/opencode-swarm) | Coding tool | [2026-12-30 · 7.208.9](https://registry.npmjs.org/opencode-swarm/7.208.9) | [MIT](https://github.com/ZaxbyHub/opencode-swarm/blob/main/LICENSE) |
| [2026-02-09](https://github.com/github/squad/releases/tag/v0.2.0) | [Squad](https://github.com/github/squad) | Coding tool | [2026-11-19 · v2.0.0](https://github.com/github/squad/releases/tag/v2.0.0) | [MIT](https://github.com/github/squad/blob/dev/LICENSE) |
| [2026-02-12](https://github.com/TinyAGI/tinyagi/releases/tag/v0.0.1) | [TinyAGI](https://github.com/TinyAGI/tinyagi) | Runtime | [2026-03-26 · v0.0.20](https://github.com/TinyAGI/tinyagi/releases/tag/v0.0.20) | [MIT](https://github.com/TinyAGI/tinyagi/blob/main/LICENSE) |
| [2026-02-13](https://registry.npmjs.org/oh-my-codex/0.1.1) | [Oh My Codex](https://github.com/Yeachan-Heo/oh-my-codex) | Coding tool | [2026-12-31 · 0.35.0](https://registry.npmjs.org/oh-my-codex/0.35.0) | [MIT](https://github.com/Yeachan-Heo/oh-my-codex/blob/main/LICENSE) |
| [2026-02-14](https://pypi.org/project/masfactory/1.0.0.post3/) | [MASFactory](https://github.com/BUPT-GAMMA/MASFactory) | Library | [2026-05-19 · 1.0.4](https://pypi.org/project/masfactory/1.0.4/) | [Apache-2.0](https://github.com/BUPT-GAMMA/MASFactory/blob/main/LICENSE) |
| [2026-02-23](https://github.com/cft0808/edict/commit/5b46f67603eac41db4009a0b67935dd0470b6966) | [Edict](https://github.com/cft0808/edict) | Runtime | [2026-04-27 · ae3942bc](https://github.com/cft0808/edict/commit/ae3942bc87bf943daad786b53dfb21ae44780232) | [MIT](https://github.com/cft0808/edict/blob/main/LICENSE) |
| [2026-02-23](https://github.com/swarmclawai/swarmclaw/releases/tag/v0.1.0) | [SwarmClaw](https://github.com/swarmclawai/swarmclaw) | Runtime | [2026-06-30 · v1.9.40](https://github.com/swarmclawai/swarmclaw/releases/tag/v1.9.40) | [MIT](https://github.com/swarmclawai/swarmclaw/blob/main/LICENSE) |
| [2026-03-04](https://github.com/microsoft/conductor/releases/tag/v0.1.0) | [Microsoft Conductor](https://github.com/microsoft/conductor) | Coding tool | [2026-12-30 · v0.1.59](https://github.com/microsoft/conductor/releases/tag/v0.1.59) | [MIT](https://github.com/microsoft/conductor/blob/main/LICENSE) |
| [2026-03-09](https://github.com/paperclipai/paperclip/releases/tag/v0.3.0) | [Paperclip](https://github.com/paperclipai/paperclip) | Runtime | [2026-12-22 · v2026.1221.0](https://github.com/paperclipai/paperclip/releases/tag/v2026.1221.0) | [MIT](https://github.com/paperclipai/paperclip/blob/master/LICENSE) |
| [2026-03-17](https://github.com/gastownhall/gascity/releases/tag/v0.13.0-rc2) | [Gas City](https://github.com/gastownhall/gascity) | Coding tool | [2026-12-31 · v1.6.1](https://github.com/gastownhall/gascity/releases/tag/v1.6.1) | [MIT](https://github.com/gastownhall/gascity/blob/main/LICENSE) |
| [2026-03-18](https://pypi.org/project/clawteam/0.1.1/) | [ClawTeam](https://github.com/HKUDS/ClawTeam) | Coding tool | [2026-03-23 · 0.2.0](https://pypi.org/project/clawteam/0.2.0/) | [MIT](https://github.com/HKUDS/ClawTeam/blob/main/LICENSE) |
| [2026-03-19](https://registry.npmjs.org/@composio%2fao/0.1.0) | [Agent Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator) | Coding tool | [2026-12-28 · v0.16.3](https://github.com/OrchestratorInc/agent-orchestrator/releases/tag/v0.16.3) | [Apache-2.0](https://github.com/OrchestratorInc/agent-orchestrator/blob/main/LICENSE) |
| [2026-03-26](https://registry.npmjs.org/@ai-hero%2fsandcastle/0.0.1) | [Sandcastle](https://github.com/mattpocock/sandcastle) | Library | [2026-12-28 · 0.21.0](https://registry.npmjs.org/@ai-hero%2fsandcastle/0.21.0) | [MIT](https://github.com/mattpocock/sandcastle/blob/main/LICENSE) |
| [2026-04-05](https://github.com/open-multi-agent/open-multi-agent/releases/tag/v1.0.0) | [Open Multi-Agent](https://github.com/open-multi-agent/open-multi-agent) | Library | [2026-12-20 · v1.28.1](https://github.com/open-multi-agent/open-multi-agent/releases/tag/v1.28.1) | [MIT](https://github.com/open-multi-agent/open-multi-agent/blob/main/LICENSE) |
| [2026-04-08](https://github.com/jonwiggins/optio/releases/tag/v0.1.0) | [Optio](https://github.com/jonwiggins/optio) | Coding tool | [2026-12-20 · v0.30.0](https://github.com/jonwiggins/optio/releases/tag/v0.30.0) | [MIT](https://github.com/jonwiggins/optio/blob/main/LICENSE) |
| [2026-04-19](https://github.com/mvschwarz/openrig/releases/tag/v0.1.12) | [OpenRig](https://github.com/mvschwarz/openrig) | Coding tool | [2026-12-29 · v0.8.6](https://github.com/mvschwarz/openrig/releases/tag/v0.8.6) | [Apache-2.0](https://github.com/mvschwarz/openrig/blob/main/LICENSE) |
| [2026-04-27](https://github.com/RecursiveMAS/RecursiveMAS/commit/a21dca6fe11a5423d235abb4377aa693b7c527e7) | [RecursiveMAS](https://github.com/RecursiveMAS/RecursiveMAS) | Research | [2026-06-29 · 38f7da45](https://github.com/RecursiveMAS/RecursiveMAS/commit/38f7da45c1728747979c7a35bf5f66f17e67b1bb) | [MIT](https://github.com/RecursiveMAS/RecursiveMAS/blob/main/LICENSE) |
| [2026-04-27](https://openai.com/index/open-source-codex-orchestration-symphony/) | [Symphony](https://github.com/openai/symphony) | Coding tool | [2026-09-15 · v0.0.3](https://github.com/openai/symphony/releases/tag/v0.0.3) | [Apache-2.0](https://github.com/openai/symphony/blob/main/LICENSE) |
| [2026-05-07](https://github.com/google-research/paper-orchestra/commit/aeaf49551e8612a0ec5c536ccb19bb7aafc7b707) | [PaperOrchestra](https://github.com/google-research/paper-orchestra) | Research | [2026-11-19 · d87fd338](https://github.com/google-research/paper-orchestra/commit/d87fd3381762f369f0e4f339ffc028bb4d9efb95) | [Apache-2.0](https://github.com/google-research/paper-orchestra/blob/main/LICENSE) |
| [2026-05-20](https://github.com/google/ax/releases/tag/v0.1.0) | [Google AX](https://github.com/google/ax) | Infrastructure | [2026-12-07 · v0.4.0](https://github.com/google/ax/releases/tag/v0.4.0) | [Apache-2.0](https://github.com/google/ax/blob/main/LICENSE) |
| [2026-05-26](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%400.2.0) | [Kimi Code CLI](https://github.com/MoonshotAI/kimi-code) | Coding tool | [2026-12-30 · @moonshot-ai/kimi-code@2.12.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.12.0) | [MIT](https://github.com/MoonshotAI/kimi-code/blob/main/LICENSE) |
| [2026-06-09](https://pypi.org/project/omnigent/0.0.1rc1/) | [Omnigent](https://github.com/omnigent-ai/omnigent) | Coding tool | [2026-12-23 · 0.27.0](https://pypi.org/project/omnigent/0.27.0/) | [Apache-2.0](https://github.com/omnigent-ai/omnigent/blob/main/LICENSE) |
| [2026-06-30](https://github.com/EverMind-AI/Raven/releases/tag/v0.1.0) | [Raven](https://github.com/EverMind-AI/Raven) | Runtime | [2026-12-30 · v0.2.11](https://github.com/EverMind-AI/Raven/releases/tag/v0.2.11) | [Apache-2.0](https://github.com/EverMind-AI/Raven/blob/main/LICENSE) |
| [2026-07-02](https://github.com/loopx-project/loopx/releases/tag/v0.1.3) | [LoopX](https://github.com/loopx-project/loopx) | Runtime | [2026-12-30 · v2.4.10](https://github.com/loopx-project/loopx/releases/tag/v2.4.10) | [Apache-2.0](https://github.com/loopx-project/loopx/blob/main/LICENSE) |
| [2026-07-27](https://github.com/swarm-agent/swarm/releases/tag/v0.1.1) | [Swarm server](https://github.com/swarm-agent/swarm) | Runtime | [2026-10-27 · v0.1.59](https://github.com/swarm-agent/swarm/releases/tag/v0.1.59) | [Apache-2.0](https://github.com/swarm-agent/swarm/blob/main/LICENSE) |
| [2026-08-04](https://github.com/agentscope-ai/agentscope-go/releases/tag/v2.0.5) | [AgentScope Go](https://github.com/agentscope-ai/agentscope-go) | Library | [2026-12-21 · v2.0.13](https://github.com/agentscope-ai/agentscope-go/releases/tag/v2.0.13) | [Apache-2.0](https://github.com/agentscope-ai/agentscope-go/blob/main/LICENSE) |
| [2026-08-07](https://github.com/Tencent/LoopForge/releases/tag/v0.1.0) | [LoopForge](https://github.com/Tencent/LoopForge) | Coding tool | [2026-12-20 · v0.4.6](https://github.com/Tencent/LoopForge/releases/tag/v0.4.6) | [MIT · third-party exceptions](https://github.com/Tencent/LoopForge/blob/main/LICENSE) |
| [2026-08-13](https://github.com/RISE-X-Lab/OpenCollab/releases/tag/v0.5.0) | [OpenCollab](https://github.com/RISE-X-Lab/OpenCollab) | Library | [2026-10-26 · v0.9.6](https://github.com/RISE-X-Lab/OpenCollab/releases/tag/v0.9.6) | [MulanPSL-2.0](https://github.com/RISE-X-Lab/OpenCollab/blob/main/LICENSE) |
| [2026-09-15](https://github.com/GoogleCloudPlatform/scion/releases/tag/v0.3.0-preview.2) | [Scion](https://github.com/GoogleCloudPlatform/scion) | Coding tool | [2026-12-28 · v0.5.0](https://github.com/GoogleCloudPlatform/scion/releases/tag/v0.5.0) | [Apache-2.0](https://github.com/GoogleCloudPlatform/scion/blob/main/LICENSE) |
| [2026-10-14](https://github.com/huggingface/legion/commit/bbcfc57ab87155301fb8104b5c6768c15fd154c0) | [Legion](https://github.com/huggingface/legion) | Research | [2026-12-18 · 0a195b7c](https://github.com/huggingface/legion/commit/0a195b7c72e176e56b66aad9544192f91da046db) | [No root license verified](https://api.github.com/repos/huggingface/legion/contents) |
| [2026-10-15](https://github.com/SakanaAI/AI-Scientist-v3/commit/2b8aa39285c35aaca3b0e06dd121061ef8a2d854) | [AI Scientist v3](https://github.com/SakanaAI/AI-Scientist-v3) | Research | [2026-12-27 · 28f3aa57](https://github.com/SakanaAI/AI-Scientist-v3/commit/28f3aa5792d28f5b73cd86d856b62aa1550278b8) | [Apache-2.0](https://github.com/SakanaAI/AI-Scientist-v3/blob/main/LICENSE) |
| [2026-12-02](https://github.com/spring-projects-experimental/spring-ai-agent/releases/tag/v0.8.0) | [Spring AI Agent](https://github.com/spring-projects-experimental/spring-ai-agent) | Library | [2026-12-17 · v0.8.1](https://github.com/spring-projects-experimental/spring-ai-agent/releases/tag/v0.8.1) | [Apache-2.0](https://github.com/spring-projects-experimental/spring-ai-agent/blob/main/LICENSE.txt) |
| [2026-12-10](https://github.com/future-agi/omega/releases/tag/v1.0.0) | [Omega](https://github.com/future-agi/omega) | Library | [2026-12-31 · v1.17.3](https://github.com/future-agi/omega/releases/tag/v1.17.3) | [Apache-2.0](https://github.com/future-agi/omega/blob/main/LICENSE) |
| [2026-12-10](https://github.com/huggingface/pi-swarm/commit/343d46aa732cfa7787d7936aa6924863af5a3df3) | [Pi Swarm](https://github.com/huggingface/pi-swarm) | Coding tool | [2026-12-18 · 1159f9b5](https://github.com/huggingface/pi-swarm/commit/1159f9b546a7af901d20787f75e3ccb56f9a7dbe) | [Apache-2.0](https://github.com/huggingface/pi-swarm/blob/main/LICENSE) |
| [2026-12-14](https://github.com/huggingface/smol-swarm/commit/80b6c6f6bbfae091f0e0c3cfdab02e7f9427c71d) | [SmolSwarm](https://github.com/huggingface/smol-swarm) | Research | [2026-12-17 · 308d2c07](https://github.com/huggingface/smol-swarm/commit/308d2c079055b7daf0040ce5c7741050b9c7d74f) | [Apache-2.0](https://github.com/huggingface/smol-swarm/blob/main/LICENSE) |

### New package names on earlier repositories

| First record | Project · GitHub | Type | 2026 update | License |
|---|---|---|---|---|
| [2026-01-29](https://registry.npmjs.org/openclaw/0.0.1) | [OpenClaw](https://github.com/openclaw/openclaw) | Runtime | [2026-12-30 · 2026.12.24](https://registry.npmjs.org/openclaw/2026.12.24) | [MIT](https://github.com/openclaw/openclaw/blob/main/LICENSE) |
| [2026-02-16](https://registry.npmjs.org/ruflo/3.1.0-alpha.14) | [Ruflo](https://github.com/ruvnet/ruflo) | Coding tool | [2026-12-30 · 3.88.7](https://registry.npmjs.org/ruflo/3.88.7) | [MIT](https://github.com/ruvnet/ruflo/blob/main/LICENSE) |
| [2026-03-07](https://registry.npmjs.org/oh-my-openagent/3.11.0) | [Oh My OpenAgent](https://github.com/code-yeongyu/oh-my-openagent) | Coding tool | [2026-12-31 · 5.1.207](https://registry.npmjs.org/oh-my-openagent/5.1.207) | [Sustainable Use License 1.0](https://github.com/code-yeongyu/oh-my-openagent/blob/dev/LICENSE.md) |
| [2026-09-21](https://pypi.org/project/strands-harness/0.0.0/) | [Strands Harness](https://github.com/strands-agents/harness-sdk) | Library | [2026-12-15 · 0.8.0](https://pypi.org/project/strands-harness/0.8.0/) | [Apache-2.0](https://github.com/strands-agents/harness-sdk/blob/main/LICENSE.APACHE) |

### Established projects updated in 2026

| First record | Project · GitHub | Type | 2026 update | License |
|---|---|---|---|---|
| [2025-09-04](https://github.com/sentient-agi/ROMA/releases/tag/ROMA) | [ROMA](https://github.com/sentient-agi/ROMA) | Research | [2026-01-13 · 5de23ec3](https://github.com/sentient-agi/ROMA/commit/5de23ec3cb119b69d4eb4c7f8300c0cb883553cd) | [Apache-2.0 stated in README](https://github.com/sentient-agi/ROMA#readme) |
| [2025-12-15](https://github.com/joelhooks/swarm-tools/releases/tag/opencode-swarm-plugin%400.23.0) | [Swarm Tools](https://github.com/joelhooks/swarm-tools) | Coding tool | [2026-02-06 · swarm-mail@1.11.2](https://github.com/joelhooks/swarm-tools/releases/tag/swarm-mail%401.11.2) | [MIT stated in README](https://github.com/joelhooks/swarm-tools#readme) |
| [2024-04-07](https://pypi.org/project/qwen-agent/0.0.1/) | [Qwen-Agent](https://github.com/QwenLM/Qwen-Agent) | Library | [2026-02-16 · 0.0.34](https://pypi.org/project/qwen-agent/0.0.34/) | [Apache-2.0](https://github.com/QwenLM/Qwen-Agent/blob/main/LICENSE) |
| [2025-06-17](https://registry.npmjs.org/@smythos%2fsdk/1.0.0) | [SmythOS SRE](https://github.com/SmythOS/sre) | Library | [2026-03-02 · 1.6.0](https://registry.npmjs.org/@smythos%2fsdk/1.6.0) | [MIT](https://github.com/SmythOS/sre/blob/main/LICENSE) |
| [2023-12-05](https://pypi.org/project/gdm-concordia/1.0.0.dev0/) | [Concordia](https://github.com/google-deepmind/concordia) | Research | [2026-03-06 · 2.4.0](https://pypi.org/project/gdm-concordia/2.4.0/) | [Apache-2.0](https://github.com/google-deepmind/concordia/blob/main/LICENSE) |
| [2025-12-22](https://github.com/666ghj/MiroFish/releases/tag/v0.1.0) | [MiroFish](https://github.com/666ghj/MiroFish) | Research | [2026-03-07 · v0.1.2](https://github.com/666ghj/MiroFish/releases/tag/v0.1.2) | [AGPL-3.0](https://github.com/666ghj/MiroFish/blob/main/LICENSE) |
| [2026-01-02](https://github.com/camel-ai/owl/commit/77cb396be3ce14f3a9a82045815a8ed43a1621b1) | [OWL](https://github.com/camel-ai/owl) | Research | [2026-03-18 · 83c5c37e](https://github.com/camel-ai/owl/commit/83c5c37e05bf48632d8c552d36675c3434bc3e3c) | [Apache-2.0 stated in README](https://github.com/camel-ai/owl#readme) |
| [2023-12-09](https://pypi.org/project/camel-ai/0.1.1/) | [CAMEL](https://github.com/camel-ai/camel) | Library | [2026-03-22 · 0.2.90](https://pypi.org/project/camel-ai/0.2.90/) | [Apache-2.0](https://github.com/camel-ai/camel/blob/master/LICENSE) |
| [2023-09-20](https://github.com/OpenBMB/ChatDev/releases/tag/v1.0.0) | [ChatDev 2.0 / DevAll](https://github.com/OpenBMB/ChatDev) | Visual app | [2026-03-23 · v2.2.0](https://github.com/OpenBMB/ChatDev/releases/tag/v2.2.0) | [Apache-2.0](https://github.com/OpenBMB/ChatDev/blob/main/LICENSE) |
| [2024-11-22](https://registry.npmjs.org/@inngest%2fagent-kit/0.0.1) | [Inngest AgentKit](https://github.com/inngest/agent-kit) | Library | [2026-04-29 · 6c9802fd](https://github.com/inngest/agent-kit/commit/6c9802fd79471bd77c0072a2978f45720dc1ca99) | [Apache-2.0](https://github.com/inngest/agent-kit/blob/main/LICENSE.md) |
| [2024-08-24](https://registry.npmjs.org/kaibanjs/0.0.1) | [KaibanJS](https://github.com/kaiban-ai/KaibanJS) | Library | [2026-05-15 · 0.24.2](https://registry.npmjs.org/kaibanjs/0.24.2) | [MIT](https://github.com/kaiban-ai/KaibanJS/blob/main/LICENSE) |
| [2025-12-25](https://github.com/Kocoro-lab/Shannon/releases/tag/v0.1.0) | [Shannon](https://github.com/Kocoro-lab/Shannon) | Runtime | [2026-06-02 · v0.5.1](https://github.com/Kocoro-lab/Shannon/releases/tag/v0.5.1) | [MIT](https://github.com/Kocoro-lab/Shannon/blob/main/LICENSE) |
| [2026-01-22](https://github.com/gastownhall/gastown/releases/tag/v0.5.0) | [Gas Town](https://github.com/gastownhall/gastown) | Coding tool | [2026-06-06 · v1.2.1](https://github.com/gastownhall/gastown/releases/tag/v1.2.1) | [MIT](https://github.com/gastownhall/gastown/blob/main/LICENSE) |
| [2025-09-03](https://pypi.org/project/evoagentx/0.1.0/) | [EvoAgentX](https://github.com/ANative-Lab/EvoAgentX) | Research | [2026-06-28 · 0.1.4](https://pypi.org/project/evoagentx/0.1.4/) | [MIT](https://github.com/ANative-Lab/EvoAgentX/blob/main/LICENSE) |
| [2025-02-22](https://crates.io/api/v1/crates/autoagents/0.1.0) | [AutoAgents](https://github.com/liquidos-ai/AutoAgents) | Library | [2026-07-08 · 0.4.0](https://crates.io/api/v1/crates/autoagents/0.4.0) | [MIT OR Apache-2.0 (crate) · Apache-2.0 (root)](https://github.com/liquidos-ai/AutoAgents/blob/main/APACHE_LICENSE) |
| [2024-01-19](https://pypi.org/project/agency-swarm/0.1.0/) | [Agency Swarm](https://github.com/VRSEN/agency-swarm) | Library | [2026-08-03 · 1.11.0](https://pypi.org/project/agency-swarm/1.11.0/) | [MIT](https://github.com/VRSEN/agency-swarm/blob/main/LICENSE) |
| [2024-04-12](https://pypi.org/project/agentUniverse/0.0.1b1/) | [agentUniverse](https://github.com/agentuniverse-ai/agentUniverse) | Library | [2026-09-14 · 0.0.19.1](https://pypi.org/project/agentUniverse/0.0.19.1/) | [Apache-2.0](https://github.com/agentuniverse-ai/agentUniverse/blob/master/LICENSE) |
| [2024-10-16](https://github.com/2FastLabs/agent-squad/releases/tag/python-0.0.18) | [Agent Squad](https://github.com/2FastLabs/agent-squad) | Library | [2026-09-23 · typescript_1.1.5](https://github.com/2FastLabs/agent-squad/releases/tag/typescript_1.1.5) | [Apache-2.0](https://github.com/2FastLabs/agent-squad/blob/main/LICENSE) |
| [2025-03-03](https://registry.npmjs.org/@langchain%2flanggraph-swarm/0.0.1) | [LangGraph Swarm JS](https://github.com/langchain-ai/langgraphjs) | Library | [2026-09-25 · 1.0.4](https://registry.npmjs.org/@langchain%2flanggraph-swarm/1.0.4) | [MIT](https://github.com/langchain-ai/langgraphjs/blob/main/LICENSE) |
| [2025-12-16](https://github.com/christopherkarani/Swarm/releases/tag/release) | [Swarm for Swift](https://github.com/christopherkarani/Swarm) | Library | [2026-09-26 · 0.6.6](https://github.com/christopherkarani/Swarm/releases/tag/0.6.6) | [MIT](https://github.com/christopherkarani/Swarm/blob/main/LICENSE) |
| [2025-03-20](https://crates.io/api/v1/crates/swarms-rs/0.1.4) | [Swarms RS](https://github.com/The-Swarm-Corporation/swarms-rs) | Library | [2026-09-29 · 0.3.0](https://crates.io/api/v1/crates/swarms-rs/0.3.0) | [Apache-2.0](https://github.com/The-Swarm-Corporation/swarms-rs/blob/main/LICENSE) |
| [2025-04-18](https://pypi.org/project/camel-oasis/0.0.1/) | [OASIS](https://github.com/camel-ai/oasis) | Research | [2026-11-02 · 0.2.6](https://pypi.org/project/camel-oasis/0.2.6/) | [Apache-2.0](https://github.com/camel-ai/oasis/blob/main/LICENSE) |
| [2025-04-18](https://registry.npmjs.org/@voltagent%2fcore/0.1.0) | [VoltAgent](https://github.com/VoltAgent/voltagent) | Library | [2026-11-04 · 2.11.1](https://registry.npmjs.org/@voltagent%2fcore/2.11.1) | [MIT](https://github.com/VoltAgent/voltagent/blob/main/LICENCE) |
| [2026-06-25](https://github.com/bytedance/deer-flow/releases/tag/v2.0.0) | [DeerFlow 2](https://github.com/bytedance/deer-flow) | Runtime | [2026-11-04 · v2.2.0](https://github.com/bytedance/deer-flow/releases/tag/v2.2.0) | [MIT](https://github.com/bytedance/deer-flow/blob/main/LICENSE) |
| [2025-10-04](https://registry.npmjs.org/agentic-flow/1.0.0) | [Agentic Flow](https://github.com/ruvnet/agentic-flow) | Coding tool | [2026-11-11 · 3.5.5](https://registry.npmjs.org/agentic-flow/3.5.5) | [MIT in npm metadata](https://registry.npmjs.org/agentic-flow) |
| [2024-02-02](https://pypi.org/project/llama-index-core/0.9.41/) | [LlamaIndex AgentWorkflow](https://github.com/run-llama/llama_index) | Library | [2026-11-13 · 0.14.26](https://pypi.org/project/llama-index-core/0.14.26/) | [MIT](https://github.com/run-llama/llama_index/blob/main/LICENSE) |
| [2024-12-31](https://pypi.org/project/LightAgent/0.1.0/) | [LightAgent](https://github.com/wanxingai/LightAgent) | Library | [2026-11-15 · 1.0.0](https://pypi.org/project/LightAgent/1.0.0/) | [Apache-2.0](https://github.com/wanxingai/LightAgent/blob/main/LICENSE) |
| [2024-06-19](https://pypi.org/project/lazyllm/0.1.1/) | [LazyLLM](https://github.com/LazyAGI/LazyLLM) | Library | [2026-11-18 · 1.5.2](https://pypi.org/project/lazyllm/1.5.2/) | [Apache-2.0](https://github.com/LazyAGI/LazyLLM/blob/main/LICENSE) |
| [2025-11-06](https://pypi.org/project/agentfield/0.1.0/) | [AgentField](https://github.com/Agent-Field/agentfield) | Library | [2026-11-27 · 0.1.147](https://pypi.org/project/agentfield/0.1.147/) | [Apache-2.0](https://github.com/Agent-Field/agentfield/blob/main/LICENSE) |
| [2024-09-24](https://github.com/alibaba/spring-ai-alibaba/releases/tag/v1.0.0-M2) | [Spring AI Alibaba](https://github.com/alibaba/spring-ai-alibaba) | Library | [2026-11-29 · v2.1.0.1](https://github.com/alibaba/spring-ai-alibaba/releases/tag/v2.1.0.1) | [Apache-2.0](https://github.com/alibaba/spring-ai-alibaba/blob/main/LICENSE) |
| [2023-03-24](https://pypi.org/project/marvin/0.0.0a0/) | [Marvin](https://github.com/PrefectHQ/marvin) | Library | [2026-12-01 · 3.3.2](https://pypi.org/project/marvin/3.3.2/) | [Apache-2.0](https://github.com/PrefectHQ/marvin/blob/main/LICENSE) |
| [2024-05-29](https://crates.io/api/v1/crates/rig-core/0.0.0) | [Rig](https://github.com/0xPlaygrounds/rig) | Library | [2026-12-02 · 0.47.2](https://crates.io/api/v1/crates/rig-core/0.47.2) | [MIT](https://github.com/0xPlaygrounds/rig/blob/main/LICENSE) |
| [2025-02-19](https://pypi.org/project/beeai-framework/0.1.0/) | [BeeAI Framework](https://github.com/i-am-bee/beeai-framework) | Library | [2026-12-04 · 0.1.87](https://pypi.org/project/beeai-framework/0.1.87/) | [Apache-2.0](https://github.com/i-am-bee/beeai-framework/blob/main/LICENSE) |
| [2025-08-07](https://github.com/trpc-group/trpc-agent-go/releases/tag/v0.0.1) | [tRPC-Agent-Go](https://github.com/trpc-group/trpc-agent-go) | Library | [2026-12-04 · v1.13.0](https://github.com/trpc-group/trpc-agent-go/releases/tag/v1.13.0) | [Apache-2.0](https://github.com/trpc-group/trpc-agent-go/blob/main/LICENSE) |
| [2023-04-11](https://pypi.org/project/semantic-kernel/0.2.1.dev0/) | [Semantic Kernel](https://github.com/microsoft/semantic-kernel) | Library | [2026-12-08 · 1.48.0](https://pypi.org/project/semantic-kernel/1.48.0/) | [MIT](https://github.com/microsoft/semantic-kernel/blob/main/LICENSE) |
| [2024-02-26](https://pypi.org/project/agentscope/0.0.1/) | [AgentScope](https://github.com/agentscope-ai/agentscope) | Library | [2026-12-08 · 2.0.13](https://pypi.org/project/agentscope/2.0.13/) | [Apache-2.0](https://github.com/agentscope-ai/agentscope/blob/main/LICENSE) |
| [2024-05-08](https://github.com/genkit-ai/genkit/releases/tag/0.5.0-rc.9) | [Genkit](https://github.com/genkit-ai/genkit) | Library | [2026-12-08 · genkit@1.45.0](https://github.com/genkit-ai/genkit/releases/tag/genkit%401.45.0) | [Apache-2.0](https://github.com/genkit-ai/genkit/blob/main/LICENSE) |
| [2025-05-15](https://pypi.org/project/a2a-sdk/0.2.0a1/) | [A2A Python SDK](https://github.com/a2aproject/a2a-python) | Interop | [2026-12-08 · 1.4.1](https://pypi.org/project/a2a-sdk/1.4.1/) | [Apache-2.0](https://github.com/a2aproject/a2a-python/blob/main/LICENSE) |
| [2023-11-24](https://pypi.org/project/haystack-ai/2.0.0a1/) | [Haystack](https://github.com/deepset-ai/haystack) | Library | [2026-12-10 · 3.6.0](https://pypi.org/project/haystack-ai/3.6.0/) | [Apache-2.0](https://github.com/deepset-ai/haystack/blob/main/LICENSE) |
| [2026-09-01](https://github.com/microsoft/agent-framework-go/releases/tag/v0.1.0) | [Microsoft Agent Framework for Go](https://github.com/microsoft/agent-framework-go) | Library | [2026-12-10 · v0.4.0](https://github.com/microsoft/agent-framework-go/releases/tag/v0.4.0) | [MIT](https://github.com/microsoft/agent-framework-go/blob/main/LICENSE) |
| [2023-06-29](https://pypi.org/project/swarms/0.0.1/) | [Swarms](https://github.com/kyegomez/swarms) | Library | [2026-12-14 · 18.0.1](https://pypi.org/project/swarms/18.0.1/) | [Apache-2.0](https://github.com/kyegomez/swarms/blob/master/LICENSE) |
| [2024-12-13](https://github.com/cloudwego/eino/releases/tag/v0.3.0) | [Eino](https://github.com/cloudwego/eino) | Library | [2026-12-14 · v0.9.24](https://github.com/cloudwego/eino/releases/tag/v0.9.24) | [Apache-2.0](https://github.com/cloudwego/eino/blob/main/LICENSE-APACHE) |
| [2025-01-24](https://github.com/SolaceProducts/solace-agent-mesh/releases/tag/0.0.1) | [Solace Agent Mesh](https://github.com/SolaceProducts/solace-agent-mesh) | Runtime | [2026-12-15 · v2.716.4](https://github.com/SolaceProducts/solace-agent-mesh/releases/tag/v2.716.4) | [BUSL-1.1 · exceptions in NOTICE](https://github.com/SolaceProducts/solace-agent-mesh/blob/main/LICENSE) |
| [2025-03-10](https://pypi.org/project/dapr-agents/0.1.0/) | [Dapr Agents](https://github.com/dapr/dapr-agents) | Library | [2026-12-15 · 1.3.0](https://pypi.org/project/dapr-agents/1.3.0/) | [Apache-2.0](https://github.com/dapr/dapr-agents/blob/main/LICENSE) |
| [2025-07-21](https://pypi.org/project/deepcode-hku/1.0.1/) | [DeepCode](https://github.com/HKUDS/DeepCode) | Coding tool | [2026-12-15 · 2.5.0](https://pypi.org/project/deepcode-hku/2.5.0/) | [MIT](https://github.com/HKUDS/DeepCode/blob/main/LICENSE) |
| [2022-12-02](https://pypi.org/project/uagents/0.1.0/) | [uAgents](https://github.com/fetchai/uAgents) | Library | [2026-12-17 · 0.27.0](https://pypi.org/project/uagents/0.27.0/) | [Apache-2.0](https://github.com/fetchai/uAgents/blob/main/LICENSE) |
| [2024-09-10](https://github.com/aaif-goose/goose/releases/tag/v0.9.0) | [Goose](https://github.com/aaif-goose/goose) | Coding tool | [2026-12-17 · v1.64.0](https://github.com/aaif-goose/goose/releases/tag/v1.64.0) | [Apache-2.0](https://github.com/aaif-goose/goose/blob/main/LICENSE) |
| [2025-03-17](https://pypi.org/project/google-adk/0.0.1/) | [Google ADK](https://github.com/google/adk-python) | Library | [2026-12-17 · v2.17.1](https://github.com/google/adk-python/releases/tag/v2.17.1) | [Apache-2.0](https://github.com/google/adk-python/blob/main/LICENSE) |
| [2025-06-25](https://registry.npmjs.org/@google%2fgemini-cli/0.1.0) | [Gemini CLI](https://github.com/google-gemini/gemini-cli) | Coding tool | [2026-12-17 · 0.74.1](https://registry.npmjs.org/@google%2fgemini-cli/0.74.1) | [Apache-2.0](https://github.com/google-gemini/gemini-cli/blob/main/LICENSE) |
| [2024-10-02](https://registry.npmjs.org/@mastra%2fcore/0.1.0) | [Mastra](https://github.com/mastra-ai/mastra) | Library | [2026-12-18 · 1.91.0](https://registry.npmjs.org/@mastra%2fcore/1.91.0) | [Apache-2.0 outside ee/ · separate EE terms](https://github.com/mastra-ai/mastra/blob/main/LICENSE.md) |
| [2025-06-30](https://github.com/google/adk-java/releases/tag/v0.2.0) | [Google ADK Java](https://github.com/google/adk-java) | Library | [2026-12-18 · v2.0.1](https://github.com/google/adk-java/releases/tag/v2.0.1) | [Apache-2.0](https://github.com/google/adk-java/blob/main/LICENSE) |
| [2025-10-01](https://pypi.org/project/agent-framework/1.0.0b251001/) | [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | Library | [2026-12-18 · 1.29.0](https://pypi.org/project/agent-framework/1.29.0/) | [MIT](https://github.com/microsoft/agent-framework/blob/main/LICENSE) |
| [2025-10-09](https://registry.npmjs.org/@google%2fadk/0.1.0) | [Google ADK JS](https://github.com/google/adk-js) | Library | [2026-12-18 · 2.7.0](https://registry.npmjs.org/@google%2fadk/2.7.0) | [Apache-2.0](https://github.com/google/adk-js/blob/main/LICENSE) |
| [2025-10-14](https://pypi.org/project/openhands-sdk/1.0.0a1/) | [OpenHands Software Agent SDK](https://github.com/OpenHands/software-agent-sdk) | Library | [2026-12-18 · 1.73.1](https://pypi.org/project/openhands-sdk/1.73.1/) | [MIT](https://github.com/OpenHands/software-agent-sdk/blob/main/LICENSE) |
| [2025-11-21](https://github.com/google/adk-go/releases/tag/v0.2.0) | [Google ADK Go](https://github.com/google/adk-go) | Library | [2026-12-18 · v2.11.0](https://github.com/google/adk-go/releases/tag/v2.11.0) | [Apache-2.0](https://github.com/google/adk-go/blob/main/LICENSE) |
| [2026-03-29](https://github.com/agentjido/jido/releases/tag/v2.2.0) | [Jido](https://github.com/agentjido/jido) | Library | [2026-12-19 · v2.4.1](https://github.com/agentjido/jido/releases/tag/v2.4.1) | [Apache-2.0](https://github.com/agentjido/jido/blob/main/LICENSE) |
| [2022-10-25](https://pypi.org/project/langchain/0.0.1/) | [LangChain](https://github.com/langchain-ai/langchain) | Library | [2026-12-21 · 1.7.1](https://pypi.org/project/langchain/1.7.1/) | [MIT](https://github.com/langchain-ai/langchain/blob/master/LICENSE) |
| [2025-04-17](https://pypi.org/project/neuro-san/0.5.15/) | [Neuro SAN](https://github.com/cognizant-ai-lab/neuro-san) | Library | [2026-12-21 · 0.7.32](https://pypi.org/project/neuro-san/0.7.32/) | [Apache-2.0](https://github.com/cognizant-ai-lab/neuro-san/blob/main/LICENSE.txt) |
| [2025-06-03](https://registry.npmjs.org/@openai%2fagents/0.0.1) | [OpenAI Agents SDK JS](https://github.com/openai/openai-agents-js) | Library | [2026-12-21 · 0.25.0](https://registry.npmjs.org/@openai%2fagents/0.25.0) | [MIT](https://github.com/openai/openai-agents-js/blob/main/LICENSE) |
| [2026-02-05](https://github.com/laravel/ai/releases/tag/v0.1.1) | [Laravel AI SDK](https://github.com/laravel/ai) | Library | [2026-12-21 · v1.7.0](https://github.com/laravel/ai/releases/tag/v1.7.0) | [MIT](https://github.com/laravel/ai/blob/1.x/LICENSE.md) |
| [2023-11-14](https://pypi.org/project/livekit-agents/0.0.1/) | [LiveKit Agents](https://github.com/livekit/agents) | Library | [2026-12-22 · 1.9.7](https://pypi.org/project/livekit-agents/1.9.7/) | [Apache-2.0](https://github.com/livekit/agents/blob/main/LICENSE) |
| [2024-01-08](https://pypi.org/project/langgraph/0.0.9/) | [LangGraph](https://github.com/langchain-ai/langgraph) | Library | [2026-12-22 · 1.3.6](https://pypi.org/project/langgraph/1.3.6/) | [MIT](https://github.com/langchain-ai/langgraph/blob/main/LICENSE) |
| [2025-08-12](https://registry.npmjs.org/deepagents/0.0.0) | [Deep Agents JS](https://github.com/langchain-ai/deepagentsjs) | Library | [2026-12-22 · 1.18.0](https://registry.npmjs.org/deepagents/1.18.0) | [MIT](https://github.com/langchain-ai/deepagentsjs/blob/main/LICENSE) |
| [2026-04-07](https://github.com/trpc-group/trpc-agent-python/releases/tag/v1.1.0) | [tRPC-Agent-Python](https://github.com/trpc-group/trpc-agent-python) | Library | [2026-12-22 · v1.2.5](https://github.com/trpc-group/trpc-agent-python/releases/tag/v1.2.5) | [Apache-2.0 · third-party exceptions](https://github.com/trpc-group/trpc-agent-python/blob/main/LICENSE) |
| [2025-04-16](https://registry.npmjs.org/@openai%2fcodex/0.1.4160940) | [Codex](https://github.com/openai/codex) | Coding tool | [2026-12-23 · 0.180.0](https://registry.npmjs.org/@openai%2fcodex/0.180.0) | [Apache-2.0](https://github.com/openai/codex/blob/main/LICENSE) |
| [2025-05-14](https://pypi.org/project/strands-agents/0.0.1/) | [Strands Agents SDK](https://github.com/strands-agents/harness-sdk) | Library | [2026-12-23 · 1.71.0](https://pypi.org/project/strands-agents/1.71.0/) | [Apache-2.0](https://github.com/strands-agents/harness-sdk/blob/main/LICENSE.APACHE) |
| [2025-06-05](https://github.com/JetBrains/koog/releases/tag/0.1.0) | [Koog](https://github.com/JetBrains/koog) | Library | [2026-12-23 · 1.5.0](https://github.com/JetBrains/koog/releases/tag/1.5.0) | [Apache-2.0](https://github.com/JetBrains/koog/blob/develop/LICENSE.txt) |
| [2025-11-30](https://crates.io/api/v1/crates/adk-rust/0.1.0) | [ADK Rust](https://github.com/zavora-ai/adk-rust) | Library | [2026-12-23 · 3.1.0](https://crates.io/api/v1/crates/adk-rust/3.1.0) | [Apache-2.0](https://github.com/zavora-ai/adk-rust/blob/main/LICENSE) |
| [2024-12-27](https://pypi.org/project/smolagents/0.1.0/) | [smolagents](https://github.com/huggingface/smolagents) | Library | [2026-12-24 · 1.26.2](https://pypi.org/project/smolagents/1.26.2/) | [Apache-2.0](https://github.com/huggingface/smolagents/blob/main/LICENSE) |
| [2025-03-11](https://pypi.org/project/openai-agents/0.0.2/) | [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | Library | [2026-12-24 · 0.30.0](https://pypi.org/project/openai-agents/0.30.0/) | [MIT](https://github.com/openai/openai-agents-python/blob/main/LICENSE) |
| [2025-09-27](https://registry.npmjs.org/@anthropic-ai%2fclaude-agent-sdk/0.0.4) | [Claude Agent SDK TypeScript](https://github.com/anthropics/claude-agent-sdk-typescript) | Library | [2026-12-24 · 0.3.358](https://registry.npmjs.org/@anthropic-ai%2fclaude-agent-sdk/0.3.358) | [Anthropic Commercial Terms](https://github.com/anthropics/claude-agent-sdk-typescript#license-and-terms) |
| [2025-09-28](https://pypi.org/project/claude-agent-sdk/0.0.23/) | [Claude Agent SDK Python](https://github.com/anthropics/claude-agent-sdk-python) | Library | [2026-12-24 · 0.2.205](https://pypi.org/project/claude-agent-sdk/0.2.205/) | [MIT for Python wrapper · runtime terms separate](https://github.com/anthropics/claude-agent-sdk-python/blob/main/LICENSE) |
| [2025-12-19](https://github.com/anthropics/claude-code/releases/tag/v2.0.73) | [Claude Code agent teams](https://github.com/anthropics/claude-code) | Coding tool | [2026-12-24 · v2.1.358](https://github.com/anthropics/claude-code/releases/tag/v2.1.358) | [Proprietary · Claude terms](https://code.claude.com/docs/en/legal-and-compliance) |
| [2023-05-15](https://github.com/langgenius/dify/releases/tag/0.2.1) | [Dify](https://github.com/langgenius/dify) | Visual app | [2026-12-25 · 1.21.1](https://github.com/langgenius/dify/releases/tag/1.21.1) | [Apache-2.0](https://github.com/langgenius/dify/blob/main/LICENSE) |
| [2025-11-11](https://github.com/go-kratos/blades/releases/tag/v0.1.0) | [Blades](https://github.com/go-kratos/blades) | Library | [2026-12-25 · v0.10.0](https://github.com/go-kratos/blades/releases/tag/v0.10.0) | [MIT](https://github.com/go-kratos/blades/blob/main/LICENSE) |
| [2023-11-14](https://pypi.org/project/crewai/0.1.0/) | [CrewAI](https://github.com/crewAIInc/crewAI) | Library | [2026-12-27 · 1.15.56](https://pypi.org/project/crewai/1.15.56/) | [MIT](https://github.com/crewAIInc/crewAI/blob/main/LICENSE) |
| [2025-07-29](https://pypi.org/project/deepagents/0.0.1/) | [Deep Agents](https://github.com/langchain-ai/deepagents) | Library | [2026-12-27 · 0.7.58](https://pypi.org/project/deepagents/0.7.58/) | [MIT](https://github.com/langchain-ai/deepagents/blob/main/LICENSE) |
| [2023-07-14](https://pypi.org/project/langroid/0.1.8/) | [Langroid](https://github.com/langroid/langroid) | Library | [2026-12-28 · 0.71.12](https://pypi.org/project/langroid/0.71.12/) | [MIT](https://github.com/langroid/langroid/blob/main/LICENSE) |
| [2024-05-20](https://pypi.org/project/pydantic-ai/0.0.0/) | [Pydantic AI](https://github.com/pydantic/pydantic-ai) | Library | [2026-12-28 · 2.85.0](https://pypi.org/project/pydantic-ai/2.85.0/) | [MIT](https://github.com/pydantic/pydantic-ai/blob/main/LICENSE) |
| [2024-07-01](https://pypi.org/project/agentica/0.0.1/) | [Agentica](https://github.com/shibing624/agentica) | Library | [2026-12-28 · 1.7.1](https://pypi.org/project/agentica/1.7.1/) | [Apache-2.0](https://github.com/shibing624/agentica/blob/main/LICENSE) |
| [2026-01-23](https://github.com/awslabs/cli-agent-orchestrator/releases/tag/v1.0.0) | [CLI Agent Orchestrator](https://github.com/awslabs/cli-agent-orchestrator) | Coding tool | [2026-12-28 · v2.8.0](https://github.com/awslabs/cli-agent-orchestrator/releases/tag/v2.8.0) | [Apache-2.0](https://github.com/awslabs/cli-agent-orchestrator/blob/main/LICENSE) |
| [2026-03-12](https://github.com/NousResearch/hermes-agent/releases/tag/v2026.3.12) | [Hermes Agent](https://github.com/NousResearch/hermes-agent) | Runtime | [2026-12-28 · v1.1.2](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.2) | [MIT](https://github.com/NousResearch/hermes-agent/blob/main/LICENSE) |
| [2018-12-30](https://github.com/SciSharp/BotSharp/releases/tag/v0.3) | [BotSharp](https://github.com/SciSharp/BotSharp) | Library | [2026-12-29 · 2c0cb777](https://github.com/SciSharp/BotSharp/commit/2c0cb777569855577b915183104ce0e56c3ce6d4) | [Apache-2.0](https://github.com/SciSharp/BotSharp/blob/master/LICENSE) |
| [2023-06-15](https://vercel.com/blog/introducing-the-vercel-ai-sdk) | [Vercel AI SDK](https://github.com/vercel/ai) | Library | [2026-12-29 · ai@7.1.23](https://github.com/vercel/ai/releases/tag/ai%407.1.23) | [Apache-2.0](https://github.com/vercel/ai/blob/main/LICENSE) |
| [2025-05-14](https://github.com/anomalyco/opencode/releases/tag/0.0.45) | [OpenCode](https://github.com/anomalyco/opencode) | Coding tool | [2026-12-29 · v2.7.0](https://github.com/anomalyco/opencode/releases/tag/v2.7.0) | [MIT](https://github.com/anomalyco/opencode/blob/dev/LICENSE) |
| [2025-06-26](https://pypi.org/project/ms-agent/0.0.0/) | [MS-Agent](https://github.com/modelscope/ms-agent) | Library | [2026-12-29 · 1.7.1](https://pypi.org/project/ms-agent/1.7.1/) | [Apache-2.0](https://github.com/modelscope/ms-agent/blob/main/LICENSE) |
| [2025-08-25](https://github.com/eigent-ai/eigent/releases/tag/v0.0.54-test) | [Eigent](https://github.com/eigent-ai/eigent) | Visual app | [2026-12-29 · v1.0.14](https://github.com/eigent-ai/eigent/releases/tag/v1.0.14) | [Apache-2.0](https://github.com/eigent-ai/eigent/blob/main/LICENSE) |
| [2025-09-24](https://github.com/agentscope-ai/agentscope-java/releases/tag/v0.1.0) | [AgentScope Java](https://github.com/agentscope-ai/agentscope-java) | Library | [2026-12-29 · v1.0.13](https://github.com/agentscope-ai/agentscope-java/releases/tag/v1.0.13) | [Apache-2.0](https://github.com/agentscope-ai/agentscope-java/blob/main/LICENSE) |
| [2023-06-20](https://github.com/langchain4j/langchain4j/releases/tag/0.1.0) | [LangChain4j Agentic](https://github.com/langchain4j/langchain4j) | Library | [2026-12-30 · 1.26.0](https://github.com/langchain4j/langchain4j/releases/tag/1.26.0) | [Apache-2.0](https://github.com/langchain4j/langchain4j/blob/main/LICENSE) |
| [2024-06-15](https://registry.npmjs.org/@ax-llm%2fax/9.0.0) | [Ax](https://github.com/ax-llm/ax) | Library | [2026-12-30 · 25.6.17](https://registry.npmjs.org/@ax-llm%2fax/25.6.17) | [Apache-2.0](https://github.com/ax-llm/ax/blob/main/LICENSE) |
| [2024-11-13](https://pypi.org/project/ag2/0.3.2b2/) | [AG2](https://github.com/ag2ai/ag2) | Library | [2026-12-30 · 1.4.5](https://pypi.org/project/ag2/1.4.5/) | [Apache-2.0](https://github.com/ag2ai/ag2/blob/main/LICENSE) |
| [2024-12-23](https://pypi.org/project/praisonaiagents/0.0.1/) | [PraisonAI Agents](https://github.com/MervinPraison/PraisonAI) | Library | [2026-12-30 · 1.13.0](https://pypi.org/project/praisonaiagents/1.13.0/) | [MIT](https://github.com/MervinPraison/PraisonAI/blob/main/LICENSE) |
| [2025-03-04](https://github.com/kagent-dev/kagent/releases/tag/v0.0.2) | [kagent](https://github.com/kagent-dev/kagent) | Infrastructure | [2026-12-30 · v0.10.8](https://github.com/kagent-dev/kagent/releases/tag/v0.10.8) | [Apache-2.0](https://github.com/kagent-dev/kagent/blob/main/LICENSE) |
| [2025-05-13](https://github.com/cloudflare/agents/releases/tag/agents%400.0.85) | [Cloudflare Agents SDK](https://github.com/cloudflare/agents) | Library | [2026-12-30 · 0.39.0](https://registry.npmjs.org/agents/0.39.0) | [MIT](https://github.com/cloudflare/agents/blob/main/LICENSE) |
| [2025-10-24](https://registry.npmjs.org/@letta-ai%2fletta-code/0.1.0) | [Letta Code](https://github.com/letta-ai/letta-code) | Coding tool | [2026-12-30 · 0.34.134](https://registry.npmjs.org/@letta-ai%2fletta-code/0.34.134) | [Apache-2.0](https://github.com/letta-ai/letta-code/blob/main/LICENSE) |
| [2026-01-05](https://github.com/AgentWorkforce/relay/releases/tag/v1.2.3) | [Agent Relay](https://github.com/AgentWorkforce/relay) | Interop | [2026-12-30 · v18.27.0](https://github.com/AgentWorkforce/relay/releases/tag/v18.27.0) | [Apache-2.0](https://github.com/AgentWorkforce/relay/blob/main/LICENSE) |
| [2023-02-23](https://github.com/n8n-io/n8n/releases/tag/n8n%400.216.1) | [n8n](https://github.com/n8n-io/n8n) | Visual app | [2026-12-31 · 2.50.23](https://registry.npmjs.org/n8n/2.50.23) | [Sustainable Use License · separate EE terms](https://github.com/n8n-io/n8n/blob/master/LICENSE.md) |
| [2024-12-24](https://pypi.org/project/agno/0.0.1/) | [Agno](https://github.com/agno-agi/agno) | Library | [2026-12-31 · 3.3.7](https://pypi.org/project/agno/3.3.7/) | [Apache-2.0](https://github.com/agno-agi/agno/blob/main/LICENSE) |
| [2026-02-27](https://github.com/desplega-ai/agent-swarm/releases/tag/v0.1.0) | [Agent Swarm](https://github.com/desplega-ai/agent-swarm) | Coding tool | [2026-12-31 · v2.25.4](https://github.com/desplega-ai/agent-swarm/releases/tag/v2.25.4) | [MIT](https://github.com/desplega-ai/agent-swarm/blob/main/LICENSE) |

## What the results establish

The local Python test passed using real SDKs with deterministic responses, without provider calls. Strands handed work from triage to an editor. OpenAI Agents SDK gave the editor final ownership. LangGraph joined two checks that had to overlap. These are control-flow checks only. Run the example with the command below. The first run downloads pinned libraries.

    uv run --python 3.12 try_swarms.py

### When adding agents helped or hurt

In 260 configurations across six benchmarks, the revised scaling study found relative changes ranging from a gain of 80.8% on decomposable financial reasoning to a loss of 70.0% on sequential planning. That range describes different tasks and architectures. It cannot rank the libraries. [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296)

### What a lead researcher can buy

Anthropic’s internal research evaluation reported a 90.2% improvement for an Opus lead with Sonnet workers over a single Opus agent. Its separate observation of roughly 15× token use was relative to typical chat. Those baselines differ, so dividing the figures would be misleading. [Anthropic research system](https://www.anthropic.com/research/multi-agent-research-system)

### An engineering result with a cost

In February 2026 Anthropic reported a Rust C compiler capable of building Linux 6.9 across three architectures. The experiment used 16 parallel agents, nearly 2,000 sessions and about US$20,000 in API usage. The authors discuss compiler limitations and a custom test harness. [Anthropic compiler experiment](https://www.anthropic.com/research/building-c-compiler)

### Throughput is only one outcome

In April 2026 OpenAI reported 500% more landed pull requests on some teams during their first three weeks using Symphony. Team selection, changed workflows and the absence of a randomized comparison limit what this says about quality or productivity elsewhere. [OpenAI Symphony report](https://openai.com/index/open-source-codex-orchestration-symphony/)

### Measure actual collaboration

OpenCollab’s authors saw adherence to the specified team organization vary from 47.2% to 97.2%. The single-agent setup used the fewest tokens across their evaluated suites. Record who actually acted, which messages crossed boundaries and whether anyone resolved disagreements. [OpenCollab paper](https://arxiv.org/abs/2609.38345)

### Results needing model access

RecursiveMAS reports 8.3% average accuracy improvement and 1.2–2.4× faster inference across its chosen comparisons. It uses latent representations and specialized computation. A prompt-only SDK over a hosted model cannot assume these results. [RecursiveMAS paper](https://arxiv.org/abs/2604.25917)

## Hosted options

These are commercial services outside the main repository counts.

### Kimi Agent Swarm

Moonshot AI introduced this hosted mode on 27 January 2026. Its April K2.6 figures included up to 300 subagents and a claimed 4.5× speedup. Choose Swarm in an eligible plan. Model releases and the orchestration service have different access terms. [Documentation](https://www.kimi.com/en/help/agent/agent-swarm) · [Pricing](https://www.kimi.com/en/help/membership/membership-pricing)

### Amazon Bedrock multi-agent collaboration

AWS offers a supervisor with routing or synthesis and up to ten collaborators in the documented setup. Associate collaborator aliases, prepare the supervisor and invoke it. Model and other cloud services are billed by use. [Documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/create-multi-agent-collaboration.html) · [Pricing](https://aws.amazon.com/bedrock/pricing/)

### OpenAI hosted multi-agent execution

The hosted API can delegate to parallel workers with separate contexts. Check supported models, limits and tool billing. Use the client SDK locally if the application must own the worker schedule. [Documentation](https://developers.openai.com/api/docs/guides/agents-api/multi-agent) · [Pricing](https://openai.com/api/pricing/)

### Google managed ADK deployment

Google documents building and deploying ADK agents on its Gemini platform. Deployment, inference and associated services have different billing units. The Apache-licensed ADK can also run locally. [Documentation](https://docs.cloud.google.com/gemini/platform/build/adk) · [Pricing](https://ai.google.dev/gemini-api/docs/pricing)

### LangSmith Deployment

LangChain offers managed deployment and observability for agents. Deploy a graph behind the agent server and track storage, trace retention and deployment usage separately from model charges. [Documentation](https://docs.langchain.com/langsmith/deploy-overview) · [Pricing](https://www.langchain.com/pricing)

### CrewAI platform

CrewAI offers hosted deployment and management for crews and flows. Test the MIT library locally and use the deployment CLI when managed execution is worth the added plan cost. [Documentation](https://docs.crewai.com/en/concepts/cli) · [Pricing](https://www.crewai.com/pricing)

## Migrations and exclusions

**[OpenAI Swarm](https://github.com/openai/swarm)** — The educational MIT repository points to the Agents SDK. Its April 2026 hook-pinning change is housekeeping. Use the successor for a new implementation. [Follow-up](https://github.com/openai/swarm/commit/6af0b4caf37dca4526dfd98e9fbd8ce36e7eeb22)

**[Microsoft AutoGen](https://github.com/microsoft/autogen)** — Archived 20 November 2026. Code was under MIT, documentation under CC BY 4.0. Use Microsoft Agent Framework for the supported Microsoft path or evaluate AG2 separately. [Follow-up](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/)

**[LangGraph Supervisor Python](https://github.com/langchain-ai/langgraph-supervisor-py)** — Archived 20 September 2026. Use a tool-calling supervisor, explicit graph or Deep Agents. [Follow-up](https://docs.langchain.com/oss/python/langchain/multi-agent)

**[LangGraph Swarm Python](https://github.com/langchain-ai/langgraph-swarm-py)** — Archived 14 December 2026. The last Python package release observed was in December 2025. Use handoffs on a maintained core or compare the separate JS package. [Follow-up](https://github.com/langchain-ai/langgraphjs/blob/main/libs/langgraph-swarm/README.md)

**[MetaGPT](https://github.com/FoundationAgents/MetaGPT)** — The January 2026 merge concerned terminal compatibility. The Python package checked remains at 0.8.2 from March 2025. Useful design reference with little evidence of renewed orchestration work. [Follow-up](https://pypi.org/project/metagpt/0.8.2/)

**[AgentScope Runtime](https://github.com/agentscope-ai/agentscope-runtime)** — The repository directs users to AgentScope 2.0, which absorbs the runtime. Counted only the current framework. [Follow-up](https://github.com/agentscope-ai/agentscope)

**[Strands SDK TypeScript repository](https://github.com/strands-agents/sdk-typescript)** — Archived after consolidation. The TypeScript SDK now lives beside Python and Rust in the Strands monorepo. [Follow-up](https://github.com/strands-agents/harness-sdk/tree/main/strands-ts)

**[NeMo Agent Toolkit](https://github.com/NVIDIA/NeMo-Agent-Toolkit)** — NVIDIA marks the repository end of life despite a December 2026 release. Consult the project’s migration guide. [Follow-up](https://github.com/NVIDIA/NeMo-Agent-Toolkit/blob/develop/docs/source/resources/migration-guide.md)

**[Flowise](https://github.com/FlowiseAI/Flowise)** — Archived despite 2026 releases. Review the maintainers’ announcement before building a new visual workflow. [Follow-up](https://github.com/FlowiseAI/Flowise/discussions/6727)

**[Kimi CLI for Python](https://github.com/MoonshotAI/kimi-cli)** — The Python CLI is archived. Kimi Code is the successor and is listed separately from the hosted swarm mode. [Follow-up](https://github.com/MoonshotAI/kimi-code)

**[ControlFlow](https://github.com/prefect-archive/ControlFlow)** — Archived. The last checked package is from 2025. For maintained Python team abstractions compare Marvin or Pydantic AI. [Follow-up](https://github.com/PrefectHQ/marvin)

**[TaskWeaver](https://github.com/microsoft/TaskWeaver)** — Archived. The supported Microsoft workflow direction is Agent Framework. [Follow-up](https://github.com/microsoft/agent-framework)

**[SwarmZero](https://github.com/swarmzero/swarmzero)** — Archived. The newest numbered Python release found was January 2025. [Follow-up](https://pypi.org/project/swarmzero/)

## Method and limitations

### Scope and search

This is a survey of LLM coordination software available by 31 December 2026, UTC snapshot around 10:04. I searched public repositories, package registries, official guides, maintained directories and research papers. The GitHub sweep returned 819 distinct repositories across 21 overlapping, star-ordered searches. Each query covered up to 100 results, required at least 25 stars and a 2026 push, and excluded forks and archives. Direct checks added projects outside those limits. Results have English-language and GitHub selection bias. Private, unindexed and newly published work may be missing.

### What qualifies

A primary record needs a reusable collaboration mechanism or a distinct adjacent implementation plus a dated 2026 distribution, preview or meaningful code change. I excluded archive-only, documentation-only and housekeeping signals from the main catalog. The update can be project-wide. It need not be a change to a swarm feature. Activity does not guarantee continued support. Pure prompt collections, generic single-agent wrappers, most visual front ends, classic swarm optimization, robotics and general distributed computing are outside scope.

### How to read dates

First record is the earliest artifact found for the chosen distribution, including previews and initial uploads. It is generally the first available package version or the oldest retained GitHub release. Where unavailable I use a linked 2026 code record or launch announcement. It can predate or follow the repository, a public launch or the multi-agent feature. GitHub’s creation date is a separate field. A 2026 repository means that repository was created this year. A 2026 package on an earlier repository can reflect a rename.

### Update evidence

Each entry has one dated 2026 update. I favored recent numbered package uploads or versioned releases over previews and commits. Parallel support lines can ship on different days. The selected build is evidence of activity and may differ from the latest build. The CSV adds release counts where available for the named package only. They exclude yanked or deprecated builds and use numeric versions plus optional post releases. Blank means no comparable count. The dates and labels in the guide take precedence over time-relative page badges.

### Authorship and costs

The byline identifies the credited author, organization or project. Contributor handles are selected from GitHub’s contributor history, which can include imported work. They do not establish founders or present employment. A project name stands in where a separate company was unclear. Free code refers only to the license fee. Paid inference, external tools, subscriptions, hosting, storage, sandboxes and support can dominate cost. Product availability varies by region. Verify the exact tagged license, edition and dependency terms for your deployment.

### How the shortlist was chosen

I favored explicit coordination controls, a runnable starting point, usable license evidence, recent updates and a distinct reason to choose the tool. The primary pattern describes one use case, and many projects support more. Language ports are separate when adoption and version checks differ. There are 140 profiles across 139 repositories because Strands SDK and Strands Harness are separate distributions in one repository. Recommendations depend on the task.

### Limits of verification

I checked publisher material and release or commit records, then ran three deterministic local examples. I did not install or benchmark the full catalog. Published benchmark outcomes remain attributed to their authors. Most achievement fields describe shipped functionality, independent of performance claims. Install lines are starting points, sometimes with additional model adapters or services required. The follow-up checks are recommendations. Links to live branches, licenses and prices may change.

[GitHub discovery queries](https://github.com/search?q=%22multi-agent%22+%22framework%22+pushed%3A%3E%3D2026-01-01+archived%3Afalse&type=repositories) · [Multi-agent orchestrators directory](https://github.com/Agent-Analytics/awesome-multi-agent-orchestrators) · [Multi-agent workflows directory](https://github.com/awesome-llms-labs/awesome-multi-agents-workflow) · [Agent swarm directory](https://github.com/EvoMap/awesome-agent-swarm) · [Microsoft 1.0 announcement](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/) · [Google ADK 2.0](https://adk.dev/2.0/adk-python/) · [Strands TypeScript Swarm](https://strandsagents.com/docs/api/typescript/Swarm/)

## Complete profiles

These are grouped by the first record in the checked publication track within each cohort. Pricing covers software terms and service dependencies. Follow-up checks are recommendations.

### 2026-01-09 · [Oh My ClaudeCode](https://github.com/Yeachan-Heo/oh-my-claudecode)

2026 repository · TypeScript, CLI · Coding tool · Coding

Yeachan Heo · contributors · [Contributors @maciekod, @Yeachan-Heo, @pangpang778](https://github.com/Yeachan-Heo/oh-my-claudecode/graphs/contributors) · Package credit Yeachan Heo

[MIT](https://github.com/Yeachan-Heo/oh-my-claudecode/blob/main/LICENSE) · Open source · Free code. Claude runtime or plan access is separate. API tokens are metered. [Terms and pricing](https://www.anthropic.com/pricing)

First record [npm 1.0.0](https://registry.npmjs.org/oh-my-claude-sisyphus/1.0.0) · [Repository created 2026-01-09](https://api.github.com/repos/Yeachan-Heo/oh-my-claudecode) · npm [2026-12-30 · 5.31.1](https://registry.npmjs.org/oh-my-claude-sisyphus/5.31.1)

**Release detail** — Plan reminders and on-request handoffs are enabled by default in the referenced release. [Release notes](https://github.com/Yeachan-Heo/oh-my-claudecode/releases/tag/v5.31.1)

**Claim** — Add coordinated teams and verification routines to Claude Code. **Evidence** — The plugin provides a team command with a configurable worker count as well as setup and status tooling. [Guide or source](https://github.com/Yeachan-Heo/oh-my-claudecode#readme)

**Start** — `npm install -g oh-my-claude-sisyphus` · Install the published oh-my-claude-sisyphus CLI, run omc setup in a test environment and try /team with two executors.

**Follow-up** — Check host version, tool access and the cost of idle or repeated reviews before enabling automatic loops. [Track changes](https://github.com/Yeachan-Heo/oh-my-claudecode/releases)

### 2026-01-14 · [Microsoft Copilot SDK](https://github.com/microsoft/copilot-sdk)

2026 repository · TypeScript, Python, .NET, Go, Rust, Java · Library · Coding

Microsoft · GitHub Copilot · [Contributors @stephentoub, @SteveSandersonMS, @edburns](https://github.com/microsoft/copilot-sdk/graphs/contributors)

[MIT](https://github.com/microsoft/copilot-sdk/blob/main/LICENSE) · Open source · Free code. Copilot subscription and usage limits apply unless using a supported provider key. Provider fees can still apply. [Terms and pricing](https://github.com/features/copilot/plans)

First record [GitHub release v0.1.10](https://github.com/microsoft/copilot-sdk/releases/tag/v0.1.10) · [Repository created 2026-01-14](https://api.github.com/repos/microsoft/copilot-sdk) · GitHub release [2026-12-18 · v2.0.16](https://github.com/microsoft/copilot-sdk/releases/tag/v2.0.16)

**Release detail** — The stable SDK release introduced an experimental method for listing decision models. [Release notes](https://github.com/microsoft/copilot-sdk/releases/tag/v2.0.16)

**Claim** — Call the Copilot runtime programmatically and configure custom subagents. **Evidence** — The SDK documentation covers custom agents and subagent orchestration. The generally available SDK shipped v2.0.16 in December alongside separate preview builds. [Guide or source](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/custom-agents)

**Start** — Use the current SDK repository’s language-specific installation table, attach a custom agent to a session and observe its tool calls.

**Follow-up** — Review the GitHub-to-Microsoft package transition and preview compatibility. Copilot access has separate terms. [Track changes](https://github.com/microsoft/copilot-sdk/releases)

### 2026-01-26 · [OpenCode Swarm](https://github.com/ZaxbyHub/opencode-swarm)

2026 repository · TypeScript, OpenCode plugin · Coding tool · Coding

ZaxbyHub · zaxbysauce and contributors · [Contributors @zaxbysauce, @Abc1114545](https://github.com/ZaxbyHub/opencode-swarm/graphs/contributors)

[MIT](https://github.com/ZaxbyHub/opencode-swarm/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [npm 1.0.0](https://registry.npmjs.org/opencode-swarm/1.0.0) · [Repository created 2026-01-27](https://api.github.com/repos/ZaxbyHub/opencode-swarm) · npm [2026-12-30 · 7.208.9](https://registry.npmjs.org/opencode-swarm/7.208.9)

**Release detail** — A Windows-specific change retries history writes after short file locks. [Release notes](https://github.com/ZaxbyHub/opencode-swarm/releases/tag/v7.208.9)

**Claim** — Guide a coding task through planning, execution and review phases. **Evidence** — The plugin exposes plan inspection, phase status and commands for controlling a run from OpenCode. [Guide or source](https://github.com/ZaxbyHub/opencode-swarm#readme)

**Start** — Install the plugin using its published CLI, then inspect /swarm help and /swarm status in a test project.

**Follow-up** — Pin the plugin and host together. Check generated configuration changes and who can approve writes. [Track changes](https://github.com/ZaxbyHub/opencode-swarm/releases)

### 2026-02-09 · [Squad](https://github.com/github/squad)

2026 repository · TypeScript, CLI · Coding tool · Coding

Brady Gaster and collaborators · GitHub · [Contributors @bradygaster, @tamirdresher, @diberry](https://github.com/github/squad/graphs/contributors)

[MIT](https://github.com/github/squad/blob/dev/LICENSE) · Open source · Free code. Copilot access and usage limits depend on the plan or model configuration. [Terms and pricing](https://github.com/features/copilot/plans)

First record [GitHub release v0.2.0](https://github.com/github/squad/releases/tag/v0.2.0) · [Repository created 2026-02-06](https://api.github.com/repos/github/squad) · GitHub release [2026-11-19 · v2.0.0](https://github.com/github/squad/releases/tag/v2.0.0)

**Release detail** — The CLI gained a Microsoft Agent Framework adapter and automatic creation of a fact-checking role. [Release notes](https://github.com/github/squad/releases/tag/v2.0.0)

**Claim** — Keep specialist roles, decisions and team history in the repository. **Evidence** — The CLI initializes one shared team for multiple supported clients. Markdown files store agent responsibilities and learning history. [Guide or source](https://github.com/github/squad#readme)

**Start** — `npm install -g @bradygaster/squad-cli` · Install @bradygaster/squad-cli and use squad init --client codex or another supported client in a scratch repository.

**Follow-up** — Review persistent team files for unwanted content before committing. Follow github/squad for the main release line. [Track changes](https://github.com/github/squad/releases)

### 2026-02-12 · [TinyAGI](https://github.com/TinyAGI/tinyagi)

2026 repository · TypeScript, CLI · Runtime · Runtime

Jian Liao · TinyAGI · [Contributors @jlia0, @axonstone, @noqcks](https://github.com/TinyAGI/tinyagi/graphs/contributors)

[MIT](https://github.com/TinyAGI/tinyagi/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.0.1](https://github.com/TinyAGI/tinyagi/releases/tag/v0.0.1) · [Repository created 2026-02-09](https://api.github.com/repos/TinyAGI/tinyagi) · GitHub release [2026-03-26 · v0.0.20](https://github.com/TinyAGI/tinyagi/releases/tag/v0.0.20)

**Release detail** — The Office web interface gained administration controls. [Release notes](https://github.com/TinyAGI/tinyagi/releases/tag/v0.0.20)

**Claim** — Connect teams of persistent assistants with isolated workspaces and messaging. **Evidence** — Previously TinyClaw. Its CLI and Docker setup expose agent configuration and team handoffs. [Guide or source](https://github.com/TinyAGI/tinyagi#readme)

**Start** — Use the local TinyAGI setup, list the agents, then create a pair that exchange a single test request.

**Follow-up** — Check whether the March release and current installation instructions still match. Keep external messaging off during evaluation. [Track changes](https://github.com/TinyAGI/tinyagi/releases)

### 2026-02-13 · [Oh My Codex](https://github.com/Yeachan-Heo/oh-my-codex)

2026 repository · TypeScript, CLI · Coding tool · Coding

Yeachan Heo · contributors · [Contributors @Yeachan-Heo, @iqdoctor, @HaD0Yun](https://github.com/Yeachan-Heo/oh-my-codex/graphs/contributors) · Package credit Yeachan Heo

[MIT](https://github.com/Yeachan-Heo/oh-my-codex/blob/main/LICENSE) · Open source · Free code. OpenAI API usage or eligible product access is billed separately. [Terms and pricing](https://openai.com/api/pricing/)

First record [npm 0.1.1](https://registry.npmjs.org/oh-my-codex/0.1.1) · [Repository created 2026-02-02](https://api.github.com/repos/Yeachan-Heo/oh-my-codex) · npm [2026-12-31 · 0.35.0](https://registry.npmjs.org/oh-my-codex/0.35.0)

**Release detail** — A single assistant query can select a different model and effort without replacing the default. [Release notes](https://github.com/Yeachan-Heo/oh-my-codex/releases/tag/v0.35.0)

**Claim** — Maintain a Codex team across terminal sessions with separate worktrees. **Evidence** — The CLI provides a doctor check, a team workflow and project-local state. Its guide describes dedicated worker worktrees by default. [Guide or source](https://github.com/Yeachan-Heo/oh-my-codex#readme)

**Start** — `npm install -g oh-my-codex` · Install oh-my-codex alongside Codex, run omx doctor and try the team workflow on disjoint test files in tmux.

**Follow-up** — Test resuming an interrupted team and review how pending worktrees are retained. This is a third-party add-on. [Track changes](https://github.com/Yeachan-Heo/oh-my-codex/releases)

### 2026-02-14 · [MASFactory](https://github.com/BUPT-GAMMA/MASFactory)

2026 repository · Python · Library · Graph

Yang Liu, Jinxuan Cai, Yishen Li et al. · BUPT-GAMMA · [Contributors @AckerlyLau, @OmniJax, @yuanforever1](https://github.com/BUPT-GAMMA/MASFactory/graphs/contributors)

[Apache-2.0](https://github.com/BUPT-GAMMA/MASFactory/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 1.0.0.post3](https://pypi.org/project/masfactory/1.0.0.post3/) · [Repository created 2026-02-14](https://api.github.com/repos/BUPT-GAMMA/MASFactory) · PyPI [2026-05-19 · 1.0.4](https://pypi.org/project/masfactory/1.0.4/)

**Claim** — Turn a description of cooperating agents into an editable execution graph. **Evidence** — The paper evaluates seven public benchmarks. The repository supplies reusable subgraphs, visual inspection and ChatDev reproduction examples. [Guide or source](https://arxiv.org/abs/2603.06007)

**Start** — `pip install masfactory` · Install masfactory, start from a small ChatDev example and inspect the generated graph before enabling model calls.

**Follow-up** — Compare the generated topology with a hand-authored one and track rejected plans and retries. [Track changes](https://github.com/BUPT-GAMMA/MASFactory/releases)

### 2026-02-23 · [Edict](https://github.com/cft0808/edict)

2026 repository · Python, dashboard · Runtime · Runtime

cft0808 and contributors · [Contributors @cft0808, @luoyanglang, @mvanhorn](https://github.com/cft0808/edict/graphs/contributors)

[MIT](https://github.com/cft0808/edict/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [First 2026 commit 5b46f67](https://github.com/cft0808/edict/commit/5b46f67603eac41db4009a0b67935dd0470b6966) · [Repository created 2026-02-23](https://api.github.com/repos/cft0808/edict) · Commit [2026-04-27 · ae3942bc](https://github.com/cft0808/edict/commit/ae3942bc87bf943daad786b53dfb21ae44780232) · fix: 兼容 Windows 系统的 Python 解释器路径查找

**Claim** — Separate planning, review and execution in an OpenClaw-based hierarchy. **Evidence** — The repository includes a task board and dependency-aware orchestration. The April change fixes Python interpreter discovery on Windows. [Guide or source](https://github.com/cft0808/edict#readme)

**Start** — Start with the Docker Compose demonstration and trace one request through planning and review before connecting live agents.

**Follow-up** — Check operating-system assumptions and remove approval layers that do not catch an observed error. [Track changes](https://github.com/cft0808/edict/commits/main/)

### 2026-02-23 · [SwarmClaw](https://github.com/swarmclawai/swarmclaw)

2026 repository · TypeScript, Node.js · Runtime · Runtime

SwarmClaw community · [Contributors @waydelyle, @borislavnnikolov, @siglimumuni](https://github.com/swarmclawai/swarmclaw/graphs/contributors)

[MIT](https://github.com/swarmclawai/swarmclaw/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.1.0](https://github.com/swarmclawai/swarmclaw/releases/tag/v0.1.0) · [Repository created 2026-02-18](https://api.github.com/repos/swarmclawai/swarmclaw) · GitHub release [2026-06-30 · v1.9.40](https://github.com/swarmclawai/swarmclaw/releases/tag/v1.9.40)

**Release detail** — The GitHub release explicitly says npm publication was pending. Use the tagged source for this particular version. [Release notes](https://github.com/swarmclawai/swarmclaw/releases/tag/v1.9.40)

**Claim** — Run a self-hosted set of long-lived agents with memory and tools. **Evidence** — The runtime combines agent definitions, durable memory, MCP tools and an orchestrator with a local dashboard. [Guide or source](https://github.com/swarmclawai/swarmclaw#readme)

**Start** — Use the supplied Docker Compose setup, configure a local workspace and run two agents against a single task.

**Follow-up** — Inspect crash recovery, model compatibility and whether private memory remains separated across agents. [Track changes](https://github.com/swarmclawai/swarmclaw/releases)

### 2026-03-04 · [Microsoft Conductor](https://github.com/microsoft/conductor)

2026 repository · Python, YAML · Coding tool · Coding

Microsoft · [Contributors @jrob5756, @hertznsk, @pcbeingused33](https://github.com/microsoft/conductor/graphs/contributors)

[MIT](https://github.com/microsoft/conductor/blob/main/LICENSE) · Open source · Free code. External Copilot or Claude access is separate. [Terms and pricing](https://github.com/features/copilot/plans)

First record [GitHub release v0.1.0](https://github.com/microsoft/conductor/releases/tag/v0.1.0) · [Repository created 2026-02-02](https://api.github.com/repos/microsoft/conductor) · GitHub release [2026-12-30 · v0.1.59](https://github.com/microsoft/conductor/releases/tag/v0.1.59)

**Release detail** — Keeping an interrupted agent’s partial result now accounts for completed calls in token and cost totals. [Release notes](https://github.com/microsoft/conductor/releases/tag/v0.1.59)

**Claim** — Version an agent workflow alongside the project it reviews. **Evidence** — A YAML runner supports conditional routing, parallel branches, human input and explicit termination steps for Copilot and Claude. [Guide or source](https://github.com/microsoft/conductor#readme)

**Start** — Install the CLI from the repository with uv tool, define two reviewers and a synthesis step, then run conductor run workflow.yaml.

**Follow-up** — Check exit codes for rejection and timeout paths. This is separate from the general-purpose Conductor workflow engine. [Track changes](https://github.com/microsoft/conductor/releases)

### 2026-03-09 · [Paperclip](https://github.com/paperclipai/paperclip)

2026 repository · TypeScript, Node.js · Runtime · Runtime

Paperclip AI contributors · [Contributors @cryppadotta, @devinfoley, @nickyleach](https://github.com/paperclipai/paperclip/graphs/contributors)

[MIT](https://github.com/paperclipai/paperclip/blob/master/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.3.0](https://github.com/paperclipai/paperclip/releases/tag/v0.3.0) · [Repository created 2026-03-02](https://api.github.com/repos/paperclipai/paperclip) · GitHub release [2026-12-22 · v2026.1221.0](https://github.com/paperclipai/paperclip/releases/tag/v2026.1221.0)

**Release detail** — Paperclip added a limit on attempted runs and an emergency stop with verification. [Release notes](https://github.com/paperclipai/paperclip/releases/tag/v2026.1221.0)

**Claim** — Coordinate persistent agents through an organization chart, tasks and budgets. **Evidence** — A self-hosted server supplies assignments, reporting lines, periodic wakeups and spending controls around existing agents. [Guide or source](https://github.com/paperclipai/paperclip#readme)

**Start** — Use the paperclipai onboarding CLI locally, create one lead and one worker, then assign one issue with a budget.

**Follow-up** — Watch for duplicate work and idle spending. Check whether a simple queue would suffice before adding management roles. [Track changes](https://github.com/paperclipai/paperclip/releases)

### 2026-03-17 · [Gas City](https://github.com/gastownhall/gascity)

2026 repository · Go, CLI · Coding tool · Coding

Gas City, Inc. · gastownhall contributors · [Contributors @julianknutsen, @quad341, @sjarmak](https://github.com/gastownhall/gascity/graphs/contributors)

[MIT](https://github.com/gastownhall/gascity/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [GitHub release v0.13.0-rc2](https://github.com/gastownhall/gascity/releases/tag/v0.13.0-rc2) · [Repository created 2026-02-22](https://api.github.com/repos/gastownhall/gascity) · GitHub release [2026-12-31 · v1.6.1](https://github.com/gastownhall/gascity/releases/tag/v1.6.1)

**Claim** — Make coding-team roles and work graphs reusable across multiple agent CLIs. **Evidence** — A formula splits work into tracked tasks, runs branches in parallel and applies review gates. Packs can reproduce the Gas Town setup. [Guide or source](https://docs.gascity.com)

**Start** — `brew install gascity` · Install gascity, run gc init on a new directory with the gascity or gastown template, then register one disposable repository.

**Follow-up** — Check failure recovery for an interrupted formula and measure the maintenance cost of long-lived worker sessions. [Track changes](https://github.com/gastownhall/gascity/releases)

### 2026-03-18 · [ClawTeam](https://github.com/HKUDS/ClawTeam)

2026 repository · Python, CLI · Coding tool · Coding

University of Hong Kong · HKUDS · [Contributors @tjb-tech, @who96, @xzq-xu](https://github.com/HKUDS/ClawTeam/graphs/contributors) · Package credit HKUDS

[MIT](https://github.com/HKUDS/ClawTeam/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [PyPI 0.1.1](https://pypi.org/project/clawteam/0.1.1/) · [Repository created 2026-03-17](https://api.github.com/repos/HKUDS/ClawTeam) · PyPI [2026-03-23 · 0.2.0](https://pypi.org/project/clawteam/0.2.0/)

**Release detail** — The first stabilization release improved worker startup on both tmux and subprocess backends. [Release notes](https://github.com/HKUDS/ClawTeam/releases/tag/v0.2.0)

**Claim** — Let coding agents create teams, claim work and exchange messages through a CLI. **Evidence** — The project supplies task lists, inboxes, a team board and separate terminals. Its examples include assignment and reporting. [Guide or source](https://github.com/HKUDS/ClawTeam#readme)

**Start** — `pip install clawteam` · Create a disposable repository and a named team. Use clawteam spawn with the team, then inspect clawteam task list and the board.

**Follow-up** — Check orphaned sessions and reconciliation of separate worktrees. Compare the March wheel with the current instructions. [Track changes](https://github.com/HKUDS/ClawTeam/releases)

### 2026-03-19 · [Agent Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator)

2026 repository · TypeScript, desktop and CLI · Coding tool · Coding

Orchestrator Inc. · originally ComposioHQ project · [Contributors @ronishrohan, @illegalcall, @AgentWrapper](https://github.com/OrchestratorInc/agent-orchestrator/graphs/contributors)

[Apache-2.0](https://github.com/OrchestratorInc/agent-orchestrator/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [npm · former name 0.1.0](https://registry.npmjs.org/@composio%2fao/0.1.0) · [Repository created 2026-02-13](https://api.github.com/repos/OrchestratorInc/agent-orchestrator) · GitHub release [2026-12-28 · v0.16.3](https://github.com/OrchestratorInc/agent-orchestrator/releases/tag/v0.16.3)

**Release detail** — Worker creation restored options for interface mode, agent account and review. [Release notes](https://github.com/OrchestratorInc/agent-orchestrator/releases/tag/v0.16.3)

**Claim** — Supervise coding tasks, branches, pull requests and CI from one place. **Evidence** — The desktop app and ao command can start a task, watch its progress and surface review feedback. [Guide or source](https://github.com/OrchestratorInc/agent-orchestrator#readme)

**Start** — Use the current release installer, run ao setup --json and start one narrowly scoped issue with ao task start.

**Follow-up** — The old @composio/ao package does not represent the current distribution. Review automatic actions before enabling integrations. [Track changes](https://github.com/OrchestratorInc/agent-orchestrator/releases)

### 2026-03-26 · [Sandcastle](https://github.com/mattpocock/sandcastle)

2026 repository · TypeScript · Library · Coding

Matt Pocock · AI Hero · [Contributors @mattpocock, @dichioniccolo, @bwcampbell9](https://github.com/mattpocock/sandcastle/graphs/contributors)

[MIT](https://github.com/mattpocock/sandcastle/blob/main/LICENSE) · Open source · Free code. Connected coding providers and remote sandboxes may charge per run.

First record [npm 0.0.1](https://registry.npmjs.org/@ai-hero%2fsandcastle/0.0.1) · [Repository created 2026-03-17](https://api.github.com/repos/mattpocock/sandcastle) · npm [2026-12-28 · 0.21.0](https://registry.npmjs.org/@ai-hero%2fsandcastle/0.21.0)

**Release detail** — When a started session fails on a limit or timeout, the error can carry its session identifier and file path for resumption. [Release notes](https://github.com/mattpocock/sandcastle/releases/tag/v0.21.0)

**Claim** — Run sandboxed coding agents from a TypeScript program. **Evidence** — The TypeScript package exposes sandcastle.run and setup tools for selecting providers and sandboxes. [Guide or source](https://github.com/mattpocock/sandcastle#readme)

**Start** — `npm install @ai-hero/sandcastle` · Install @ai-hero/sandcastle, initialize a disposable project and call sandcastle.run for two independent reviews.

**Follow-up** — Compare sandbox startup, file collection and per-job charges. The caller must decide how to reconcile results. [Track changes](https://github.com/mattpocock/sandcastle/releases)

### 2026-04-05 · [Open Multi-Agent](https://github.com/open-multi-agent/open-multi-agent)

2026 repository · TypeScript · Library · Runtime

Shenzhen YuanASI Technology · Open Multi-Agent contributors · [Contributors @JackChen-me, @pcbeingused33, @ibrahimkzmv](https://github.com/open-multi-agent/open-multi-agent/graphs/contributors)

[MIT](https://github.com/open-multi-agent/open-multi-agent/blob/main/LICENSE) · Open source · Free code. A deterministic local demo is included. Live models and hosted compute cost extra.

First record [GitHub release v1.0.0](https://github.com/open-multi-agent/open-multi-agent/releases/tag/v1.0.0) · [Repository created 2026-03-31](https://api.github.com/repos/open-multi-agent/open-multi-agent) · GitHub release [2026-12-20 · v1.28.1](https://github.com/open-multi-agent/open-multi-agent/releases/tag/v1.28.1)

**Release detail** — The scheduler avoids recalculating task importance during each sort comparison. Team worker scoring also changed. [Release notes](https://github.com/open-multi-agent/open-multi-agent/releases/tag/v1.28.1)

**Claim** — Make multi-agent work inspectable with persisted approvals and run records. **Evidence** — The project provides createTeam, a local deterministic starter and approval records that can be examined offline. [Guide or source](https://github.com/open-multi-agent/open-multi-agent#readme)

**Start** — `npm install @open-multi-agent/core` · Use npm create oma-app in a new directory, select the local demo, then build a team with @open-multi-agent/core.

**Follow-up** — Reject an action, restart the service and check that approval is still required. [Track changes](https://github.com/open-multi-agent/open-multi-agent/releases)

### 2026-04-08 · [Optio](https://github.com/jonwiggins/optio)

2026 repository · Kubernetes, web UI · Coding tool · Coding

Jon Wiggins · Optio · [Contributors @jonwiggins, @AsafMeizner, @barrydobson](https://github.com/jonwiggins/optio/graphs/contributors)

[MIT](https://github.com/jonwiggins/optio/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [GitHub release v0.1.0](https://github.com/jonwiggins/optio/releases/tag/v0.1.0) · [Repository created 2026-03-19](https://api.github.com/repos/jonwiggins/optio) · GitHub release [2026-12-20 · v0.30.0](https://github.com/jonwiggins/optio/releases/tag/v0.30.0)

**Release detail** — Optio added inspection of nested subagent status, usage and saved transcripts. [Release notes](https://github.com/jonwiggins/optio/releases/tag/v0.30.0)

**Claim** — Run a self-hosted process from issue intake through coding and review. **Evidence** — The project includes a local Kubernetes deployment with task tracking, pull request review and CI visibility. [Guide or source](https://github.com/jonwiggins/optio#readme)

**Start** — Inspect scripts/setup-local.sh and use a dedicated test cluster. Connect only a disposable issue queue.

**Follow-up** — Check which roadmap items have shipped and what operator access is needed for the cluster. [Track changes](https://github.com/jonwiggins/optio/releases)

### 2026-04-19 · [OpenRig](https://github.com/mvschwarz/openrig)

2026 repository · TypeScript, CLI · Coding tool · Coding

mvschwarz · OpenRig contributors · [Contributors @mvschwarz, @rudycelekli, @billbenetti](https://github.com/mvschwarz/openrig/graphs/contributors)

[Apache-2.0](https://github.com/mvschwarz/openrig/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [GitHub release v0.1.12](https://github.com/mvschwarz/openrig/releases/tag/v0.1.12) · [Repository created 2026-04-01](https://api.github.com/repos/mvschwarz/openrig) · GitHub release [2026-12-29 · v0.8.6](https://github.com/mvschwarz/openrig/releases/tag/v0.8.6)

**Release detail** — The patch improved delivery reporting for messages to an unresponsive terminal. [Release notes](https://github.com/mvschwarz/openrig/releases/tag/v0.8.6)

**Claim** — Describe a persistent, mixed-provider coding team in YAML. **Evidence** — The CLI creates a starter team, a local Studio interface and a repeatable boot process. [Guide or source](https://github.com/mvschwarz/openrig#readme)

**Start** — `npm install -g @openrig/cli` · Install @openrig/cli, inspect rig setup --dry-run, then use rig up starter in a test workspace.

**Follow-up** — Review hooks and trust settings before use. Confirm restart behavior and where shared state lives. [Track changes](https://github.com/mvschwarz/openrig/releases)

### 2026-04-27 · [RecursiveMAS](https://github.com/RecursiveMAS/RecursiveMAS)

2026 repository · Python, model internals · Research · Research

Jiaru Zou, Rui Pan, Ruizhong Qiu et al. · RecursiveMAS · [Contributors @RecursiveMAS, @xiyuanyang45, @jiaruzouu](https://github.com/RecursiveMAS/RecursiveMAS/graphs/contributors)

[MIT](https://github.com/RecursiveMAS/RecursiveMAS/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [First 2026 commit a21dca6](https://github.com/RecursiveMAS/RecursiveMAS/commit/a21dca6fe11a5423d235abb4377aa693b7c527e7) · [Repository created 2026-04-27](https://api.github.com/repos/RecursiveMAS/RecursiveMAS) · Commit [2026-06-29 · 38f7da45](https://github.com/RecursiveMAS/RecursiveMAS/commit/38f7da45c1728747979c7a35bf5f66f17e67b1bb) · Update Code

**Claim** — Exchange latent states recursively instead of repeatedly generating text between agents. **Evidence** — Across nine benchmarks the authors report an 8.3% average accuracy gain and 1.2–2.4× inference speedup against their chosen baselines. [Guide or source](https://arxiv.org/abs/2604.25917)

**Start** — Use the repository’s inference/run.py with a supported checkpoint and one benchmark. Choose a matching collaboration style.

**Follow-up** — Requires internal model access and compatible trained components. Reproduce on the same hardware and token accounting before extrapolating. [Track changes](https://github.com/RecursiveMAS/RecursiveMAS/commits/main/)

### 2026-04-27 · [Symphony](https://github.com/openai/symphony)

2026 repository · Elixir reference, specification · Coding tool · Coding

OpenAI · [Contributors @frantic-openai, @sharmila-oai, @hintz-openai](https://github.com/openai/symphony/graphs/contributors)

[Apache-2.0](https://github.com/openai/symphony/blob/main/LICENSE) · Open source · Free code. Codex access and a compatible issue tracker may add charges. [Terms and pricing](https://openai.com/api/pricing/)

First record [Announcement Specification](https://openai.com/index/open-source-codex-orchestration-symphony/) · [Repository created 2026-02-26](https://api.github.com/repos/openai/symphony) · GitHub release [2026-09-15 · v0.0.3](https://github.com/openai/symphony/releases/tag/v0.0.3)

**Release detail** — This release adjusted GitLab API authentication and how tracker settings are handled. [Release notes](https://github.com/openai/symphony/releases/tag/v0.0.3)

**Claim** — Convert tracker issues into isolated, supervised coding runs. **Evidence** — The reference implementation polls a work queue, launches workspaces and tracks progress. OpenAI reports 500% more landed pull requests on some teams in the first three weeks, an internal throughput observation. [Guide or source](https://github.com/openai/symphony/blob/main/SPEC.md)

**Start** — Read SPEC.md, then configure the Elixir example with WORKFLOW.md, a test tracker and one issue.

**Follow-up** — Engineering preview for trusted environments. Verify retries, lease cleanup and review gates before connecting a real backlog. [Track changes](https://github.com/openai/symphony/releases)

### 2026-05-07 · [PaperOrchestra](https://github.com/google-research/paper-orchestra)

2026 repository · Python · Research · Research

Yiwen Song, Yale Song, Tomas Pfister, Jinsung Yoon · Google Research · [Contributors @yiwen-song, @obrienciaran, @JoAdo07](https://github.com/google-research/paper-orchestra/graphs/contributors)

[Apache-2.0](https://github.com/google-research/paper-orchestra/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [First 2026 commit aeaf495](https://github.com/google-research/paper-orchestra/commit/aeaf49551e8612a0ec5c536ccb19bb7aafc7b707) · [Repository created 2026-05-01](https://api.github.com/repos/google-research/paper-orchestra) · Commit [2026-11-19 · d87fd338](https://github.com/google-research/paper-orchestra/commit/d87fd3381762f369f0e4f339ffc028bb4d9efb95) · utils: declare the image MIME type from the file extension

**Claim** — Coordinate research-writing specialists around supplied notes and results. **Evidence** — The paper introduces PaperWritingBench with materials from 200 papers and reports human comparisons. The project includes a manuscript CLI. [Guide or source](https://arxiv.org/abs/2604.05018)

**Start** — Install from the checkout and provide a small set of already-verified results through paper_writing_cli.py and raw_materials_dir.

**Follow-up** — Audit citations, figures and every reported number against the inputs. A writing preference does not establish scientific correctness. [Track changes](https://github.com/google-research/paper-orchestra/commits/main/)

### 2026-05-20 · [Google AX](https://github.com/google/ax)

2026 repository · Go, Kubernetes · Infrastructure · Runtime

Google · [Contributors @rakyll, @yongruilin, @joycel-github](https://github.com/google/ax/graphs/contributors)

[Apache-2.0](https://github.com/google/ax/blob/main/LICENSE) · Open source · Free code. Gemini API has free and paid tiers. Cloud deployment may add charges. [Terms and pricing](https://ai.google.dev/gemini-api/docs/pricing)

First record [GitHub release v0.1.0](https://github.com/google/ax/releases/tag/v0.1.0) · [Repository created 2026-03-30](https://api.github.com/repos/google/ax) · GitHub release [2026-12-07 · v0.4.0](https://github.com/google/ax/releases/tag/v0.4.0)

**Claim** — Dispatch many isolated agent tasks with declarative workspaces and models. **Evidence** — The repository provides an alpha task schema with gateway, workspace and task examples on Agent Substrate. It does not demonstrate a coordination speedup. [Guide or source](https://github.com/google/ax#readme)

**Start** — Start with the task.yaml example on a development cluster and bind one workspace to a restricted task.

**Follow-up** — The maintainers warn of breaking changes. Benchmark startup and queue overhead before scaling beyond a few tasks. [Track changes](https://github.com/google/ax/releases)

### 2026-05-26 · [Kimi Code CLI](https://github.com/MoonshotAI/kimi-code)

2026 repository · TypeScript, CLI · Coding tool · Coding

Moonshot AI · [Contributors @RealKai42, @liruifengv, @sailist](https://github.com/MoonshotAI/kimi-code/graphs/contributors)

[MIT](https://github.com/MoonshotAI/kimi-code/blob/main/LICENSE) · Open source · Free code. Kimi model and membership usage depend on the plan. [Terms and pricing](https://www.kimi.com/en/help/membership/membership-pricing)

First record [GitHub release @moonshot-ai/kimi-code@0.2.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%400.2.0) · [Repository created 2026-05-22](https://api.github.com/repos/MoonshotAI/kimi-code) · GitHub release [2026-12-30 · @moonshot-ai/kimi-code@2.12.0](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.12.0)

**Release detail** — Session takeover now uses a cooperative handoff request with confirmation before ending background work. [Release notes](https://github.com/MoonshotAI/kimi-code/releases/tag/%40moonshot-ai/kimi-code%402.12.0)

**Claim** — Dispatch isolated coding, planning and exploration subagents. **Evidence** — The replacement for the archived Python CLI documents built-in coder, explore and plan workers in isolated contexts. [Guide or source](https://github.com/MoonshotAI/kimi-code#readme)

**Start** — `npm install -g @moonshot-ai/kimi-code` · Install @moonshot-ai/kimi-code following the current CLI guide and ask two explore workers to examine separate packages.

**Follow-up** — Distinguish CLI subagents from the separate hosted Kimi Agent Swarm product. Check provider support and quotas. [Track changes](https://github.com/MoonshotAI/kimi-code/releases)

### 2026-06-09 · [Omnigent](https://github.com/omnigent-ai/omnigent)

2026 repository · Python · Coding tool · Coding

Databricks · Omnigent contributors · [Contributors @PattaraS, @serena-ruan, @yaoharry](https://github.com/omnigent-ai/omnigent/graphs/contributors) · Package credit Databricks, Inc.

[Apache-2.0](https://github.com/omnigent-ai/omnigent/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [PyPI 0.0.1rc1](https://pypi.org/project/omnigent/0.0.1rc1/) · [Repository created 2026-06-11](https://api.github.com/repos/omnigent-ai/omnigent) · PyPI [2026-12-23 · 0.27.0](https://pypi.org/project/omnigent/0.27.0/)

**Release detail** — The macOS desktop app added support for agent browser actions through Chrome. [Release notes](https://github.com/omnigent-ai/omnigent/releases/tag/v0.27.0)

**Claim** — Coordinate different coding assistants through one session layer. **Evidence** — The alpha project supports multiple agent CLIs, remote sandboxes and moving an ongoing session between interfaces. [Guide or source](https://github.com/omnigent-ai/omnigent#readme)

**Start** — `uv tool install omnigent` · Install omnigent with uv tool, select two already-configured providers and compare the same read-only request.

**Follow-up** — Test cancellation and reconnection across clients. Inspect which tasks stay local when sandbox options are enabled. [Track changes](https://github.com/omnigent-ai/omnigent/releases)

### 2026-06-30 · [Raven](https://github.com/EverMind-AI/Raven)

2026 repository · Python, TypeScript · Runtime · Runtime

EverMind AI · [Contributors @0xKT, @LivXue, @arelchan](https://github.com/EverMind-AI/Raven/graphs/contributors)

[Apache-2.0](https://github.com/EverMind-AI/Raven/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.1.0](https://github.com/EverMind-AI/Raven/releases/tag/v0.1.0) · [Repository created 2026-05-21](https://api.github.com/repos/EverMind-AI/Raven) · GitHub release [2026-12-30 · v0.2.11](https://github.com/EverMind-AI/Raven/releases/tag/v0.2.11)

**Claim** — Coordinate persistent specialists while inspecting their work over time. **Evidence** — A trajectory view shows each worker’s operations on one timeline. The project publishes a local Docker deployment. [Guide or source](https://github.com/EverMind-AI/Raven#readme)

**Start** — Use the supplied Docker Compose configuration and inspect a single two-worker session in the trajectory view.

**Follow-up** — Check cancellation, retained memory and data export before using the system with private work. [Track changes](https://github.com/EverMind-AI/Raven/releases)

### 2026-07-02 · [LoopX](https://github.com/loopx-project/loopx)

2026 repository · Python, CLI · Runtime · Runtime

LoopX community · [Contributors @huangruiteng, @loopx-agent, @cocolord](https://github.com/loopx-project/loopx/graphs/contributors)

[Apache-2.0](https://github.com/loopx-project/loopx/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.1.3](https://github.com/loopx-project/loopx/releases/tag/v0.1.3) · [Repository created 2026-05-31](https://api.github.com/repos/loopx-project/loopx) · GitHub release [2026-12-30 · v2.4.10](https://github.com/loopx-project/loopx/releases/tag/v2.4.10)

**Release detail** — The release addressed continuity of queued work across restart and handoff. [Release notes](https://github.com/loopx-project/loopx/releases/tag/v2.4.10)

**Claim** — Coordinate long-running tasks across several coding runtimes. **Evidence** — The project documents a local SQLite mode, workflow skills and transfer of unfinished work between agents. [Guide or source](https://github.com/loopx-project/loopx#readme)

**Start** — Install loopx using the repository instructions, select local storage and hand one interrupted task to a second worker.

**Follow-up** — Verify the second worker receives the intended state and does not repeat completed actions. [Track changes](https://github.com/loopx-project/loopx/releases)

### 2026-07-27 · [Swarm server](https://github.com/swarm-agent/swarm)

2026 repository · Go, Linux, API and CLI · Runtime · Runtime

swarm-agent maintainers · [Contributors @swarm-agent](https://github.com/swarm-agent/swarm/graphs/contributors)

[Apache-2.0](https://github.com/swarm-agent/swarm/blob/main/LICENSE) · Open source · Free code. Self-hosted Linux server plus connected inference costs.

First record [GitHub release v0.1.1](https://github.com/swarm-agent/swarm/releases/tag/v0.1.1) · [Repository created 2026-06-08](https://api.github.com/repos/swarm-agent/swarm) · GitHub release [2026-10-27 · v0.1.59](https://github.com/swarm-agent/swarm/releases/tag/v0.1.59)

**Claim** — Control a self-hosted worker fleet using SDK, HTTP or MCP. **Evidence** — A headless Linux runtime exposes sessions and tools to a calling application. The README describes a per-project container option. [Guide or source](https://github.com/swarm-agent/swarm#readme)

**Start** — Use the documented sandbox mode in a disposable environment before creating any worker.

**Follow-up** — An early, small project. Default execution may share the service user’s permissions. Check isolation before adoption. [Track changes](https://github.com/swarm-agent/swarm/releases)

### 2026-08-04 · [AgentScope Go](https://github.com/agentscope-ai/agentscope-go)

2026 repository · Go · Library · Team

AgentScope community · AlanFokCo · [Contributors @AlanFokCo, @iluv7, @thomeal](https://github.com/agentscope-ai/agentscope-go/graphs/contributors)

[Apache-2.0](https://github.com/agentscope-ai/agentscope-go/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v2.0.5](https://github.com/agentscope-ai/agentscope-go/releases/tag/v2.0.5) · [Repository created 2026-03-13](https://api.github.com/repos/agentscope-ai/agentscope-go) · GitHub release [2026-12-21 · v2.0.13](https://github.com/agentscope-ai/agentscope-go/releases/tag/v2.0.13)

**Release detail** — The fork path now preserves original agent checkpoints. Model response classification was also improved. [Release notes](https://github.com/agentscope-ai/agentscope-go/releases/tag/v2.0.13)

**Claim** — Bring AgentScope-style routing and worker pools to Go. **Evidence** — The community Go module ships TeamPipeline and an agent pool example under a v2 module path. [Guide or source](https://github.com/agentscope-ai/agentscope-go/blob/main/docs/team-pipeline.md)

**Start** — `go get github.com/agentscope-ai/agentscope-go/v2` · Use go get github.com/agentscope-ai/agentscope-go/v2 and run the agent_pool example with two workers.

**Follow-up** — Verify module path migration. Check concurrency and event parity with the Python implementation. [Track changes](https://github.com/agentscope-ai/agentscope-go/releases)

### 2026-08-07 · [LoopForge](https://github.com/Tencent/LoopForge)

2026 repository · TypeScript, Docker · Coding tool · Coding

Tencent · [Contributors @Robert0622, @crispinhu27, @newexploreor](https://github.com/Tencent/LoopForge/graphs/contributors)

[MIT · third-party exceptions](https://github.com/Tencent/LoopForge/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [GitHub release v0.1.0](https://github.com/Tencent/LoopForge/releases/tag/v0.1.0) · [Repository created 2026-07-28](https://api.github.com/repos/Tencent/LoopForge) · GitHub release [2026-12-20 · v0.4.6](https://github.com/Tencent/LoopForge/releases/tag/v0.4.6)

**Release detail** — This release improved tracking of native subagent dispatch and surfaced runs waiting for confirmation. [Release notes](https://github.com/Tencent/LoopForge/releases/tag/v0.4.6)

**Claim** — Coordinate coding work from chat through a reviewable delivery loop. **Evidence** — The workspace connects a main bot, isolated workers, a Docker sandbox and approval steps for software changes. [Guide or source](https://github.com/Tencent/LoopForge#readme)

**Start** — Review the local startup script, configure a model, open one test project and request a change that needs review.

**Follow-up** — Test pausing and recovering a worker. Check the bundled third-party component licenses separately. [Track changes](https://github.com/Tencent/LoopForge/releases)

### 2026-08-13 · [OpenCollab](https://github.com/RISE-X-Lab/OpenCollab)

2026 repository · Python · Library · Coding

RISE-X Lab · Yihong Dong, Zhenhua Xu, Kai Gong and contributors · [Contributors @KaiEureka, @huazhx, @MostlyHarmlessxyz](https://github.com/RISE-X-Lab/OpenCollab/graphs/contributors)

[MulanPSL-2.0](https://github.com/RISE-X-Lab/OpenCollab/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [GitHub release v0.5.0](https://github.com/RISE-X-Lab/OpenCollab/releases/tag/v0.5.0) · [Repository created 2026-05-16](https://api.github.com/repos/RISE-X-Lab/OpenCollab) · GitHub release [2026-10-26 · v0.9.6](https://github.com/RISE-X-Lab/OpenCollab/releases/tag/v0.9.6)

**Release detail** — The coding runtime added session-isolation choices, shared request capacity and child workflows managed by a team. [Release notes](https://github.com/RISE-X-Lab/OpenCollab/releases/tag/v0.9.6)

**Claim** — Compare programmable collaboration patterns under a common coding runtime. **Evidence** — The authors report adherence to the assigned collaboration pattern ranging from 47.2% to 97.2%. Their single-agent configuration consumed the fewest tokens across evaluated suites. [Guide or source](https://arxiv.org/abs/2609.38345)

**Start** — Run uv sync --locked in the checkout and compare workflow run duo against a single agent on the same test repository.

**Follow-up** — Measure actual roles and token use alongside tests passed. Adherence is distinct from task success. [Track changes](https://github.com/RISE-X-Lab/OpenCollab/releases)

### 2026-09-15 · [Scion](https://github.com/GoogleCloudPlatform/scion)

2026 repository · Go, containers · Coding tool · Coding

Google Cloud project · [Contributors @ptone, @Ravshan04, @ernani](https://github.com/GoogleCloudPlatform/scion/graphs/contributors)

[Apache-2.0](https://github.com/GoogleCloudPlatform/scion/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [GitHub release v0.3.0-preview.2](https://github.com/GoogleCloudPlatform/scion/releases/tag/v0.3.0-preview.2) · [Repository created 2026-03-10](https://api.github.com/repos/GoogleCloudPlatform/scion) · GitHub release [2026-12-28 · v0.5.0](https://github.com/GoogleCloudPlatform/scion/releases/tag/v0.5.0)

**Release detail** — The release addressed blocked workers that stayed asleep after a background process finished. [Release notes](https://github.com/GoogleCloudPlatform/scion/releases/tag/v0.5.0)

**Claim** — Run different coding assistants in isolated environments under one controller. **Evidence** — The platform supports multiple harness definitions, container-based agents and a hub for distributed operation. [Guide or source](https://github.com/GoogleCloudPlatform/scion#readme)

**Start** — Start a local Scion server, run scion init in a test repository and use scion start to launch a read-only agent.

**Follow-up** — Compare startup time, file mounts and provider access with local worktrees before using remote workers. [Track changes](https://github.com/GoogleCloudPlatform/scion/releases)

### 2026-10-14 · [Legion](https://github.com/huggingface/legion)

2026 repository · Python · Research · Research

Hugging Face · cmpatino, lewtun and contributors · [Contributors @cmpatino, @lewtun](https://github.com/huggingface/legion/graphs/contributors)

[No root license verified](https://api.github.com/repos/huggingface/legion/contents) · Verify grant · Reuse rights unresolved. Live Hugging Face Jobs use paid compute. Local previews differ. [Terms and pricing](https://huggingface.co/docs/hub/jobs-pricing)

First record [First 2026 commit bbcfc57](https://github.com/huggingface/legion/commit/bbcfc57ab87155301fb8104b5c6768c15fd154c0) · [Repository created 2026-10-14](https://api.github.com/repos/huggingface/legion) · Commit [2026-12-18 · 0a195b7c](https://github.com/huggingface/legion/commit/0a195b7c72e176e56b66aad9544192f91da046db) · Allow a local board on sandbox backends through the gateway (#316)

**Claim** — Run controlled trials of coding-agent teams on Harbor tasks. **Evidence** — Separate containers, message boards, shared services and usage reporting support comparison across team sizes. SmolSwarm uses it for data generation. [Guide or source](https://github.com/huggingface/legion#readme)

**Start** — Inspect experiments/mini-swarm/team.yaml and the local backend guide. Resolve reuse rights before deploying or modifying it.

**Follow-up** — The repository warns of rapid changes. No root license was verified, and hosted execution incurs compute charges. [Track changes](https://github.com/huggingface/legion/commits/main/)

### 2026-10-15 · [AI Scientist v3](https://github.com/SakanaAI/AI-Scientist-v3)

2026 repository · Python · Research · Research

Robert Tjarko Lange, Luca Grillotti et al. · Sakana AI · [Contributors @RobertTLange, @KaelLee335, @ukirose](https://github.com/SakanaAI/AI-Scientist-v3/graphs/contributors)

[Apache-2.0](https://github.com/SakanaAI/AI-Scientist-v3/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [First 2026 commit 2b8aa39](https://github.com/SakanaAI/AI-Scientist-v3/commit/2b8aa39285c35aaca3b0e06dd121061ef8a2d854) · [Repository created 2026-10-11](https://api.github.com/repos/SakanaAI/AI-Scientist-v3) · Commit [2026-12-27 · 28f3aa57](https://github.com/SakanaAI/AI-Scientist-v3/commit/28f3aa5792d28f5b73cd86d856b62aa1550278b8) · fix(posthoc): treat partial selection schemas as a mismatch

**Claim** — Coordinate coding agents through experimental design, execution and write-up. **Evidence** — The repository provides a staged research pipeline, examples and a dry-run mode that exposes the execution plan. [Guide or source](https://github.com/SakanaAI/AI-Scientist-v3#readme)

**Start** — Set up the checkout and use agsci run examples/circpack --dry-run to inspect the planned stages.

**Follow-up** — Use fixed datasets and compute ceilings, reproduce results independently and require human review of conclusions. [Track changes](https://github.com/SakanaAI/AI-Scientist-v3/commits/main/)

### 2026-12-02 · [Spring AI Agent](https://github.com/spring-projects-experimental/spring-ai-agent)

2026 repository · Java, Kotlin · Library · Graph

Spring experimental projects · Spring AI team · [Contributors @sdeleuze, @ericbottard, @ilayaperumalg](https://github.com/spring-projects-experimental/spring-ai-agent/graphs/contributors)

[Apache-2.0](https://github.com/spring-projects-experimental/spring-ai-agent/blob/main/LICENSE.txt) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.8.0](https://github.com/spring-projects-experimental/spring-ai-agent/releases/tag/v0.8.0) · [Repository created 2026-10-19](https://api.github.com/repos/spring-projects-experimental/spring-ai-agent) · GitHub release [2026-12-17 · v0.8.1](https://github.com/spring-projects-experimental/spring-ai-agent/releases/tag/v0.8.1)

**Release detail** — The release added A2A server transport support and configuration, including output as an artifact. [Release notes](https://github.com/spring-projects-experimental/spring-ai-agent/releases/tag/v0.8.1)

**Claim** — Implement agent delegation through typed Spring graph nodes. **Evidence** — The experimental project includes integration tests for researcher → reviewer composition and for parallel researchers with a join. [Guide or source](https://docs.spring.io/spring-ai/reference/agents/subagents.html)

**Start** — Use the versioned starter from the repository and reproduce MultiAgentCompositionTests, then ParallelTests.

**Follow-up** — An incubating line distinct from the main Spring AI 2.x artifacts and Spring AI Alibaba. Pin the dependency before adopting. [Track changes](https://github.com/spring-projects-experimental/spring-ai-agent/releases)

### 2026-12-10 · [Omega](https://github.com/future-agi/omega)

2026 repository · TypeScript · Library · Team

Future AGI · [Contributors @nik13, @JayaSurya-27, @NVJKKartik](https://github.com/future-agi/omega/graphs/contributors)

[Apache-2.0](https://github.com/future-agi/omega/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v1.0.0](https://github.com/future-agi/omega/releases/tag/v1.0.0) · [Repository created 2026-12-10](https://api.github.com/repos/future-agi/omega) · GitHub release [2026-12-31 · v1.17.3](https://github.com/future-agi/omega/releases/tag/v1.17.3)

**Release detail** — createAgentTool gained an onError callback so the caller can diagnose a failed delegation. [Release notes](https://github.com/future-agi/omega/releases/tag/v1.17.3)

**Claim** — Run long-lived, goal-driven teams that retain memory between work cycles. **Evidence** — The December release supplies a TypeScript SDK, memory backends and a delegation and budget demonstration. Its demo uses scripted models. [Guide or source](https://docs.futureagi.com/docs/omega/)

**Start** — `npm install @future-agi/omega-core @future-agi/omega-sdk` · Install @future-agi/omega-core and @future-agi/omega-sdk. Reproduce the team demo with strict cost and time limits.

**Follow-up** — Early project. Measure real-model behavior independently, particularly recovery, duplicate work and claimed self-improvement. [Track changes](https://github.com/future-agi/omega/releases)

### 2026-12-10 · [Pi Swarm](https://github.com/huggingface/pi-swarm)

2026 repository · TypeScript, Pi extension · Coding tool · Coding

Hugging Face · Lewis Tunstall and collaborators · [Contributors @lewtun, @cmpatino, @ranjith053](https://github.com/huggingface/pi-swarm/graphs/contributors)

[Apache-2.0](https://github.com/huggingface/pi-swarm/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [First 2026 commit 343d46a](https://github.com/huggingface/pi-swarm/commit/343d46aa732cfa7787d7936aa6924863af5a3df3) · [Repository created 2026-12-10](https://api.github.com/repos/huggingface/pi-swarm) · Commit [2026-12-18 · 1159f9b5](https://github.com/huggingface/pi-swarm/commit/1159f9b546a7af901d20787f75e3ccb56f9a7dbe) · Use a unique named pipe for each swarm board on Windows (#21)

**Claim** — Split a small coding job among a coordinator, workers and a verifier. **Evidence** — A local task board supports handoffs. A December fix bounds waits and another isolates Windows board pipes. [Guide or source](https://github.com/huggingface/pi-swarm#readme)

**Start** — `pi install git:github.com/huggingface/pi-swarm` · Use pi install git:github.com/huggingface/pi-swarm and try /swarm with separate implementation and test assignments.

**Follow-up** — Pin a revision. Verify what happens when the verifier rejects the output and when two boards run together. [Track changes](https://github.com/huggingface/pi-swarm/commits/main/)

### 2026-12-14 · [SmolSwarm](https://github.com/huggingface/smol-swarm)

2026 repository · Python · Research · Research

Loubna Ben Allal, Lewis Tunstall, Edward Beeching et al. · Hugging Face · [Contributors @lewtun, @loubnabnl, @cmpatino](https://github.com/huggingface/smol-swarm/graphs/contributors)

[Apache-2.0](https://github.com/huggingface/smol-swarm/blob/main/LICENSE) · Open source · Free code. Local dry run available. Live training, inference and hosted sandboxes incur charges. [Terms and pricing](https://huggingface.co/docs/hub/jobs-pricing)

First record [First 2026 commit 80b6c6f](https://github.com/huggingface/smol-swarm/commit/80b6c6f6bbfae091f0e0c3cfdab02e7f9427c71d) · [Repository created 2026-12-14](https://api.github.com/repos/huggingface/smol-swarm) · Commit [2026-12-17 · 308d2c07](https://github.com/huggingface/smol-swarm/commit/308d2c079055b7daf0040ce5c7741050b9c7d74f) · Use FineSwarms-Math and follow main for training and evaluation (#8)

**Claim** — Train a model to coordinate from successful swarm traces. **Evidence** — The published 9B recipe uses four agents and two math benchmarks. It includes serial and independent controls, data collection and supervised tuning. [Guide or source](https://github.com/huggingface/smol-swarm#readme)

**Start** — In a Linux checkout run uv sync --locked and make dry-run. Review the team and training YAML before any live run.

**Follow-up** — Live jobs cost money and can publish datasets, traces and checkpoints. Check Legion’s separate licensing before reuse. [Track changes](https://github.com/huggingface/smol-swarm/commits/main/)

### 2026-01-29 · [OpenClaw](https://github.com/openclaw/openclaw)

2026 package · TypeScript, CLI · Runtime · Runtime

Peter Steinberger · OpenClaw Foundation · [Contributors @steipete, @vincentkoc, @obviyus](https://github.com/openclaw/openclaw/graphs/contributors) · Package credit OpenClaw Foundation

[MIT](https://github.com/openclaw/openclaw/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [npm 0.0.1](https://registry.npmjs.org/openclaw/0.0.1) · [Repository created 2025-11-24](https://api.github.com/repos/openclaw/openclaw) · npm [2026-12-30 · 2026.12.24](https://registry.npmjs.org/openclaw/2026.12.24)

**Release detail** — Plugin or skill installation requests now show an installation review card. [Release notes](https://github.com/openclaw/openclaw/releases/tag/v2026.12.24)

**Claim** — Route across isolated agents and delegate work in parallel. **Evidence** — The current repository documents subagents, orchestration commands and a swarm tool alongside channel routing. [Guide or source](https://github.com/openclaw/openclaw/blob/main/docs/tools/subagents.md)

**Start** — Use a local profile with no external channels. Create one read-only child using the subagents guide and inspect completion events.

**Follow-up** — Check which sessions share tools and memory. Bound depth and simultaneous workers before connecting any live accounts. [Track changes](https://github.com/openclaw/openclaw/releases)

### 2026-02-16 · [Ruflo](https://github.com/ruvnet/ruflo)

2026 package · TypeScript, CLI · Coding tool · Coding

ruvnet · Ruflo community · [Contributors @ruvnet, @rudycelekli, @proffesor-for-testing](https://github.com/ruvnet/ruflo/graphs/contributors) · Package credit RuvNet

[MIT](https://github.com/ruvnet/ruflo/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [npm 3.1.0-alpha.14](https://registry.npmjs.org/ruflo/3.1.0-alpha.14) · [Repository created 2025-06-02](https://api.github.com/repos/ruvnet/ruflo) · npm [2026-12-30 · 3.88.7](https://registry.npmjs.org/ruflo/3.88.7)

**Release detail** — The status display fixed an agent count that could report a running worker when none was active. [Release notes](https://github.com/ruvnet/ruflo/releases/tag/v3.88.7)

**Claim** — Coordinate a swarm around a repository and persist shared work context. **Evidence** — Formerly Claude Flow. Its CLI initializes host integrations and supports multi-role swarm sessions and shared memory. [Guide or source](https://github.com/ruvnet/ruflo#readme)

**Start** — `npm install -g ruflo` · In a disposable checkout run npx ruflo init, inspect the generated configuration and start a read-only two-role review.

**Follow-up** — Validate claimed cost and speed gains locally. Check exactly which hooks, services and files initialization creates. [Track changes](https://github.com/ruvnet/ruflo/releases)

### 2026-03-07 · [Oh My OpenAgent](https://github.com/code-yeongyu/oh-my-openagent)

2026 package · TypeScript, CLI · Coding tool · Coding

YeonGyu Kim · code-yeongyu · [Contributors @code-yeongyu, @doribot-ai, @sisyphus-dev-ai](https://github.com/code-yeongyu/oh-my-openagent/graphs/contributors) · Package credit YeonGyu-Kim

[Sustainable Use License 1.0](https://github.com/code-yeongyu/oh-my-openagent/blob/dev/LICENSE.md) · Source available · Free within stated limits. Limited to internal business, personal or noncommercial use under the published grant. [Terms and pricing](https://github.com/code-yeongyu/oh-my-openagent/blob/dev/LICENSE.md)

First record [npm 3.11.0](https://registry.npmjs.org/oh-my-openagent/3.11.0) · [Repository created 2025-12-03](https://api.github.com/repos/code-yeongyu/oh-my-openagent) · npm [2026-12-31 · 5.1.207](https://registry.npmjs.org/oh-my-openagent/5.1.207)

**Claim** — Run specialized agent graphs through an OpenCode extension. **Evidence** — The project formerly called Oh My OpenCode supplies named specialist roles and a graph-oriented execution mode. [Guide or source](https://github.com/code-yeongyu/oh-my-openagent#readme)

**Start** — Follow the release-specific OpenCode setup, choose models per role and start with one small review.

**Follow-up** — The Sustainable Use License limits use and redistribution. Confirm terms before embedding in a customer-facing service. [Track changes](https://github.com/code-yeongyu/oh-my-openagent/releases)

### 2026-09-21 · [Strands Harness](https://github.com/strands-agents/harness-sdk)

2026 package · Python, TypeScript, Rust preview · Library · Team

AWS · Strands maintainers · [Contributors @zastrowm, @pgrayy, @Unshure](https://github.com/strands-agents/harness-sdk/graphs/contributors) · Package credit AWS

[Apache-2.0](https://github.com/strands-agents/harness-sdk/blob/main/LICENSE.APACHE) · Open source · Free code. Provider costs vary. Bedrock is metered when selected. [Terms and pricing](https://aws.amazon.com/bedrock/pricing/)

First record [PyPI 0.0.0](https://pypi.org/project/strands-harness/0.0.0/) · [Repository created 2025-05-14](https://api.github.com/repos/strands-agents/harness-sdk) · PyPI [2026-12-15 · 0.8.0](https://pypi.org/project/strands-harness/0.8.0/)

**Claim** — Start with an assembled agent that can outsource parts of a long task. **Evidence** — The 2026 strands-harness distribution layers subagents and context management onto the lower-level SDK in the same repository. [Guide or source](https://github.com/strands-agents/harness-sdk/blob/main/harness-py/docs/subagent.md)

**Start** — `pip install strands-harness` · Use create_harness from the Python package. Configure one named subagent and give it a small, separate task.

**Follow-up** — Decide whether the built-in policy fits before adopting it. Pin the Python package separately from strands-agents. [Track changes](https://github.com/strands-agents/harness-sdk/releases)

### 2018-12-30 · [BotSharp](https://github.com/SciSharp/BotSharp)

Earlier repository · C# · Library · Team

SciSharp community · [Contributors @Oceania2018, @iceljc, @yileicn](https://github.com/SciSharp/BotSharp/graphs/contributors)

[Apache-2.0](https://github.com/SciSharp/BotSharp/blob/master/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.3](https://github.com/SciSharp/BotSharp/releases/tag/v0.3) · [Repository created 2017-12-17](https://api.github.com/repos/SciSharp/BotSharp) · Commit [2026-12-29 · 2c0cb777](https://github.com/SciSharp/BotSharp/commit/2c0cb777569855577b915183104ce0e56c3ce6d4) · fix(membase): accept a cancellation token when executing a stored procedure

**Claim** — Route conversations between specialist agents in .NET. **Evidence** — The repository describes stateful conversation routing and extensible agent profiles. The update verified here is a source commit. [Guide or source](https://github.com/SciSharp/BotSharp#readme)

**Start** — Start the sample app and configure two profiles with non-overlapping responsibilities and a router.

**Follow-up** — Verify that the NuGet package you select contains the behavior you rely on. Inspect the current branch for recent fixes. [Track changes](https://github.com/SciSharp/BotSharp/commits/master/)

### 2022-10-25 · [LangChain](https://github.com/langchain-ai/langchain)

Earlier repository · Python · Library · Team

Harrison Chase · LangChain · [Contributors @baskaryan, @ccurme, @hwchase17](https://github.com/langchain-ai/langchain/graphs/contributors)

[MIT](https://github.com/langchain-ai/langchain/blob/master/LICENSE) · Open source · Free code. LangSmith hosting and observability have metered plans. [Terms and pricing](https://www.langchain.com/pricing)

First record [PyPI 0.0.1](https://pypi.org/project/langchain/0.0.1/) · [Repository created 2022-10-17](https://api.github.com/repos/langchain-ai/langchain) · PyPI [2026-12-21 · 1.7.1](https://pypi.org/project/langchain/1.7.1/)

**Claim** — Compose specialized agents with a shared provider and tool interface. **Evidence** — Published examples cover agents called as tools, handoffs, routing and a custom graph. The supervisor can retain the final answer. [Guide or source](https://docs.langchain.com/oss/python/langchain/multi-agent)

**Start** — `pip install langchain` · Wrap two create_agent instances as tools. Give only those tools to a supervisor and record every tool call.

**Follow-up** — Use LangGraph underneath when execution order or replay needs to be explicit. Avoid starting with the archived supervisor helper. [Track changes](https://github.com/langchain-ai/langchain/releases)

### 2022-12-02 · [uAgents](https://github.com/fetchai/uAgents)

Earlier repository · Python · Library · Peer

Fetch.ai · Ed FitzGerald, James Riehl and contributors · [Contributors @jrriehl, @Archento, @Alejandro-Morales](https://github.com/fetchai/uAgents/graphs/contributors) · Package credit Ed FitzGerald , James Riehl , Alejandro Morales , Florian Wilde

[Apache-2.0](https://github.com/fetchai/uAgents/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.1.0](https://pypi.org/project/uagents/0.1.0/) · [Repository created 2022-09-28](https://api.github.com/repos/fetchai/uAgents) · PyPI [2026-12-17 · 0.27.0](https://pypi.org/project/uagents/0.27.0/)

**Claim** — Exchange typed messages between separately addressed agents. **Evidence** — Agents expose message handlers and protocols. A Bureau can run more than one agent in a process. [Guide or source](https://github.com/fetchai/uAgents#readme)

**Start** — `pip install uagents` · Define a message model and two on_message handlers, then run the pair locally in a Bureau.

**Follow-up** — Test an unreachable address before using a hosted registry. Language-model reasoning must be provided separately. [Track changes](https://github.com/fetchai/uAgents/releases)

### 2023-02-23 · [n8n](https://github.com/n8n-io/n8n)

Earlier repository · TypeScript, web UI · Visual app · Visual

Jan Oberhauser · n8n · [Contributors @janober, @ivov, @netroy](https://github.com/n8n-io/n8n/graphs/contributors) · Package credit Jan Oberhauser

[Sustainable Use License · separate EE terms](https://github.com/n8n-io/n8n/blob/master/LICENSE.md) · Source available · Free within stated limits. Cloud and enterprise plans are paid. Free use has scope limits. [Terms and pricing](https://n8n.io/pricing/)

First record [GitHub release n8n@0.216.1](https://github.com/n8n-io/n8n/releases/tag/n8n%400.216.1) · [Repository created 2019-06-22](https://api.github.com/repos/n8n-io/n8n) · npm [2026-12-31 · 2.50.23](https://registry.npmjs.org/n8n/2.50.23)

**Claim** — Let a workflow’s lead AI agent call other agents as tools. **Evidence** — The AI Agent Tool node gives a parent agent a specialist role, description and tools within a visual automation. [Guide or source](https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.toolaiagent/)

**Start** — In a test workflow connect two AI Agent Tool nodes to a parent AI Agent and inspect the per-node execution data.

**Follow-up** — Check the Sustainable Use restrictions before offering the workflow as a customer service. Enterprise files have separate terms. [Track changes](https://github.com/n8n-io/n8n/releases)

### 2023-03-24 · [Marvin](https://github.com/PrefectHQ/marvin)

Earlier repository · Python · Library · Team

Jeremiah Lowin · Prefect ecosystem · [Contributors @jlowin, @zzstoatzz, @aaazzam](https://github.com/PrefectHQ/marvin/graphs/contributors)

[Apache-2.0](https://github.com/PrefectHQ/marvin/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.0.0a0](https://pypi.org/project/marvin/0.0.0a0/) · [Repository created 2023-03-10](https://api.github.com/repos/PrefectHQ/marvin) · PyPI [2026-12-01 · 3.3.2](https://pypi.org/project/marvin/3.3.2/)

**Claim** — Treat a team as a task participant inside Python code. **Evidence** — The project ships a hello_team example and supports multiple ways to choose which member acts next. [Guide or source](https://github.com/PrefectHQ/marvin/blob/main/examples/hello_team.py)

**Start** — `pip install marvin` · Create two agents, group them in a team and run a compact typed task from the example.

**Follow-up** — Test the strategy when the first member returns an incomplete answer. [Track changes](https://github.com/PrefectHQ/marvin/releases)

### 2023-04-11 · [Semantic Kernel](https://github.com/microsoft/semantic-kernel)

Earlier repository · Python, .NET · Library · Graph

Microsoft · [Contributors @markwallace-microsoft, @moonbox3, @SergeyMenshykh](https://github.com/microsoft/semantic-kernel/graphs/contributors) · Package credit Microsoft

[MIT](https://github.com/microsoft/semantic-kernel/blob/main/LICENSE) · Open source · Free code. Azure-hosted models and tools are billed separately if selected. [Terms and pricing](https://azure.microsoft.com/en-us/pricing/details/ai-foundry/)

First record [PyPI 0.2.1.dev0](https://pypi.org/project/semantic-kernel/0.2.1.dev0/) · [Repository created 2023-02-27](https://api.github.com/repos/microsoft/semantic-kernel) · PyPI [2026-12-08 · 1.48.0](https://pypi.org/project/semantic-kernel/1.48.0/)

**Claim** — Add coordinated agents to existing kernel and plugin applications. **Evidence** — Still received Python releases in 2026. Its samples include handoff and group patterns. Microsoft identifies Agent Framework as the successor. [Guide or source](https://github.com/microsoft/semantic-kernel/blob/main/python/samples/getting_started_with_agents/multi_agent_orchestration/README.md)

**Start** — `pip install semantic-kernel` · Use the existing kernel’s multi-agent orchestration samples and record the expected transcript before migrating.

**Follow-up** — Maintenance choice for existing deployments. Start new Microsoft projects with Agent Framework. [Track changes](https://github.com/microsoft/semantic-kernel/releases)

### 2023-05-15 · [Dify](https://github.com/langgenius/dify)

Earlier repository · Python, web UI · Visual app · Visual

LangGenius · Dify · [Contributors @lyzno1, @hyoban, @asukaminato0721](https://github.com/langgenius/dify/graphs/contributors)

[Apache-2.0](https://github.com/langgenius/dify/blob/main/LICENSE) · Open source · Free code. Self-hosting and managed Dify Cloud have different costs. [Terms and pricing](https://dify.ai/pricing)

First record [GitHub release 0.2.1](https://github.com/langgenius/dify/releases/tag/0.2.1) · [Repository created 2023-04-12](https://api.github.com/repos/langgenius/dify) · GitHub release [2026-12-25 · 1.21.1](https://github.com/langgenius/dify/releases/tag/1.21.1)

**Claim** — Place configured agents inside a repeatable visual workflow. **Evidence** — The current agent-node documentation describes independent invocations of saved agents in separate sandboxes. [Guide or source](https://docs.dify.ai/en/self-host/use-dify/nodes/agent)

**Start** — Use two agent nodes on separate workflow branches, then add an explicit merge and display each intermediate result.

**Follow-up** — Check the exact release and edition. The linked root license is the snapshot used here. Confirm hosted and extension terms separately. [Track changes](https://github.com/langgenius/dify/releases)

### 2023-06-15 · [Vercel AI SDK](https://github.com/vercel/ai)

Earlier repository · TypeScript · Library · Team

Vercel · [Contributors @lgrammel, @gr2m, @aayush-kapoor](https://github.com/vercel/ai/graphs/contributors)

[Apache-2.0](https://github.com/vercel/ai/blob/main/LICENSE) · Open source · Free code. AI Gateway and provider usage have separate pricing. [Terms and pricing](https://vercel.com/docs/ai-gateway/pricing)

First record [Announcement Launch](https://vercel.com/blog/introducing-the-vercel-ai-sdk) · [Repository created 2023-05-23](https://api.github.com/repos/vercel/ai) · GitHub release [2026-12-29 · ai@7.1.23](https://github.com/vercel/ai/releases/tag/ai%407.1.23)

**Claim** — Build a specialist as a tool within a streaming application. **Evidence** — The documented pattern calls a child agent from a tool with independent instructions and returns a summary to the parent. [Guide or source](https://ai-sdk.dev/docs/agents/subagents)

**Start** — `npm install ai@7` · Create a ToolLoopAgent, wrap its generate call in a tool and expose that tool to a lead agent.

**Follow-up** — Check tool-call limits and cancellation. Stream progress separately from the answer to avoid feeding it back. [Track changes](https://github.com/vercel/ai/releases)

### 2023-06-20 · [LangChain4j Agentic](https://github.com/langchain4j/langchain4j)

Earlier repository · Java · Library · Graph

LangChain4j contributors · [Contributors @dliubarskyi, @mariofusco, @jdubois](https://github.com/langchain4j/langchain4j/graphs/contributors)

[Apache-2.0](https://github.com/langchain4j/langchain4j/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release 0.1.0](https://github.com/langchain4j/langchain4j/releases/tag/0.1.0) · [Repository created 2023-06-20](https://api.github.com/repos/langchain4j/langchain4j) · GitHub release [2026-12-30 · 1.26.0](https://github.com/langchain4j/langchain4j/releases/tag/1.26.0)

**Release detail** — The agentic module gained checkpoint history, rollback and branching for shared agent state. [Release notes](https://github.com/langchain4j/langchain4j/releases/tag/1.26.0)

**Claim** — Declare collaborating agents as Java interfaces. **Evidence** — The agentic module supplies a SupervisorAgent annotation and agentic scope for sharing results across invocations. [Guide or source](https://github.com/langchain4j/langchain4j/blob/main/langchain4j-agentic/src/main/java/dev/langchain4j/agentic/declarative/SupervisorAgent.java)

**Start** — Use langchain4j-agentic with a compatible BOM. Define two specialist interfaces and a supervisor returning one typed result.

**Follow-up** — Confirm which modules use beta versions alongside the core release. Inspect shared keys after parallel runs. [Track changes](https://github.com/langchain4j/langchain4j/releases)

### 2023-06-29 · [Swarms](https://github.com/kyegomez/swarms)

Earlier repository · Python · Library · Team

Kye Gomez · Swarms · [Contributors @kyegomez, @Kpeguero16, @elder-plinius](https://github.com/kyegomez/swarms/graphs/contributors) · Package credit Kye Gomez

[Apache-2.0](https://github.com/kyegomez/swarms/blob/master/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.0.1](https://pypi.org/project/swarms/0.0.1/) · [Repository created 2023-05-11](https://api.github.com/repos/kyegomez/swarms) · PyPI [2026-12-14 · 18.0.1](https://pypi.org/project/swarms/18.0.1/)

**Claim** — Try several coordination strategies using the same agent definitions. **Evidence** — SequentialWorkflow, ConcurrentWorkflow and MixtureOfAgents are separately exposed. The latter combines expert answers through synthesis. [Guide or source](https://github.com/kyegomez/swarms/blob/master/examples/multi_agent/README.md)

**Start** — `pip install swarms` · Create two Agents and pass the same pair to SequentialWorkflow and ConcurrentWorkflow. Compare their run results.

**Follow-up** — Use identical inputs and model limits. A concurrency feature alone establishes no quality or speed gain. [Track changes](https://github.com/kyegomez/swarms/releases)

### 2023-07-14 · [Langroid](https://github.com/langroid/langroid)

Earlier repository · Python · Library · Team

Prasad Chalasani · Langroid · [Contributors @pchalasani, @Mohannadcse, @Winoren](https://github.com/langroid/langroid/graphs/contributors) · Package credit Prasad Chalasani

[MIT](https://github.com/langroid/langroid/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.1.8](https://pypi.org/project/langroid/0.1.8/) · [Repository created 2023-04-16](https://api.github.com/repos/langroid/langroid) · PyPI [2026-12-28 · 0.71.12](https://pypi.org/project/langroid/0.71.12/)

**Claim** — Express delegation and debate through tasks exchanging messages. **Evidence** — The repository includes a multi-agent debate with distinct speakers and an evaluator. [Guide or source](https://github.com/langroid/langroid/blob/main/examples/multi-agent-debate/README.md)

**Start** — `pip install langroid` · Create two ChatAgents, wrap them in Tasks and attach a subtask or use the debate example.

**Follow-up** — Reverse speaker order and hide identities from the judge to check position bias. [Track changes](https://github.com/langroid/langroid/releases)

### 2023-09-20 · [ChatDev 2.0 / DevAll](https://github.com/OpenBMB/ChatDev)

Earlier repository · Python, web UI · Visual app · Visual

Chen Qian, Wei Liu et al. · OpenBMB · [Contributors @NA-Wen, @LaansDole, @zxrys](https://github.com/OpenBMB/ChatDev/graphs/contributors)

[Apache-2.0](https://github.com/OpenBMB/ChatDev/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v1.0.0](https://github.com/OpenBMB/ChatDev/releases/tag/v1.0.0) · [Repository created 2023-08-28](https://api.github.com/repos/OpenBMB/ChatDev) · GitHub release [2026-03-23 · v2.2.0](https://github.com/OpenBMB/ChatDev/releases/tag/v2.2.0)

**Release detail** — The backend added OpenClaw integration for invoking teams within a workflow. [Release notes](https://github.com/OpenBMB/ChatDev/releases/tag/v2.2.0)

**Claim** — Represent multi-role work visually and execute it from code. **Evidence** — The 2.x platform extends the original software-team project. It supplies YAML workflows, a visual editor and a run_workflow SDK entry point. [Guide or source](https://github.com/OpenBMB/ChatDev#readme)

**Start** — Use the checkout’s make dev setup, load a sample workflow, then reproduce the same run through the SDK.

**Follow-up** — Pin the workflow schema and test a fresh installation. Older ChatDev role scripts belong to a different generation. [Track changes](https://github.com/OpenBMB/ChatDev/releases)

### 2023-11-14 · [CrewAI](https://github.com/crewAIInc/crewAI)

Earlier repository · Python · Library · Team

João Moura · CrewAI · [Contributors @joaomdmoura, @greysonlalonde, @lorenzejay](https://github.com/crewAIInc/crewAI/graphs/contributors) · Package credit Joao Moura

[MIT](https://github.com/crewAIInc/crewAI/blob/main/LICENSE) · Open source · Free code. CrewAI’s hosted platform offers commercial plans. [Terms and pricing](https://www.crewai.com/pricing)

First record [PyPI 0.1.0](https://pypi.org/project/crewai/0.1.0/) · [Repository created 2023-10-27](https://api.github.com/repos/crewAIInc/crewAI) · PyPI [2026-12-27 · 1.15.56](https://pypi.org/project/crewai/1.15.56/)

**Release detail** — The release added settings for individual models within the LLM configuration. [Release notes](https://github.com/crewAIInc/crewAI/releases/tag/1.15.56)

**Claim** — Assign roles, concrete deliverables and a process to a team. **Evidence** — The library ships sequential and hierarchical crews plus Flows. The hierarchical process delegates through a manager model or agent. [Guide or source](https://docs.crewai.com/en/concepts/processes)

**Start** — `pip install crewai` · Define one Agent and Task per role. Run Crew.kickoff() sequentially, then add a manager for Process.hierarchical.

**Follow-up** — Compare usage_metrics and task completion. Start with a fixed process when delegation adds no decisions. [Track changes](https://github.com/crewAIInc/crewAI/releases)

### 2023-11-14 · [LiveKit Agents](https://github.com/livekit/agents)

Earlier repository · Python, TypeScript · Library · Peer

LiveKit · [Contributors @theomonnom, @longcw, @davidzhao](https://github.com/livekit/agents/graphs/contributors) · Package credit LiveKit

[Apache-2.0](https://github.com/livekit/agents/blob/main/LICENSE) · Open source · Free code. LiveKit Cloud and inference usage have separate pricing. [Terms and pricing](https://livekit.io/pricing)

First record [PyPI 0.0.1](https://pypi.org/project/livekit-agents/0.0.1/) · [Repository created 2023-10-19](https://api.github.com/repos/livekit/agents) · PyPI [2026-12-22 · 1.9.7](https://pypi.org/project/livekit-agents/1.9.7/)

**Claim** — Transfer an ongoing voice conversation between specialists. **Evidence** — Agent handoffs change the active agent while retaining the realtime session. Related tasks can instead return control. [Guide or source](https://docs.livekit.io/agents/logic/agents-handoffs/)

**Start** — `pip install livekit-agents` · Create an AgentSession, configure a front desk agent and return the specialist from its transfer tool.

**Follow-up** — Measure first-audio latency after a handoff, interruption behavior and context carried across the call. [Track changes](https://github.com/livekit/agents/releases)

### 2023-11-24 · [Haystack](https://github.com/deepset-ai/haystack)

Earlier repository · Python · Library · Team

deepset · [Contributors @anakin87, @sjrl, @julian-risch](https://github.com/deepset-ai/haystack/graphs/contributors) · Package credit deepset.ai

[Apache-2.0](https://github.com/deepset-ai/haystack/blob/main/LICENSE) · Open source · Free code. Optional commercial platform and support. [Terms and pricing](https://www.deepset.ai/pricing)

First record [PyPI 2.0.0a1](https://pypi.org/project/haystack-ai/2.0.0a1/) · [Repository created 2019-11-14](https://api.github.com/repos/deepset-ai/haystack) · PyPI [2026-12-10 · 3.6.0](https://pypi.org/project/haystack-ai/3.6.0/)

**Release detail** — The release introduced an experimental BackupAnswerHook for certain stopped runs. [Release notes](https://github.com/deepset-ai/haystack/releases/tag/v3.6.0)

**Claim** — Connect specialist agents with retrieval and pipeline components. **Evidence** — The multi-agent guide wraps specialist Agent instances as tools for a coordinator and shows separate tool configurations. [Guide or source](https://docs.haystack.deepset.ai/docs/multi-agent-systems)

**Start** — `pip install haystack-ai` · Give each specialist a different retriever and expose them to one coordinator via the documented agent tooling.

**Follow-up** — Measure evidence coverage and duplicate retrieval. Check migration when moving from 2.x to 3.x. [Track changes](https://github.com/deepset-ai/haystack/releases)

### 2023-12-05 · [Concordia](https://github.com/google-deepmind/concordia)

Earlier repository · Python · Research · Research

Alexander Vezhnevets, John Agapiou et al. · Google DeepMind · [Contributors @jzleibo, @vezhnick, @jagapiou](https://github.com/google-deepmind/concordia/graphs/contributors) · Package credit DeepMind

[Apache-2.0](https://github.com/google-deepmind/concordia/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 1.0.0.dev0](https://pypi.org/project/gdm-concordia/1.0.0.dev0/) · [Repository created 2023-11-21](https://api.github.com/repos/google-deepmind/concordia) · PyPI [2026-03-06 · 2.4.0](https://pypi.org/project/gdm-concordia/2.4.0/)

**Claim** — Study social behavior through generative agents and an environment controller. **Evidence** — The library represents players and a game master that resolves actions against shared world state. [Guide or source](https://github.com/google-deepmind/concordia#readme)

**Start** — `pip install gdm-concordia` · Install gdm-concordia, run one small scenario and log observations separately for each player.

**Follow-up** — Vary seeds and game-master instructions. Evaluate consistency of world state and hidden information. [Track changes](https://github.com/google-deepmind/concordia/releases)

### 2023-12-09 · [CAMEL](https://github.com/camel-ai/camel)

Earlier repository · Python · Library · Team

CAMEL-AI · Guohao Li and collaborators · [Contributors @Wendong-Fan, @fengju0213, @lightaime](https://github.com/camel-ai/camel/graphs/contributors) · Package credit CAMEL-AI.org

[Apache-2.0](https://github.com/camel-ai/camel/blob/master/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.1.1](https://pypi.org/project/camel-ai/0.1.1/) · [Repository created 2023-03-17](https://api.github.com/repos/camel-ai/camel) · PyPI [2026-03-22 · 0.2.90](https://pypi.org/project/camel-ai/0.2.90/)

**Claim** — Study role play, delegation and coordination among workers. **Evidence** — Workforce supplies coordinated workers and a task channel. The repository includes an end-to-end multi-agent research assistant. [Guide or source](https://github.com/camel-ai/camel/blob/master/examples/usecases/multi_agent_research_assistant/README.md)

**Start** — `pip install camel-ai` · Create a Workforce, add a pair of workers, then process one bounded Task with a verifiable target.

**Follow-up** — Compare role play against a coordinator on the same problem. Check the date of the released wheel versus main. [Track changes](https://github.com/camel-ai/camel/releases)

### 2024-01-08 · [LangGraph](https://github.com/langchain-ai/langgraph)

Earlier repository · Python · Library · Graph

LangChain · [Contributors @hinthornw, @vbarda, @nfcampos](https://github.com/langchain-ai/langgraph/graphs/contributors)

[MIT](https://github.com/langchain-ai/langgraph/blob/main/LICENSE) · Open source · Free code. LangSmith hosting and observability have metered plans. [Terms and pricing](https://www.langchain.com/pricing)

First record [PyPI 0.0.9](https://pypi.org/project/langgraph/0.0.9/) · [Repository created 2023-08-09](https://api.github.com/repos/langchain-ai/langgraph) · PyPI [2026-12-22 · 1.3.6](https://pypi.org/project/langgraph/1.3.6/)

**Release detail** — LangGraph fixed message retention when a thread changes its transcript channel. [Release notes](https://github.com/langchain-ai/langgraph/releases/tag/1.3.6)

**Claim** — Choose precisely what can run at once, which state survives and when a person intervenes. **Evidence** — StateGraph supports branching, reducers, joins, checkpoints and interrupts. The included test forces both workers to arrive before either can complete. [Guide or source](https://docs.langchain.com/oss/python/langchain/multi-agent/router)

**Start** — `pip install langgraph` · Add two nodes from START, merge results through an annotated reducer and join both into a final node. Compile with a checkpointer for recovery.

**Follow-up** — Stop one branch after a write. Resume with the same thread ID and verify the write occurs once. [Track changes](https://github.com/langchain-ai/langgraph/releases)

### 2024-01-19 · [Agency Swarm](https://github.com/VRSEN/agency-swarm)

Earlier repository · Python · Library · Peer

VRSEN AI Solutions · Nick Bobrowski, Arsenii and Artemii Shatokhin · [Contributors @nicko-ai, @VRSEN, @ArtemShatokhin](https://github.com/VRSEN/agency-swarm/graphs/contributors) · Package credit Vrsen AI Solutions

[MIT](https://github.com/VRSEN/agency-swarm/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.1.0](https://pypi.org/project/agency-swarm/0.1.0/) · [Repository created 2023-11-16](https://api.github.com/repos/VRSEN/agency-swarm) · PyPI [2026-08-03 · 1.11.0](https://pypi.org/project/agency-swarm/1.11.0/)

**Release detail** — This release introduced realtime voice calls, per-user MCP authorization and corrections to cost accounting. [Release notes](https://github.com/VRSEN/agency-swarm/releases/tag/v1.11.0)

**Claim** — Make allowed communication paths between roles explicit. **Evidence** — Built on OpenAI Agents SDK. Its send_message tool respects directed communication flows and differs from simply transferring ownership. [Guide or source](https://github.com/VRSEN/agency-swarm/blob/main/examples/multi_agent_workflow.py)

**Start** — `pip install agency-swarm` · Create two Agents and an Agency with one entry point and a single permitted communication flow.

**Follow-up** — Try the forbidden reverse direction. Review the v2 beta migration separately from the 1.x release. [Track changes](https://github.com/VRSEN/agency-swarm/releases)

### 2024-02-02 · [LlamaIndex AgentWorkflow](https://github.com/run-llama/llama_index)

Earlier repository · Python · Library · Peer

Jerry Liu · LlamaIndex · [Contributors @logan-markewich, @jerryjliu, @Disiok](https://github.com/run-llama/llama_index/graphs/contributors) · Package credit Jerry Liu

[MIT](https://github.com/run-llama/llama_index/blob/main/LICENSE) · Open source · Free code. Hosted parsing and retrieval have their own credit schedule. [Terms and pricing](https://www.llamaindex.ai/pricing)

First record [PyPI 0.9.41](https://pypi.org/project/llama-index-core/0.9.41/) · [Repository created 2022-11-02](https://api.github.com/repos/run-llama/llama_index) · PyPI [2026-11-13 · 0.14.26](https://pypi.org/project/llama-index-core/0.14.26/)

**Claim** — Route questions and research between specialists with distinct data tools. **Evidence** — AgentWorkflow can choose a root agent, restrict transfer targets and stream handoff events. [Guide or source](https://developers.llamaindex.ai/python/framework/understanding/agent/multi_agent/)

**Start** — `pip install llama-index-core` · Create two FunctionAgent instances, specify can_handoff_to and run AgentWorkflow with a root_agent. Add a model adapter.

**Follow-up** — Verify citations against retrieved documents and control which data reaches each role. [Track changes](https://github.com/run-llama/llama_index/releases)

### 2024-02-26 · [AgentScope](https://github.com/agentscope-ai/agentscope)

Earlier repository · Python · Library · Team

Alibaba Tongyi Lab · SysML team · [Contributors @qbc2016, @DavdGao, @Kiko0301](https://github.com/agentscope-ai/agentscope/graphs/contributors) · Package credit SysML team of Alibaba Tongyi Lab

[Apache-2.0](https://github.com/agentscope-ai/agentscope/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.0.1](https://pypi.org/project/agentscope/0.0.1/) · [Repository created 2024-01-12](https://api.github.com/repos/agentscope-ai/agentscope) · PyPI [2026-12-08 · 2.0.13](https://pypi.org/project/agentscope/2.0.13/)

**Release detail** — The release added model cards and corrected how a formatter preserves data-block properties. [Release notes](https://github.com/agentscope-ai/agentscope/releases/tag/v2.0.13)

**Claim** — Let a leader form and direct a team at runtime. **Evidence** — The 2.x team pipeline example uses worker creation, team tools and task planning. The project also maintains language-specific ports. [Guide or source](https://github.com/agentscope-ai/agentscope/blob/main/examples/pipeline/team/README.md)

**Start** — `pip install agentscope` · Start with the team pipeline example. Define a leader and limit the tools available to worker roles.

**Follow-up** — Test failure of a worker and confirm whether a blocked task can be reassigned. Check 1.x to 2.x changes. [Track changes](https://github.com/agentscope-ai/agentscope/releases)

### 2024-04-07 · [Qwen-Agent](https://github.com/QwenLM/Qwen-Agent)

Earlier repository · Python · Library · Team

Qwen team · Alibaba · [Contributors @tuhahaha, @JianxinMa, @zhangyingerjelly](https://github.com/QwenLM/Qwen-Agent/graphs/contributors) · Package credit Qwen Team

[Apache-2.0](https://github.com/QwenLM/Qwen-Agent/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.0.1](https://pypi.org/project/qwen-agent/0.0.1/) · [Repository created 2023-09-22](https://api.github.com/repos/QwenLM/Qwen-Agent) · PyPI [2026-02-16 · 0.0.34](https://pypi.org/project/qwen-agent/0.0.34/)

**Claim** — Route requests or coordinate a group chat with Qwen-oriented tools. **Evidence** — Published examples include a specialist router, group conversation and a chess demonstration. [Guide or source](https://github.com/QwenLM/Qwen-Agent/blob/main/examples/multi_agent_router.py)

**Start** — `pip install qwen-agent` · Configure the model endpoint and run examples/multi_agent_router.py with a small intent set.

**Follow-up** — Check tool-calling behavior on your chosen local server and compare routing with a fixed rule. [Track changes](https://github.com/QwenLM/Qwen-Agent/releases)

### 2024-04-12 · [agentUniverse](https://github.com/agentuniverse-ai/agentUniverse)

Earlier repository · Python · Library · Team

Ant Group origins · agentUniverse community · [Contributors @weizjajj, @123123213weqw, @LandJerry](https://github.com/agentuniverse-ai/agentUniverse/graphs/contributors) · Package credit AntGroup

[Apache-2.0](https://github.com/agentuniverse-ai/agentUniverse/blob/master/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.0.1b1](https://pypi.org/project/agentUniverse/0.0.1b1/) · [Repository created 2024-04-23](https://api.github.com/repos/agentuniverse-ai/agentUniverse) · PyPI [2026-09-14 · 0.0.19.1](https://pypi.org/project/agentUniverse/0.0.19.1/)

**Claim** — Encode a team’s responsibilities as an explicit process. **Evidence** — The PEER example separates planning, execution, expression and review. DOE provides a different three-role structure. [Guide or source](https://github.com/agentuniverse-ai/agentUniverse/blob/master/docs/guidebook/en/Get_Start/4.Building_Typical_Multi-Agent_App.md)

**Start** — `pip install agentUniverse` · Install the package and configure the guide’s PEER application with a short non-sensitive question.

**Follow-up** — Test whether the reviewer corrects a known mistake and how many retries the loop permits. [Track changes](https://github.com/agentuniverse-ai/agentUniverse/releases)

### 2024-05-08 · [Genkit](https://github.com/genkit-ai/genkit)

Earlier repository · TypeScript, Go · Library · Team

Google · Genkit community · [Contributors @pavelgj, @yesudeep, @huangjeff5](https://github.com/genkit-ai/genkit/graphs/contributors)

[Apache-2.0](https://github.com/genkit-ai/genkit/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release 0.5.0-rc.9](https://github.com/genkit-ai/genkit/releases/tag/0.5.0-rc.9) · [Repository created 2024-04-29](https://api.github.com/repos/genkit-ai/genkit) · GitHub release [2026-12-08 · genkit@1.45.0](https://github.com/genkit-ai/genkit/releases/tag/genkit%401.45.0)

**Claim** — Build a coordinating agent over domain-specific tools. **Evidence** — The JavaScript repository has a multiagent demo with a catalog specialist. The Go samples have an orchestrator. [Guide or source](https://github.com/genkit-ai/genkit/blob/main/js/testapps/multiagents-demo/README.md)

**Start** — Run the multiagents-demo and route a catalog question, then a question outside its domain.

**Follow-up** — Check the JS and Go release tracks independently. The linked release covers the JavaScript package. [Track changes](https://github.com/genkit-ai/genkit/releases)

### 2024-05-20 · [Pydantic AI](https://github.com/pydantic/pydantic-ai)

Earlier repository · Python · Library · Team

Pydantic team · Samuel Colvin · [Contributors @DouweM, @dsfaccini, @mpfaffenberger](https://github.com/pydantic/pydantic-ai/graphs/contributors)

[MIT](https://github.com/pydantic/pydantic-ai/blob/main/LICENSE) · Open source · Free code. Logfire observability has free and metered plans. [Terms and pricing](https://pydantic.dev/pricing)

First record [PyPI 0.0.0](https://pypi.org/project/pydantic-ai/0.0.0/) · [Repository created 2024-06-21](https://api.github.com/repos/pydantic/pydantic-ai) · PyPI [2026-12-28 · 2.85.0](https://pypi.org/project/pydantic-ai/2.85.0/)

**Release detail** — Subagents loaded during a run can now use task controls when deferred loading is enabled. [Release notes](https://github.com/pydantic/pydantic-ai/releases/tag/v2.85.0)

**Claim** — Delegate with typed inputs, outputs and explicit usage accounting. **Evidence** — The multi-agent guide demonstrates one agent calling another with a common usage record. The harness also provides subagent capabilities. [Guide or source](https://pydantic.dev/docs/ai/guides/multi-agent-applications/)

**Start** — `pip install pydantic-ai` · Define a worker with an output type. Wrap its run call in a parent tool and propagate ctx.usage.

**Follow-up** — Try invalid output and retries. Check that nested calls count toward a single limit. [Track changes](https://github.com/pydantic/pydantic-ai/releases)

### 2024-05-29 · [Rig](https://github.com/0xPlaygrounds/rig)

Earlier repository · Rust · Library · Team

Playgrounds Analytics · Rig contributors · [Contributors @gold-silver-copper, @joshua-mo-143, @cvauclair](https://github.com/0xPlaygrounds/rig/graphs/contributors)

[MIT](https://github.com/0xPlaygrounds/rig/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [Cargo 0.0.0](https://crates.io/api/v1/crates/rig-core/0.0.0) · [Repository created 2024-06-05](https://api.github.com/repos/0xPlaygrounds/rig) · Cargo [2026-12-02 · 0.47.2](https://crates.io/api/v1/crates/rig-core/0.47.2)

**Release detail** — The optional rig-watch plugin can wake an agent on a relevant file change. [Release notes](https://github.com/0xPlaygrounds/rig/releases/tag/v0.47.2)

**Claim** — Turn Rust agent and tool abstractions into a composed application. **Evidence** — The repository contains separate multi_agent and agent_orchestrator examples with Rust source. [Guide or source](https://github.com/0xPlaygrounds/rig/blob/main/examples/multi_agent/src/main.rs)

**Start** — `cargo add rig-core` · Add rig-core to a Cargo project and reproduce the multi_agent example with two restricted tool sets.

**Follow-up** — Test which operations are concurrent. Confirm that provider features and example versions match the crate. [Track changes](https://github.com/0xPlaygrounds/rig/releases)

### 2024-06-15 · [Ax](https://github.com/ax-llm/ax)

Earlier repository · TypeScript · Library · Peer

Ax developers · ax-llm · [Contributors @dosco, @joshvfleming, @pacocartones](https://github.com/ax-llm/ax/graphs/contributors) · Package credit Vikram

[Apache-2.0](https://github.com/ax-llm/ax/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [npm 9.0.0](https://registry.npmjs.org/@ax-llm%2fax/9.0.0) · [Repository created 2023-02-23](https://api.github.com/repos/ax-llm/ax) · npm [2026-12-30 · 25.6.17](https://registry.npmjs.org/@ax-llm%2fax/25.6.17)

**Claim** — Use typed signatures and explicit delegation in a TypeScript agent. **Evidence** — A TypeScript handoff example and a separate Go example demonstrate role transitions within the project. [Guide or source](https://github.com/ax-llm/ax/blob/main/src/examples/typescript/short-agents/handoff-agent.ts)

**Start** — `npm install @ax-llm/ax` · Install @ax-llm/ax and run the short handoff agent example with a typed result.

**Follow-up** — Check that delegated results conform to the requested signature. Distinguish this package from Google AX. [Track changes](https://github.com/ax-llm/ax/releases)

### 2024-06-19 · [LazyLLM](https://github.com/LazyAGI/LazyLLM)

Earlier repository · Python · Library · Team

LazyAGI · LazyLLM developers · [Contributors @wzh1994, @JingofXin, @wangjian052163](https://github.com/LazyAGI/LazyLLM/graphs/contributors) · Package credit wangzhihong

[Apache-2.0](https://github.com/LazyAGI/LazyLLM/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.1.1](https://pypi.org/project/lazyllm/0.1.1/) · [Repository created 2024-06-04](https://api.github.com/repos/LazyAGI/LazyLLM) · PyPI [2026-11-18 · 1.5.2](https://pypi.org/project/lazyllm/1.5.2/)

**Claim** — Assemble models and multi-speaker conversations with little glue code. **Evidence** — The English cookbook demonstrates a designated speaker controlling a multi-agent conversation. [Guide or source](https://github.com/LazyAGI/LazyLLM/blob/main/docs/en/Cookbook/multi-agent_authoritarian_speaker.md)

**Start** — `pip install lazyllm` · Install lazyllm and start with the speaker example. Restrict each participant to one task.

**Follow-up** — Set a turn cap and compare the selected speaker with a fixed rotation. [Track changes](https://github.com/LazyAGI/LazyLLM/releases)

### 2024-07-01 · [Agentica](https://github.com/shibing624/agentica)

Earlier repository · Python · Library · Team

XuMing · shibing624 · [Contributors @shibing624, @lwsinclair, @austinchennn](https://github.com/shibing624/agentica/graphs/contributors) · Package credit XuMing

[Apache-2.0](https://github.com/shibing624/agentica/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.0.1](https://pypi.org/project/agentica/0.0.1/) · [Repository created 2024-06-03](https://api.github.com/repos/shibing624/agentica) · PyPI [2026-12-28 · 1.7.1](https://pypi.org/project/agentica/1.7.1/)

**Claim** — Delegate work across Python subagents and isolated workspaces. **Evidence** — The project publishes separate guides for subagents and worktree isolation and provides a CLI and SDK. [Guide or source](https://github.com/shibing624/agentica/blob/main/docs/multi-agent/subagent.md)

**Start** — `pip install agentica` · Start from the subagent guide, create one reader and one reviewer and capture their responses.

**Follow-up** — Check whether workers share files, tools or message histories before enabling writes. [Track changes](https://github.com/shibing624/agentica/releases)

### 2024-08-24 · [KaibanJS](https://github.com/kaiban-ai/KaibanJS)

Earlier repository · JavaScript · Library · Team

Kaiban AI · AI Champions · [Contributors @darielnoel, @anthonydevs17, @ernestocarrasco](https://github.com/kaiban-ai/KaibanJS/graphs/contributors) · Package credit AI Champions

[MIT](https://github.com/kaiban-ai/KaibanJS/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [npm 0.0.1](https://registry.npmjs.org/kaibanjs/0.0.1) · [Repository created 2024-07-10](https://api.github.com/repos/kaiban-ai/KaibanJS) · npm [2026-05-15 · 0.24.2](https://registry.npmjs.org/kaibanjs/0.24.2)

**Claim** — Express a multi-role workflow as a set of tasks that can be inspected on a board. **Evidence** — The JS library exposes Agent, Task and Team plus observable team state for a user interface. [Guide or source](https://github.com/kaiban-ai/KaibanJS#readme)

**Start** — `npm install kaibanjs` · Assign one task per agent, construct a Team and call start. Observe task states during execution.

**Follow-up** — Test task dependencies and error handling. Check the small number of 2026 package updates before a long commitment. [Track changes](https://github.com/kaiban-ai/KaibanJS/releases)

### 2024-09-10 · [Goose](https://github.com/aaif-goose/goose)

Earlier repository · Rust, desktop and CLI · Coding tool · Coding

Originally Block · AAIF Goose community · [Contributors @lifeizhou-ap, @DOsinga, @alexhancock](https://github.com/aaif-goose/goose/graphs/contributors)

[Apache-2.0](https://github.com/aaif-goose/goose/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [GitHub release v0.9.0](https://github.com/aaif-goose/goose/releases/tag/v0.9.0) · [Repository created 2024-08-23](https://api.github.com/repos/aaif-goose/goose) · GitHub release [2026-12-17 · v1.64.0](https://github.com/aaif-goose/goose/releases/tag/v1.64.0)

**Release detail** — Post-tool hooks gained access to both results and errors. [Release notes](https://github.com/aaif-goose/goose/releases/tag/v1.64.0)

**Claim** — Delegate independent tasks inside an extensible coding assistant. **Evidence** — The project supplies a subagent tutorial and a context-management guide, including ways to scope delegated work. [Guide or source](https://github.com/aaif-goose/goose/blob/main/documentation/docs/tutorials/subagents.md)

**Start** — Install Goose, configure a provider and try the subagent tutorial against a scratch repository.

**Follow-up** — Verify which extensions a child inherits and how large results affect the main conversation. [Track changes](https://github.com/aaif-goose/goose/releases)

### 2024-09-24 · [Spring AI Alibaba](https://github.com/alibaba/spring-ai-alibaba)

Earlier repository · Java · Library · Graph

Alibaba · Spring AI Alibaba · [Contributors @chickenlj, @yuluo-yx, @answeropensource](https://github.com/alibaba/spring-ai-alibaba/graphs/contributors)

[Apache-2.0](https://github.com/alibaba/spring-ai-alibaba/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v1.0.0-M2](https://github.com/alibaba/spring-ai-alibaba/releases/tag/v1.0.0-M2) · [Repository created 2024-09-09](https://api.github.com/repos/alibaba/spring-ai-alibaba) · GitHub release [2026-11-29 · v2.1.0.1](https://github.com/alibaba/spring-ai-alibaba/releases/tag/v2.1.0.1)

**Release detail** — Changes included delegation, streaming progress, retrieval and recovery. [Release notes](https://github.com/alibaba/spring-ai-alibaba/releases/tag/v2.1.0.1)

**Claim** — Compose Spring agents through routing, parallelism, loops and supervision. **Evidence** — The examples include a multi-agent pipeline and explicit handoffs. The agent framework is maintained separately from upstream Spring AI. [Guide or source](https://github.com/alibaba/spring-ai-alibaba/blob/main/examples/multiagent-patterns/pipeline/README.md)

**Start** — Start with the multiagent-patterns pipeline, configure a model bean and replace one stage with your specialist.

**Follow-up** — Match the BOM to the Spring Boot version and test concurrent writes to shared state. [Track changes](https://github.com/alibaba/spring-ai-alibaba/releases)

### 2024-10-02 · [Mastra](https://github.com/mastra-ai/mastra)

Earlier repository · TypeScript · Library · Team

Mastra · Kepler Software · [Contributors @abhiaiyer91, @wardpeet, @adeleke5140](https://github.com/mastra-ai/mastra/graphs/contributors)

[Apache-2.0 outside ee/ · separate EE terms](https://github.com/mastra-ai/mastra/blob/main/LICENSE.md) · Open core · Free core. Hosted Mastra and enterprise features have separate plans. [Terms and pricing](https://mastra.ai/pricing)

First record [npm 0.1.0](https://registry.npmjs.org/@mastra%2fcore/0.1.0) · [Repository created 2024-08-06](https://api.github.com/repos/mastra-ai/mastra) · npm [2026-12-18 · 1.91.0](https://registry.npmjs.org/@mastra%2fcore/1.91.0)

**Release detail** — The core release added accessibility-tree controls for agents operating a sandboxed Linux desktop. [Release notes](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.91.0)

**Claim** — Combine supervisor delegation with explicit TypeScript workflows. **Evidence** — The subagents guide implements specialists managed by a parent. Workflows provide an alternative when order must be fixed. [Guide or source](https://mastra.ai/docs/subagents)

**Start** — `npm install @mastra/core` · Register two agents under a supervisor and inspect delegation in Studio. Constrain tools per specialist.

**Follow-up** — Audit ee directories separately and check current subagent guidance before adopting older network examples. [Track changes](https://github.com/mastra-ai/mastra/releases)

### 2024-10-16 · [Agent Squad](https://github.com/2FastLabs/agent-squad)

Earlier repository · Python, TypeScript, Swift · Library · Team

2FastLabs · originally AWS Labs · [Contributors @cornelcroi, @brnaba-aws, @Rajaniraiyn](https://github.com/2FastLabs/agent-squad/graphs/contributors)

[Apache-2.0](https://github.com/2FastLabs/agent-squad/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release python-0.0.18](https://github.com/2FastLabs/agent-squad/releases/tag/python-0.0.18) · [Repository created 2024-07-23](https://api.github.com/repos/2FastLabs/agent-squad) · GitHub release [2026-09-23 · typescript_1.1.5](https://github.com/2FastLabs/agent-squad/releases/tag/typescript_1.1.5)

**Claim** — Choose the most relevant specialist while preserving conversational context. **Evidence** — Formerly Multi-Agent Orchestrator. The project contains a classifier-based chat demo and now documents Swift alongside Python and TypeScript. [Guide or source](https://github.com/2FastLabs/agent-squad/blob/main/examples/chat-demo-app/lambda/multi-agent/index.ts)

**Start** — Start with the chat demo, add two specialists with unambiguous descriptions and inspect classification.

**Follow-up** — Verify the new repository owner and compare per-language versions before migrating existing AWS samples. [Track changes](https://github.com/2FastLabs/agent-squad/releases)

### 2024-11-13 · [AG2](https://github.com/ag2ai/ag2)

Earlier repository · Python · Library · Team

Chi Wang and Qingyun Wu · AG2 community · [Contributors @marklysze, @sonichi, @davorrunje](https://github.com/ag2ai/ag2/graphs/contributors) · Package credit Chi Wang & Qingyun Wu

[Apache-2.0](https://github.com/ag2ai/ag2/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.3.2b2](https://pypi.org/project/ag2/0.3.2b2/) · [Repository created 2024-11-11](https://api.github.com/repos/ag2ai/ag2) · PyPI [2026-12-30 · 1.4.5](https://pypi.org/project/ag2/1.4.5/)

**Release detail** — Code Mode lets the agent call multiple tools from a Python program and return a reduced result. [Release notes](https://github.com/ag2ai/ag2/releases/tag/v1.4.5)

**Claim** — Route messages across a configurable agent network. **Evidence** — Version 1 puts the new protocol-based package at ag2. Its network registry coordinates peers through a hub and includes a migration path for classic group chats. [Guide or source](https://docs.ag2.ai/docs/user-guide/network/migration_from_group_chat/)

**Start** — `pip install ag2` · Register two agents in ag2.network and check one request, one routed response and a stopping condition.

**Follow-up** — Use the migration guide for GroupChat and Handoffs. This is a separate project from the archived Microsoft distribution. [Track changes](https://github.com/ag2ai/ag2/releases)

### 2024-11-22 · [Inngest AgentKit](https://github.com/inngest/agent-kit)

Earlier repository · TypeScript · Library · Graph

Inngest · [Contributors @tonyhb, @charlypoly, @jpwilliams](https://github.com/inngest/agent-kit/graphs/contributors) · Package credit Inngest Inc.

[Apache-2.0](https://github.com/inngest/agent-kit/blob/main/LICENSE.md) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [npm 0.0.1](https://registry.npmjs.org/@inngest%2fagent-kit/0.0.1) · [Repository created 2024-11-18](https://api.github.com/repos/inngest/agent-kit) · Commit [2026-04-29 · 6c9802fd](https://github.com/inngest/agent-kit/commit/6c9802fd79471bd77c0072a2978f45720dc1ca99) · Improve support for reasoning models (#287)

**Claim** — Select network members using explicit routing logic and shared state. **Evidence** — The repository demonstrates createNetwork and tools. A 2026 code change improves reasoning-model support, while the npm release checked is older. [Guide or source](https://github.com/inngest/agent-kit/blob/main/examples/mem0-memory/multi-agent.ts)

**Start** — Use the repository example to create a two-agent network with a router that stops on a valid response.

**Follow-up** — Check the published package against the specific commit. Evaluate the durable workflow service separately. [Track changes](https://github.com/inngest/agent-kit/commits/main/)

### 2024-12-13 · [Eino](https://github.com/cloudwego/eino)

Earlier repository · Go · Library · Team

CloudWeGo · ByteDance · [Contributors @meguminnnnnnnnn, @shentongmartin, @mrh997](https://github.com/cloudwego/eino/graphs/contributors)

[Apache-2.0](https://github.com/cloudwego/eino/blob/main/LICENSE-APACHE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.3.0](https://github.com/cloudwego/eino/releases/tag/v0.3.0) · [Repository created 2024-12-04](https://api.github.com/repos/cloudwego/eino) · GitHub release [2026-12-14 · v0.9.24](https://github.com/cloudwego/eino/releases/tag/v0.9.24)

**Release detail** — The Go ADK added a control for returning a tool result directly. [Release notes](https://github.com/cloudwego/eino/releases/tag/v0.9.24)

**Claim** — Mix graphs with a host routing tasks to Go specialists. **Evidence** — The library contains a host multi-agent implementation and a newer ADK with delegation and resumable execution. [Guide or source](https://github.com/cloudwego/eino/blob/main/flow/agent/multiagent/host/doc.go)

**Start** — Use the Eino ADK’s DeepAgent for decomposition or wire a host and two specialists with explicit descriptions.

**Follow-up** — Compare the ADK with the older host API. Exercise Go context cancellation on a slow tool. [Track changes](https://github.com/cloudwego/eino/releases)

### 2024-12-23 · [PraisonAI Agents](https://github.com/MervinPraison/PraisonAI)

Earlier repository · Python · Library · Team

Mervin Praison · PraisonAI · [Contributors @MervinPraison, @Leebana, @Dhivya-Bharathy](https://github.com/MervinPraison/PraisonAI/graphs/contributors) · Package credit Mervin Praison

[MIT](https://github.com/MervinPraison/PraisonAI/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.0.1](https://pypi.org/project/praisonaiagents/0.0.1/) · [Repository created 2024-03-19](https://api.github.com/repos/MervinPraison/PraisonAI) · PyPI [2026-12-30 · 1.13.0](https://pypi.org/project/praisonaiagents/1.13.0/)

**Claim** — Configure a team in code or YAML with little scaffolding. **Evidence** — The project publishes handoff examples and a team chat specification with role-specific spending controls. [Guide or source](https://github.com/MervinPraison/PraisonAI/blob/main/examples/yaml/teams/research-writer/README.md)

**Start** — `pip install praisonaiagents` · Install the Python agents package, define a researcher and writer, and try the YAML team example with the companion CLI.

**Follow-up** — The CLI and agents package use separate versions. Check per-member caps with a deliberately short budget. [Track changes](https://github.com/MervinPraison/PraisonAI/releases)

### 2024-12-24 · [Agno](https://github.com/agno-agi/agno)

Earlier repository · Python · Library · Team

Ashpreet Bedi · Agno · [Contributors @ashpreetbedi, @ysolanky, @dirkbrnd](https://github.com/agno-agi/agno/graphs/contributors) · Package credit Agno Team

[Apache-2.0](https://github.com/agno-agi/agno/blob/main/LICENSE) · Open source · Free code. Agno offers a commercial platform alongside the library. [Terms and pricing](https://www.agno.com/pricing)

First record [PyPI 0.0.1](https://pypi.org/project/agno/0.0.1/) · [Repository created 2022-05-04](https://api.github.com/repos/agno-agi/agno) · PyPI [2026-12-31 · 3.3.7](https://pypi.org/project/agno/3.3.7/)

**Claim** — Switch between a leader, routing and participation by the whole team. **Evidence** — Team exposes distinct coordination modes, including delegation with synthesis and broadcasting to members. [Guide or source](https://docs.agno.com/teams/overview)

**Start** — `pip install agno` · Create a Team with two named members and run one request in coordinate mode, then repeat in broadcast mode.

**Follow-up** — Count how many members are invoked and inspect which history each receives. The Agno package follows the earlier Phidata project. [Track changes](https://github.com/agno-agi/agno/releases)

### 2024-12-27 · [smolagents](https://github.com/huggingface/smolagents)

Earlier repository · Python · Library · Team

Aymeric Roucher · Hugging Face · [Contributors @albertvillanova, @aymeric-roucher, @keetrap](https://github.com/huggingface/smolagents/graphs/contributors) · Package credit Aymeric Roucher

[Apache-2.0](https://github.com/huggingface/smolagents/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.1.0](https://pypi.org/project/smolagents/0.1.0/) · [Repository created 2024-12-05](https://api.github.com/repos/huggingface/smolagents) · PyPI [2026-12-24 · 1.26.2](https://pypi.org/project/smolagents/1.26.2/)

**Release detail** — Each Gradio browser session gets an isolated agent with its own execution state. [Release notes](https://github.com/huggingface/smolagents/releases/tag/v1.26.2)

**Claim** — Use a small manager to delegate focused tools and code tasks. **Evidence** — The official multi-agent example gives a manager access to a managed search agent and shows how to inspect its run. [Guide or source](https://github.com/huggingface/smolagents/blob/main/docs/source/en/examples/multiagents.md)

**Start** — `pip install smolagents` · Create a ToolCallingAgent with a name and description and pass it through managed_agents to a manager.

**Follow-up** — Start with read-only tools. Isolate code execution if switching to a CodeAgent. [Track changes](https://github.com/huggingface/smolagents/releases)

### 2024-12-31 · [LightAgent](https://github.com/wanxingai/LightAgent)

Earlier repository · Python · Library · Graph

Wanxing AI · caiweige · [Contributors @wxai-space, @CINJ, @zhouruim](https://github.com/wanxingai/LightAgent/graphs/contributors) · Package credit caiweige

[Apache-2.0](https://github.com/wanxingai/LightAgent/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.1.0](https://pypi.org/project/LightAgent/0.1.0/) · [Repository created 2025-01-20](https://api.github.com/repos/wanxingai/LightAgent) · PyPI [2026-11-15 · 1.0.0](https://pypi.org/project/LightAgent/1.0.0/)

**Release detail** — The package added an optional Codex backend for workspace tasks. [Release notes](https://github.com/wanxingai/LightAgent/releases/tag/v1.0.0)

**Claim** — Start with simple roles and optionally persist a dynamic task graph. **Evidence** — The project publishes multi-agent examples and added an opt-in persistent DAG in 2026. [Guide or source](https://github.com/wanxingai/LightAgent/blob/main/example/04.multi_agent.py)

**Start** — `pip install LightAgent` · Run example/04.multi_agent.py, then put one branching task behind storage.

**Follow-up** — Force a failed branch and inspect how it is reported, retried and persisted. [Track changes](https://github.com/wanxingai/LightAgent/releases)

### 2025-01-24 · [Solace Agent Mesh](https://github.com/SolaceProducts/solace-agent-mesh)

Earlier repository · Go, Python · Runtime · Runtime

Solace Corporation · [Contributors @efunneko, @lgh-solace, @Hugo-Pare](https://github.com/SolaceProducts/solace-agent-mesh/graphs/contributors)

[BUSL-1.1 · exceptions in NOTICE](https://github.com/SolaceProducts/solace-agent-mesh/blob/main/LICENSE) · Source available · Free non-production use. Production use requires separate permission under the current terms. [Terms and pricing](https://github.com/SolaceProducts/solace-agent-mesh/blob/main/LICENSE)

First record [GitHub release 0.0.1](https://github.com/SolaceProducts/solace-agent-mesh/releases/tag/0.0.1) · [Repository created 2025-01-10](https://api.github.com/repos/SolaceProducts/solace-agent-mesh) · GitHub release [2026-12-15 · v2.716.4](https://github.com/SolaceProducts/solace-agent-mesh/releases/tag/v2.716.4)

**Claim** — Coordinate distributed agents over event messaging. **Evidence** — A support-triage example and delegation SDK show routing through a broker. The core license changed at 2.409.2. [Guide or source](https://github.com/SolaceProducts/solace-agent-mesh/blob/main/python/sam-link-sdk/docs/delegation.md)

**Start** — In a non-production environment use the current release’s setup guide, connect the broker and submit one triage event.

**Follow-up** — The current Business Source License has no additional use grant. Check production rights, Apache exceptions and the four-year change date. [Track changes](https://github.com/SolaceProducts/solace-agent-mesh/releases)

### 2025-02-19 · [BeeAI Framework](https://github.com/i-am-bee/beeai-framework)

Earlier repository · Python, TypeScript · Library · Team

IBM · BeeAI community · [Contributors @Tomas2D, @xjacka, @pcbeingused33](https://github.com/i-am-bee/beeai-framework/graphs/contributors) · Package credit IBM Corp.

[Apache-2.0](https://github.com/i-am-bee/beeai-framework/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.1.0](https://pypi.org/project/beeai-framework/0.1.0/) · [Repository created 2024-08-23](https://api.github.com/repos/i-am-bee/beeai-framework) · PyPI [2026-12-04 · 0.1.87](https://pypi.org/project/beeai-framework/0.1.87/)

**Release detail** — This release removed the deprecated AgentStack integration. [Release notes](https://github.com/i-am-bee/beeai-framework/releases/tag/python_v0.1.87)

**Claim** — Coordinate agents using workflows or handoff tools across two language SDKs. **Evidence** — The Python tree includes a multi-agent workflow. The TypeScript tree separately demonstrates a handoff tool. [Guide or source](https://github.com/i-am-bee/beeai-framework/blob/main/python/examples/workflows/multi_agents.py)

**Start** — `pip install beeai-framework` · Run the Python multi_agents example and swap one participant for a research agent.

**Follow-up** — Test how the two SDKs handle tool errors. Separate the framework from any hosted platform. [Track changes](https://github.com/i-am-bee/beeai-framework/releases)

### 2025-02-22 · [AutoAgents](https://github.com/liquidos-ai/AutoAgents)

Earlier repository · Rust · Library · Runtime

LiquidOS AI community · [Contributors @saivishwak, @SergioArrighi, @kgentic-dev](https://github.com/liquidos-ai/AutoAgents/graphs/contributors)

[MIT OR Apache-2.0 (crate) · Apache-2.0 (root)](https://github.com/liquidos-ai/AutoAgents/blob/main/APACHE_LICENSE) · Open source · Free code. Crate and repository grants differ. Model calls and hosting are separate.

First record [Cargo 0.1.0](https://crates.io/api/v1/crates/autoagents/0.1.0) · [Repository created 2025-02-22](https://api.github.com/repos/liquidos-ai/AutoAgents) · Cargo [2026-07-08 · 0.4.0](https://crates.io/api/v1/crates/autoagents/0.4.0)

**Release detail** — The release added a shared llama.cpp model constructor for multiple contexts. [Release notes](https://github.com/liquidos-ai/AutoAgents/releases/tag/v0.4.0)

**Claim** — Coordinate agents through typed messages in an environment. **Evidence** — The Rust project implements typed publish/subscribe and environment management across agents. The crate advertises a dual license. [Guide or source](https://crates.io/api/v1/crates/autoagents)

**Start** — `cargo add autoagents` · Add autoagents, create an environment and subscribe two agents to a typed request and reply.

**Follow-up** — Check delivery under a failed subscriber. Inspect both Cargo metadata and the repository license before redistributing. [Track changes](https://github.com/liquidos-ai/AutoAgents/releases)

### 2025-03-03 · [LangGraph Swarm JS](https://github.com/langchain-ai/langgraphjs)

Earlier repository · TypeScript · Library · Peer

LangChain · [Contributors @dqbd, @jacoblee93, @bracesproul](https://github.com/langchain-ai/langgraphjs/graphs/contributors) · Package credit LangChain

[MIT](https://github.com/langchain-ai/langgraphjs/blob/main/LICENSE) · Open source · Free code. LangSmith hosting and observability have metered plans. [Terms and pricing](https://www.langchain.com/pricing)

First record [npm 0.0.1](https://registry.npmjs.org/@langchain%2flanggraph-swarm/0.0.1) · [Repository created 2024-01-09](https://api.github.com/repos/langchain-ai/langgraphjs) · npm [2026-09-25 · 1.0.4](https://registry.npmjs.org/@langchain%2flanggraph-swarm/1.0.4)

**Claim** — Keep the last active specialist across conversational turns. **Evidence** — The JS package supplies createSwarm and handoff tools. Its 2026 npm release is separate from the archived Python repository. [Guide or source](https://github.com/langchain-ai/langgraphjs/blob/main/libs/langgraph-swarm/README.md)

**Start** — `npm install @langchain/langgraph-swarm @langchain/langgraph` · Create named agents with reciprocal handoff tools, choose a default active agent, then compile with a checkpointer.

**Follow-up** — Test a second message on the same thread. Check the JS package history separately from the monorepo. [Track changes](https://github.com/langchain-ai/langgraphjs/releases)

### 2025-03-04 · [kagent](https://github.com/kagent-dev/kagent)

Earlier repository · Go, Python, Kubernetes · Infrastructure · Runtime

kagent maintainers · CNCF ecosystem · [Contributors @EItanya, @peterj, @supreme-gg-gg](https://github.com/kagent-dev/kagent/graphs/contributors)

[Apache-2.0](https://github.com/kagent-dev/kagent/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.0.2](https://github.com/kagent-dev/kagent/releases/tag/v0.0.2) · [Repository created 2025-01-21](https://api.github.com/repos/kagent-dev/kagent) · GitHub release [2026-12-30 · v0.10.8](https://github.com/kagent-dev/kagent/releases/tag/v0.10.8)

**Claim** — Manage agents and their tool connections declaratively in a cluster. **Evidence** — The project documents A2A subagents and Kubernetes agent resources. [Guide or source](https://github.com/kagent-dev/kagent/blob/main/docs/architecture/a2a-subagents.md)

**Start** — Deploy a local test cluster with the project’s Helm instructions, then link one parent to a read-only child.

**Follow-up** — Scope service identities per agent and exercise restart and timeout behavior before adding permissions. [Track changes](https://github.com/kagent-dev/kagent/releases)

### 2025-03-10 · [Dapr Agents](https://github.com/dapr/dapr-agents)

Earlier repository · Python · Library · Runtime

Dapr project · CNCF ecosystem · [Contributors @CasperGN, @sicoyle, @Cyb3rWard0g](https://github.com/dapr/dapr-agents/graphs/contributors) · Package credit Dapr Authors

[Apache-2.0](https://github.com/dapr/dapr-agents/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.1.0](https://pypi.org/project/dapr-agents/0.1.0/) · [Repository created 2025-01-02](https://api.github.com/repos/dapr/dapr-agents) · PyPI [2026-12-15 · 1.3.0](https://pypi.org/project/dapr-agents/1.3.0/)

**Release detail** — DurableAgent gained support for a caller-provided workflow client. [Release notes](https://github.com/dapr/dapr-agents/releases/tag/v1.3.0)

**Claim** — Make agent collaboration resumable across service failures. **Evidence** — The repository includes a multi-agent workflow locally and a Kubernetes version backed by Dapr services. [Guide or source](https://github.com/dapr/dapr-agents/blob/main/examples/04-multi-agent-workflows/README.md)

**Start** — `pip install dapr-agents` · Start a local Dapr runtime and run examples/04-multi-agent-workflows with a configured provider.

**Follow-up** — Stop a worker mid-run. Check that replay and retries do not duplicate external actions. [Track changes](https://github.com/dapr/dapr-agents/releases)

### 2025-03-11 · [OpenAI Agents SDK](https://github.com/openai/openai-agents-python)

Earlier repository · Python · Library · Peer

OpenAI · [Contributors @seratch, @rm-openai, @markstuart-oai](https://github.com/openai/openai-agents-python/graphs/contributors) · Package credit OpenAI

[MIT](https://github.com/openai/openai-agents-python/blob/main/LICENSE) · Open source · Free code. Default OpenAI API use is metered. Other provider adapters can differ. [Terms and pricing](https://openai.com/api/pricing/)

First record [PyPI 0.0.2](https://pypi.org/project/openai-agents/0.0.2/) · [Repository created 2025-03-11](https://api.github.com/repos/openai/openai-agents-python) · PyPI [2026-12-24 · 0.30.0](https://pypi.org/project/openai-agents/0.30.0/)

**Release detail** — Resuming a pending handoff now accepts additional input before the transfer. [Release notes](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0)

**Claim** — Move a conversation to a specialist or let a manager retain the final reply. **Evidence** — The handoff test here transfers the final answer to an editor. Agent.as_tool() implements the other ownership model. The package also supplies traces and approval hooks. [Guide or source](https://openai.github.io/openai-agents-python/quickstart/)

**Start** — `pip install openai-agents` · Give a triage Agent a handoffs list, run Runner.run_sync with max_turns, and inspect last_agent.

**Follow-up** — Replaces OpenAI Swarm. Check what history crosses a handoff and whether tracing should be enabled. [Track changes](https://github.com/openai/openai-agents-python/releases)

### 2025-03-17 · [Google ADK](https://github.com/google/adk-python)

Earlier repository · Python · Library · Graph

Google · [Contributors @GWeale, @DeanChensj, @seanzhougoogle](https://github.com/google/adk-python/graphs/contributors) · Package credit Google LLC

[Apache-2.0](https://github.com/google/adk-python/blob/main/LICENSE) · Open source · Free code. Gemini API has free and paid tiers. Cloud deployment may add charges. [Terms and pricing](https://ai.google.dev/gemini-api/docs/pricing)

First record [PyPI 0.0.1](https://pypi.org/project/google-adk/0.0.1/) · [Repository created 2025-04-01](https://api.github.com/repos/google/adk-python) · GitHub release [2026-12-17 · v2.17.1](https://github.com/google/adk-python/releases/tag/v2.17.1)

**Release detail** — ADK began forwarding session identifiers to LiteLLM proxies and expanded model-name compatibility. [Release notes](https://github.com/google/adk-python/releases/tag/v2.17.1)

**Claim** — Mix model-directed delegation with code-controlled agent workflows. **Evidence** — ADK 2 adds graph workflows to the established agent hierarchy. Separate 1.x maintenance and 2.x releases appeared in December. [Guide or source](https://adk.dev/graphs/)

**Start** — `pip install "google-adk>=2,<3"` · Create an agent with sub_agents or use a 2.x Workflow with parallel branches. Inspect the run with adk web.

**Follow-up** — Pin the major version. Use distinct state keys for parallel writes and test how the parent merges them. [Track changes](https://github.com/google/adk-python/releases)

### 2025-03-20 · [Swarms RS](https://github.com/The-Swarm-Corporation/swarms-rs)

Earlier repository · Rust · Library · Team

The Swarm Corporation · Kye Gomez and contributors · [Contributors @kyegomez, @M4n5ter, @aparekh02](https://github.com/The-Swarm-Corporation/swarms-rs/graphs/contributors)

[Apache-2.0](https://github.com/The-Swarm-Corporation/swarms-rs/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [Cargo 0.1.4](https://crates.io/api/v1/crates/swarms-rs/0.1.4) · [Repository created 2024-08-29](https://api.github.com/repos/The-Swarm-Corporation/swarms-rs) · Cargo [2026-09-29 · 0.3.0](https://crates.io/api/v1/crates/swarms-rs/0.3.0)

**Claim** — Use swarm patterns from Rust. **Evidence** — The repository has a concurrent workflow example, routing and hierarchical work. Its Rust release cadence differs from Python. [Guide or source](https://github.com/The-Swarm-Corporation/swarms-rs/blob/main/swarms-rs/examples/multiple_agent/concurrent_workflow_run.rs)

**Start** — `cargo add swarms-rs` · Add swarms-rs and start from the concurrent_workflow_run example with two agents.

**Follow-up** — Compare the tagged crate with the branch containing newer examples. Do not assume Python feature parity. [Track changes](https://github.com/The-Swarm-Corporation/swarms-rs/releases)

### 2025-04-16 · [Codex](https://github.com/openai/codex)

Earlier repository · Rust CLI, TypeScript SDK · Coding tool · Coding

OpenAI · [Contributors @jif-oai, @etraut-openai, @bolinfest](https://github.com/openai/codex/graphs/contributors)

[Apache-2.0](https://github.com/openai/codex/blob/main/LICENSE) · Open source · Free code. OpenAI API usage or eligible product access is billed separately. [Terms and pricing](https://openai.com/api/pricing/)

First record [npm 0.1.4160940](https://registry.npmjs.org/@openai%2fcodex/0.1.4160940) · [Repository created 2025-04-13](https://api.github.com/repos/openai/codex) · npm [2026-12-23 · 0.180.0](https://registry.npmjs.org/@openai%2fcodex/0.180.0)

**Claim** — Delegate independent parts of a coding problem and collect the results in the lead session. **Evidence** — Native subagents support concurrent exploration. An SDK sample exposes subagent activity to callers. [Guide or source](https://developers.openai.com/codex/subagents/)

**Start** — `npm install -g @openai/codex` · Start Codex in a scratch checkout and request one reader per module with no edits. Ask the lead for one reconciled list.

**Follow-up** — Add a worker cap and keep write ownership separate. Consider Symphony for tracker-driven scheduling. [Track changes](https://github.com/openai/codex/releases)

### 2025-04-17 · [Neuro SAN](https://github.com/cognizant-ai-lab/neuro-san)

Earlier repository · Python · Library · Team

Dan Fink · Cognizant AI Lab · [Contributors @d1donlydfink, @Noravee, @vince-leaf](https://github.com/cognizant-ai-lab/neuro-san/graphs/contributors) · Package credit Dan Fink

[Apache-2.0](https://github.com/cognizant-ai-lab/neuro-san/blob/main/LICENSE.txt) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.5.15](https://pypi.org/project/neuro-san/0.5.15/) · [Repository created 2024-11-15](https://api.github.com/repos/cognizant-ai-lab/neuro-san) · PyPI [2026-12-21 · 0.7.32](https://pypi.org/project/neuro-san/0.7.32/)

**Claim** — Specify a network of experts as data instead of wiring every call manually. **Evidence** — HOCON registries describe an entry agent and downstream experts. The project includes a sample specialist network. [Guide or source](https://github.com/cognizant-ai-lab/neuro-san/blob/main/neuro_san/registries/music_nerd_pro_multi_agents.hocon)

**Start** — `pip install neuro-san` · Install neuro-san, load a bundled registry, then replace the downstream expert descriptions with two bounded roles.

**Follow-up** — Review routing depth and tool access at each hop. Compare traces before and after changing a registry. [Track changes](https://github.com/cognizant-ai-lab/neuro-san/releases)

### 2025-04-18 · [OASIS](https://github.com/camel-ai/oasis)

Earlier repository · Python · Research · Research

CAMEL-AI research community · [Contributors @echo-yiyiyi, @zhangzaibin, @Konisberg](https://github.com/camel-ai/oasis/graphs/contributors) · Package credit CAMEL-AI.org

[Apache-2.0](https://github.com/camel-ai/oasis/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.0.1](https://pypi.org/project/camel-oasis/0.0.1/) · [Repository created 2024-11-13](https://api.github.com/repos/camel-ai/oasis) · PyPI [2026-11-02 · 0.2.6](https://pypi.org/project/camel-oasis/0.2.6/)

**Claim** — Simulate large groups interacting on social platforms. **Evidence** — The authors present simulations with up to one million agents. That count describes a simulated population. Model-call concurrency is a separate measure. [Guide or source](https://arxiv.org/abs/2411.11581)

**Start** — `pip install camel-oasis` · Install camel-oasis and run a small population against one synthetic event. Save the interaction log and random seed.

**Follow-up** — Compare aggregate behavior across seeds and model choices. Avoid treating simulated reactions as population estimates. [Track changes](https://github.com/camel-ai/oasis/releases)

### 2025-04-18 · [VoltAgent](https://github.com/VoltAgent/voltagent)

Earlier repository · TypeScript · Library · Team

VoltAgent team · [Contributors @omeraplak, @necatiozmen, @zrosenbauer](https://github.com/VoltAgent/voltagent/graphs/contributors)

[MIT](https://github.com/VoltAgent/voltagent/blob/main/LICENCE) · Open source · Free code. VoltOps observability and deployment have separate plans. [Terms and pricing](https://voltagent.dev/pricing/)

First record [npm 0.1.0](https://registry.npmjs.org/@voltagent%2fcore/0.1.0) · [Repository created 2025-04-16](https://api.github.com/repos/VoltAgent/voltagent) · npm [2026-11-04 · 2.11.1](https://registry.npmjs.org/@voltagent%2fcore/2.11.1)

**Claim** — Give one supervisor access to a set of specialist agents. **Evidence** — The repository includes a working subagents example and a supervisor interface with execution events. [Guide or source](https://github.com/VoltAgent/voltagent/blob/main/examples/with-subagents/README.md)

**Start** — `npm install @voltagent/core` · Create two Agent instances, set subAgents on the supervisor and inspect delegation traces.

**Follow-up** — Verify which intermediate messages reach the parent and whether a slow child blocks another. [Track changes](https://github.com/VoltAgent/voltagent/releases)

### 2025-05-13 · [Cloudflare Agents SDK](https://github.com/cloudflare/agents)

Earlier repository · TypeScript · Library · Runtime

Cloudflare · [Contributors @mattzcarey, @threepointone, @ben-reitz](https://github.com/cloudflare/agents/graphs/contributors) · Package credit Cloudflare Inc.

[MIT](https://github.com/cloudflare/agents/blob/main/LICENSE) · Open source · Free code. Workers and Durable Objects have usage limits and paid tiers. [Terms and pricing](https://developers.cloudflare.com/durable-objects/platform/pricing/)

First record [GitHub release agents@0.0.85](https://github.com/cloudflare/agents/releases/tag/agents%400.0.85) · [Repository created 2025-01-29](https://api.github.com/repos/cloudflare/agents) · npm [2026-12-30 · 0.39.0](https://registry.npmjs.org/agents/0.39.0)

**Claim** — Give a long-lived parent agent stateful child agents at the edge. **Evidence** — Durable Object facets support scoped child identities, nested routing and typed parent access. Chat agents can become tools. [Guide or source](https://github.com/cloudflare/agents/blob/main/docs/agents/sub-agents.md)

**Start** — `npm install agents` · Create a parent and a named subagent with the documented bindings. Try two separate clients in local development.

**Follow-up** — Check persistence across reconnects and account for Workers and storage usage on deployment. [Track changes](https://github.com/cloudflare/agents/releases)

### 2025-05-14 · [OpenCode](https://github.com/anomalyco/opencode)

Earlier repository · CLI, TypeScript ecosystem · Coding tool · Coding

Anomaly · OpenCode maintainers · [Contributors @Hona, @rekram1-node, @kitlangton](https://github.com/anomalyco/opencode/graphs/contributors)

[MIT](https://github.com/anomalyco/opencode/blob/dev/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [GitHub release 0.0.45](https://github.com/anomalyco/opencode/releases/tag/0.0.45) · [Repository created 2025-04-30](https://api.github.com/repos/anomalyco/opencode) · GitHub release [2026-12-29 · v2.7.0](https://github.com/anomalyco/opencode/releases/tag/v2.7.0)

**Release detail** — Subagents now wait for their background work before reporting completion. [Release notes](https://github.com/anomalyco/opencode/releases/tag/v2.7.0)

**Claim** — Delegate a focused subtask from an interactive coding session. **Evidence** — Primary agents can call general or specialized subagents. Local definitions let teams narrow tool permissions. [Guide or source](https://opencode.ai/docs/agents/)

**Start** — Install the current CLI from the repository. Create a read-only reviewer and invoke it by name for a single directory.

**Follow-up** — Follow the release’s current installation guidance and check agent permissions after a major upgrade. [Track changes](https://github.com/anomalyco/opencode/releases)

### 2025-05-14 · [Strands Agents SDK](https://github.com/strands-agents/harness-sdk)

Earlier repository · Python, TypeScript · Library · Peer

AWS · Strands maintainers · [Contributors @zastrowm, @pgrayy, @Unshure](https://github.com/strands-agents/harness-sdk/graphs/contributors) · Package credit AWS

[Apache-2.0](https://github.com/strands-agents/harness-sdk/blob/main/LICENSE.APACHE) · Open source · Free code. Bedrock is metered if selected. Local model options depend on the adapter. [Terms and pricing](https://aws.amazon.com/bedrock/pricing/)

First record [PyPI 0.0.1](https://pypi.org/project/strands-agents/0.0.1/) · [Repository created 2025-05-14](https://api.github.com/repos/strands-agents/harness-sdk) · PyPI [2026-12-23 · 1.71.0](https://pypi.org/project/strands-agents/1.71.0/)

**Release detail** — The Python Graph gained max_concurrency. This controls parallel graph work separately from Swarm handoffs. [Release notes](https://github.com/strands-agents/harness-sdk/releases/tag/python/v1.71.0)

**Claim** — Give specialists shared working context and let each choose who takes the next turn. **Evidence** — The Python Swarm exposes a handoff tool, a node history, limits and repeat detection. The offline test here traversed triage → editor. One active speaker at a time. [Guide or source](https://strandsagents.com/docs/api/python/strands.multiagent.swarm/index)

**Start** — `pip install strands-agents` · Create named Agent instances. Import Swarm from strands.multiagent, pass the agents and set max_handoffs and execution_timeout.

**Follow-up** — Test circular referrals and missing specialists. For simultaneous branches, use the graph API. The TypeScript SDK now shares this repository. [Track changes](https://github.com/strands-agents/harness-sdk/releases)

### 2025-05-15 · [A2A Python SDK](https://github.com/a2aproject/a2a-python)

Earlier repository · Python · Interop · Protocol

A2A Project · Linux Foundation, originally Google · [Contributors @ishymko, @holtskinner, @kthota-g](https://github.com/a2aproject/a2a-python/graphs/contributors) · Package credit Google LLC

[Apache-2.0](https://github.com/a2aproject/a2a-python/blob/main/LICENSE) · Open source · Free code. No protocol fee. Remote agents and hosting may charge separately.

First record [PyPI 0.2.0a1](https://pypi.org/project/a2a-sdk/0.2.0a1/) · [Repository created 2025-05-09](https://api.github.com/repos/a2aproject/a2a-python) · PyPI [2026-12-08 · 1.4.1](https://pypi.org/project/a2a-sdk/1.4.1/)

**Claim** — Connect agents built by different teams and frameworks. **Evidence** — The SDK implements agent discovery via cards, task exchange and client/server interfaces. The caller supplies task planning. [Guide or source](https://github.com/a2aproject/a2a-python#readme)

**Start** — `pip install a2a-sdk` · Expose one specialist through an Agent Card and submit a task from an A2A client in a second process.

**Follow-up** — Check protocol version, task cancellation and authentication on both sides. Pair it with an orchestrator. [Track changes](https://github.com/a2aproject/a2a-python/releases)

### 2025-06-03 · [OpenAI Agents SDK JS](https://github.com/openai/openai-agents-js)

Earlier repository · TypeScript · Library · Peer

OpenAI · [Contributors @seratch, @markstuart-oai, @jbeckwith-oai](https://github.com/openai/openai-agents-js/graphs/contributors)

[MIT](https://github.com/openai/openai-agents-js/blob/main/LICENSE) · Open source · Free code. Default OpenAI API use is metered. Other provider adapters can differ. [Terms and pricing](https://openai.com/api/pricing/)

First record [npm 0.0.1](https://registry.npmjs.org/@openai%2fagents/0.0.1) · [Repository created 2025-05-31](https://api.github.com/repos/openai/openai-agents-js) · npm [2026-12-21 · 0.25.0](https://registry.npmjs.org/@openai%2fagents/0.25.0)

**Claim** — Use the same handoff design inside a JavaScript application. **Evidence** — The JS SDK supplies Agent, run, agent tools and handoffs. It also has realtime support for voice applications. [Guide or source](https://openai.github.io/openai-agents-js/)

**Start** — `npm install @openai/agents` · Create two agents, put the specialist in the first agent’s handoffs and await run on the first agent.

**Follow-up** — Check Node and browser feature differences. Keep provider credentials on the server. [Track changes](https://github.com/openai/openai-agents-js/releases)

### 2025-06-05 · [Koog](https://github.com/JetBrains/koog)

Earlier repository · Kotlin, Java · Library · Graph

JetBrains · [Contributors @zarechneva-a, @EugeneTheDev, @sdubov](https://github.com/JetBrains/koog/graphs/contributors)

[Apache-2.0](https://github.com/JetBrains/koog/blob/develop/LICENSE.txt) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release 0.1.0](https://github.com/JetBrains/koog/releases/tag/0.1.0) · [Repository created 2025-05-01](https://api.github.com/repos/JetBrains/koog) · GitHub release [2026-12-23 · 1.5.0](https://github.com/JetBrains/koog/releases/tag/1.5.0)

**Release detail** — Koog rewrote A2A support for protocol 1.0.1 over JSON-RPC and froze its older SDK. [Release notes](https://github.com/JetBrains/koog/releases/tag/1.5.0)

**Claim** — Integrate specialist agents into JVM workflows and strategies. **Evidence** — The code-agent walkthrough adds a subagent to an existing implementation. Strategies and subgraphs let the application control transitions. [Guide or source](https://github.com/JetBrains/koog/blob/develop/examples/code-agent/step-04-add-subagent/README.md)

**Start** — Add Koog through Gradle, then run the step-04 subagent sample with a small task.

**Follow-up** — Check cancellation and restoration of a suspended strategy on the deployment target. [Track changes](https://github.com/JetBrains/koog/releases)

### 2025-06-17 · [SmythOS SRE](https://github.com/SmythOS/sre)

Earlier repository · TypeScript · Library · Team

SmythOS · [Contributors @forhad-hosain, @alaa-eddine, @alaa-eddine-k](https://github.com/SmythOS/sre/graphs/contributors) · Package credit Alaa-eddine KADDOURI

[MIT](https://github.com/SmythOS/sre/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [npm 1.0.0](https://registry.npmjs.org/@smythos%2fsdk/1.0.0) · [Repository created 2025-06-07](https://api.github.com/repos/SmythOS/sre) · npm [2026-03-02 · 1.6.0](https://registry.npmjs.org/@smythos%2fsdk/1.6.0)

**Claim** — Embed agent teams and workflows from the Smyth runtime. **Evidence** — The SDK exposes a Team class and documents agent worker mode and workflows. [Guide or source](https://github.com/SmythOS/sre/blob/main/docs/sdk/classes/API_Reference.Team.html)

**Start** — `npm install @smythos/sdk` · Install the SDK and start with the Team API reference. Attach two workers to a limited workflow.

**Follow-up** — Verify which services remain local and whether the runtime needs an external storage backend. [Track changes](https://github.com/SmythOS/sre/releases)

### 2025-06-25 · [Gemini CLI](https://github.com/google-gemini/gemini-cli)

Earlier repository · TypeScript, CLI · Coding tool · Coding

Google · [Contributors @scidomino, @NTaylorMullen, @abhipatel12](https://github.com/google-gemini/gemini-cli/graphs/contributors)

[Apache-2.0](https://github.com/google-gemini/gemini-cli/blob/main/LICENSE) · Open source · Free code. Gemini API has free and paid tiers. Cloud deployment may add charges. [Terms and pricing](https://ai.google.dev/gemini-api/docs/pricing)

First record [npm 0.1.0](https://registry.npmjs.org/@google%2fgemini-cli/0.1.0) · [Repository created 2025-04-17](https://api.github.com/repos/google-gemini/gemini-cli) · npm [2026-12-17 · 0.74.1](https://registry.npmjs.org/@google%2fgemini-cli/0.74.1)

**Claim** — Delegate focused tasks within Gemini CLI using separately configured subagents. **Evidence** — The core subagents guide documents local roles and interaction with agent tools. [Guide or source](https://github.com/google-gemini/gemini-cli/blob/main/docs/core/subagents.md)

**Start** — `npm install -g @google/gemini-cli` · Install @google/gemini-cli, create a project-scoped subagent following the guide and ask for a read-only analysis.

**Follow-up** — Check enabled tools and whether your selected release requires an experimental flag. [Track changes](https://github.com/google-gemini/gemini-cli/releases)

### 2025-06-26 · [MS-Agent](https://github.com/modelscope/ms-agent)

Earlier repository · Python · Library · Team

ModelScope · Alibaba community · [Contributors @zzhangpurdue, @tastelikefeet, @alcholiclg](https://github.com/modelscope/ms-agent/graphs/contributors) · Package credit The ModelScope teams

[Apache-2.0](https://github.com/modelscope/ms-agent/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.0.0](https://pypi.org/project/ms-agent/0.0.0/) · [Repository created 2023-08-03](https://api.github.com/repos/modelscope/ms-agent) · PyPI [2026-12-29 · 1.7.1](https://pypi.org/project/ms-agent/1.7.1/)

**Claim** — Configure long-running agents that can delegate context-heavy jobs. **Evidence** — The framework includes separate documentation for subagents and workflows, with model and tool configuration. [Guide or source](https://github.com/modelscope/ms-agent/blob/main/docs/en/core/subagents.md)

**Start** — `pip install ms-agent` · Use the subagents guide to register one worker using a distinct system instruction and tools.

**Follow-up** — Check context compression and worker visibility after saving and restoring a session. [Track changes](https://github.com/modelscope/ms-agent/releases)

### 2025-06-30 · [Google ADK Java](https://github.com/google/adk-java)

Earlier repository · Java · Library · Graph

Google · [Contributors @damianmomotgoogle, @Poggecci, @tilgalas](https://github.com/google/adk-java/graphs/contributors)

[Apache-2.0](https://github.com/google/adk-java/blob/main/LICENSE) · Open source · Free code. Gemini API has free and paid tiers. Cloud deployment may add charges. [Terms and pricing](https://ai.google.dev/gemini-api/docs/pricing)

First record [GitHub release v0.2.0](https://github.com/google/adk-java/releases/tag/v0.2.0) · [Repository created 2025-05-05](https://api.github.com/repos/google/adk-java) · GitHub release [2026-12-18 · v2.0.1](https://github.com/google/adk-java/releases/tag/v2.0.1)

**Release detail** — The Java line fixed concurrent SQLite migrations and recovery after a failed session migration. [Release notes](https://github.com/google/adk-java/releases/tag/v2.0.1)

**Claim** — Integrate composable agents into an existing JVM service. **Evidence** — Google publishes Java builders, examples and a separately versioned Java 2.x distribution. [Guide or source](https://github.com/google/adk-java#readme)

**Start** — Add the ADK Java dependency from the README and attach a specialist through the parent builder.

**Follow-up** — Check the selected model backend and Java-specific workflow documentation before porting examples. [Track changes](https://github.com/google/adk-java/releases)

### 2025-07-21 · [DeepCode](https://github.com/HKUDS/DeepCode)

Earlier repository · Python · Coding tool · Coding

University of Hong Kong · HKUDS · [Contributors @Zongwei9888, @raymondginger2018-sudo, @LarFii](https://github.com/HKUDS/DeepCode/graphs/contributors) · Package credit DeepCode Team

[MIT](https://github.com/HKUDS/DeepCode/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [PyPI 1.0.1](https://pypi.org/project/deepcode-hku/1.0.1/) · [Repository created 2025-05-14](https://api.github.com/repos/HKUDS/DeepCode) · PyPI [2026-12-15 · 2.5.0](https://pypi.org/project/deepcode-hku/2.5.0/)

**Release detail** — The coding agent gained background commands, notebook editing and web search. [Release notes](https://github.com/HKUDS/DeepCode/releases/tag/v2.5.0)

**Claim** — Turn technical descriptions and research papers into implementation tasks. **Evidence** — The project progressed from paper-to-code workflows to a subagent runtime with worktree support and tool restrictions. [Guide or source](https://github.com/HKUDS/DeepCode/blob/main/core/team/worktree.py)

**Start** — `pip install deepcode-hku` · Configure the CLI from its quickstart and give it a small specification with independent acceptance tests.

**Follow-up** — Judge the result against those tests and record manual fixes. Generated code alone does not establish paper reproduction. [Track changes](https://github.com/HKUDS/DeepCode/releases)

### 2025-07-29 · [Deep Agents](https://github.com/langchain-ai/deepagents)

Earlier repository · Python · Library · Team

LangChain · [Contributors @mdrxy, @eyurtsev, @jkennedyvz](https://github.com/langchain-ai/deepagents/graphs/contributors)

[MIT](https://github.com/langchain-ai/deepagents/blob/main/LICENSE) · Open source · Free code. LangSmith hosting and observability have metered plans. [Terms and pricing](https://www.langchain.com/pricing)

First record [PyPI 0.0.1](https://pypi.org/project/deepagents/0.0.1/) · [Repository created 2025-07-27](https://api.github.com/repos/langchain-ai/deepagents) · PyPI [2026-12-27 · 0.7.58](https://pypi.org/project/deepagents/0.7.58/)

**Release detail** — The SDK deferred some provider imports used by prompt-caching middleware. [Release notes](https://github.com/langchain-ai/deepagents/releases/tag/deepagents%3D%3D0.7.58)

**Claim** — Delegate large jobs while keeping the lead agent’s context small. **Evidence** — The task tool launches isolated specialists. The documented asynchronous variant can check, steer and cancel running workers. [Guide or source](https://docs.langchain.com/oss/python/deepagents/overview)

**Start** — `pip install deepagents` · Pass a named research subagent to create_deep_agent and restrict its tools. Have it return only a compact evidence list.

**Follow-up** — Check file access, context inheritance and cleanup if the lead cancels. Use async subagents when work really overlaps. [Track changes](https://github.com/langchain-ai/deepagents/releases)

### 2025-08-07 · [tRPC-Agent-Go](https://github.com/trpc-group/trpc-agent-go)

Earlier repository · Go · Library · Graph

Tencent · tRPC community · [Contributors @WineChord, @Rememorio, @Flash-LHR](https://github.com/trpc-group/trpc-agent-go/graphs/contributors)

[Apache-2.0](https://github.com/trpc-group/trpc-agent-go/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.0.1](https://github.com/trpc-group/trpc-agent-go/releases/tag/v0.0.1) · [Repository created 2025-05-14](https://api.github.com/repos/trpc-group/trpc-agent-go) · GitHub release [2026-12-04 · v1.13.0](https://github.com/trpc-group/trpc-agent-go/releases/tag/v1.13.0)

**Release detail** — The E2B code executor gained separate request and execution timeouts. [Release notes](https://github.com/trpc-group/trpc-agent-go/releases/tag/v1.13.0)

**Claim** — Choose sequential, parallel or cyclic coordination in Go. **Evidence** — The repository demonstrates chainagent and parallelagent with a shared agent interface and separate cycle workflows. [Guide or source](https://github.com/trpc-group/trpc-agent-go#readme)

**Start** — Compose two agents with parallelagent.WithSubAgents. Consume the event stream through a runner.

**Follow-up** — Match the root module version to its extensions. Give any cycle an explicit termination rule. [Track changes](https://github.com/trpc-group/trpc-agent-go/releases)

### 2025-08-12 · [Deep Agents JS](https://github.com/langchain-ai/deepagentsjs)

Earlier repository · TypeScript · Library · Team

LangChain · [Contributors @christian-bromann, @hntrl, @Palashio](https://github.com/langchain-ai/deepagentsjs/graphs/contributors) · Package credit LangChain

[MIT](https://github.com/langchain-ai/deepagentsjs/blob/main/LICENSE) · Open source · Free code. LangSmith hosting and observability have metered plans. [Terms and pricing](https://www.langchain.com/pricing)

First record [npm 0.0.0](https://registry.npmjs.org/deepagents/0.0.0) · [Repository created 2025-08-04](https://api.github.com/repos/langchain-ai/deepagentsjs) · npm [2026-12-22 · 1.18.0](https://registry.npmjs.org/deepagents/1.18.0)

**Claim** — Bring planning and specialist delegation to TypeScript. **Evidence** — The JavaScript distribution exposes a task tool, a filesystem backend and configurable subagents on LangGraph.js. [Guide or source](https://github.com/langchain-ai/deepagentsjs#readme)

**Start** — `npm install deepagents` · Use createDeepAgent with a subagents list and one read-only researcher, then inspect the final report.

**Follow-up** — Check version-specific parity with Python before relying on the same background controls. [Track changes](https://github.com/langchain-ai/deepagentsjs/releases)

### 2025-08-25 · [Eigent](https://github.com/eigent-ai/eigent)

Earlier repository · Desktop, TypeScript, Python · Visual app · Visual

Eigent AI · CAMEL ecosystem · [Contributors @Wendong-Fan, @Douglasymlai, @fengju0213](https://github.com/eigent-ai/eigent/graphs/contributors)

[Apache-2.0](https://github.com/eigent-ai/eigent/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.0.54-test](https://github.com/eigent-ai/eigent/releases/tag/v0.0.54-test) · [Repository created 2025-07-29](https://api.github.com/repos/eigent-ai/eigent) · GitHub release [2026-12-29 · v1.0.14](https://github.com/eigent-ai/eigent/releases/tag/v1.0.14)

**Claim** — Offer multi-agent delegation in a desktop interface. **Evidence** — Its CAMEL-based Workforce mode assigns parts of a job to workers, then collects their output. [Guide or source](https://github.com/eigent-ai/eigent#readme)

**Start** — Open Workforce in the desktop app or local build. Assign one worker to gather data and one to check references.

**Follow-up** — Inspect file and browser access and distinguish the desktop code from hosted account features. [Track changes](https://github.com/eigent-ai/eigent/releases)

### 2025-09-03 · [EvoAgentX](https://github.com/ANative-Lab/EvoAgentX)

Earlier repository · Python · Research · Research

Yingxu Wang and collaborators · ANative Lab · [Contributors @fangjy6, @bruuuuuceliu, @TedSIWEILIU](https://github.com/ANative-Lab/EvoAgentX/graphs/contributors) · Package credit EvoAgentX Team

[MIT](https://github.com/ANative-Lab/EvoAgentX/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.1.0](https://pypi.org/project/evoagentx/0.1.0/) · [Repository created 2025-04-15](https://api.github.com/repos/ANative-Lab/EvoAgentX) · PyPI [2026-06-28 · 0.1.4](https://pypi.org/project/evoagentx/0.1.4/)

**Claim** — Optimize workflows and compare evolving agent organizations. **Evidence** — The project includes workflow generation, evaluation and a multi-agent debate tutorial with adjustable participants. [Guide or source](https://github.com/ANative-Lab/EvoAgentX/blob/main/docs/tutorial/multi_agent_debate.md)

**Start** — `pip install evoagentx` · Use the debate example, save a baseline and tune on a separate development set.

**Follow-up** — Keep evaluation tasks held out. Track optimization runs and spend as well as the final workflow. [Track changes](https://github.com/ANative-Lab/EvoAgentX/releases)

### 2025-09-04 · [ROMA](https://github.com/sentient-agi/ROMA)

Earlier repository · Python · Research · Research

Salaheddin Alzu’bi, Baran Nama et al. · Sentient · [Contributors @barannama, @salzubi401, @katie-chen2](https://github.com/sentient-agi/ROMA/graphs/contributors)

[Apache-2.0 stated in README](https://github.com/sentient-agi/ROMA#readme) · Verify grant · Free per publisher, verify terms. Model calls, hosting and any connected services are separate.

First record [GitHub release ROMA](https://github.com/sentient-agi/ROMA/releases/tag/ROMA) · [Repository created 2025-05-12](https://api.github.com/repos/sentient-agi/ROMA) · Commit [2026-01-13 · 5de23ec3](https://github.com/sentient-agi/ROMA/commit/5de23ec3cb119b69d4eb4c7f8300c0cb883553cd) · implement logging for error accumulation & circuit breaker states

**Claim** — Recursively split goals, solve leaf tasks and aggregate results. **Evidence** — The beta code models planning and aggregation with DSPy. The January update added error-accumulation and circuit-breaker logging. [Guide or source](https://github.com/sentient-agi/ROMA#readme)

**Start** — Start from a pinned source checkout and invoke the solve example on a task that decomposes into two independent checks.

**Follow-up** — Set a recursion limit. Verify distribution and license files before embedding. The README states Apache 2.0 but a root license was not resolved. [Track changes](https://github.com/sentient-agi/ROMA/commits/main/)

### 2025-09-24 · [AgentScope Java](https://github.com/agentscope-ai/agentscope-java)

Earlier repository · Java · Library · Team

AgentScope · Alibaba community · [Contributors @chickenlj, @AlbumenJ, @Buktal](https://github.com/agentscope-ai/agentscope-java/graphs/contributors)

[Apache-2.0](https://github.com/agentscope-ai/agentscope-java/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.1.0](https://github.com/agentscope-ai/agentscope-java/releases/tag/v0.1.0) · [Repository created 2025-09-23](https://api.github.com/repos/agentscope-ai/agentscope-java) · GitHub release [2026-12-29 · v1.0.13](https://github.com/agentscope-ai/agentscope-java/releases/tag/v1.0.13)

**Release detail** — This is a 1.0 maintenance release with file handling and logging changes. Check the separate 2.x path. [Release notes](https://github.com/agentscope-ai/agentscope-java/releases/tag/v1.0.13)

**Claim** — Use a JVM-native team with event forwarding. **Evidence** — The repository documents agent_spawn and agent_send, alternative ways to define subagents, and propagation of their events. [Guide or source](https://github.com/agentscope-ai/agentscope-java#readme)

**Start** — Use the Java quickstart and add a subagent to the parent’s allowed tools. Subscribe to worker events.

**Follow-up** — Pin a version compatible with the examples. Check runtime-context propagation and cancellation across services. [Track changes](https://github.com/agentscope-ai/agentscope-java/releases)

### 2025-09-27 · [Claude Agent SDK TypeScript](https://github.com/anthropics/claude-agent-sdk-typescript)

Earlier repository · TypeScript · Library · Team

Anthropic · [Contributors @ashwin-ant, @qing-ant, @OctavianGuzu](https://github.com/anthropics/claude-agent-sdk-typescript/graphs/contributors) · Package credit Anthropic

[Anthropic Commercial Terms](https://github.com/anthropics/claude-agent-sdk-typescript#license-and-terms) · Commercial terms · Commercial terms, metered runtime. Claude runtime or plan access is separate. API tokens are metered. [Terms and pricing](https://www.anthropic.com/pricing)

First record [npm 0.0.4](https://registry.npmjs.org/@anthropic-ai%2fclaude-agent-sdk/0.0.4) · [Repository created 2025-09-27](https://api.github.com/repos/anthropics/claude-agent-sdk-typescript) · npm [2026-12-24 · 0.3.358](https://registry.npmjs.org/@anthropic-ai%2fclaude-agent-sdk/0.3.358)

**Claim** — Embed Claude Code’s subagent runtime from Node. **Evidence** — The package exposes programmatic delegation. Its npm license field refers to the README and the latter points to commercial terms. [Guide or source](https://platform.claude.com/docs/en/agent-sdk/subagents)

**Start** — `npm install @anthropic-ai/claude-agent-sdk` · Install the TypeScript SDK and use query with a named agent definition restricted to reading files.

**Follow-up** — Review the service terms. Do not transfer the Python wrapper’s MIT designation to this package. [Track changes](https://github.com/anthropics/claude-agent-sdk-typescript/releases)

### 2025-09-28 · [Claude Agent SDK Python](https://github.com/anthropics/claude-agent-sdk-python)

Earlier repository · Python · Library · Team

Anthropic · [Contributors @qing-ant, @ashwin-ant, @dicksontsai](https://github.com/anthropics/claude-agent-sdk-python/graphs/contributors) · Package credit Anthropic

[MIT for Python wrapper · runtime terms separate](https://github.com/anthropics/claude-agent-sdk-python/blob/main/LICENSE) · Open wrapper · Free wrapper, separate runtime. The bundled CLI and service have separate terms. Claude API use is metered. [Terms and pricing](https://www.anthropic.com/pricing)

First record [PyPI 0.0.23](https://pypi.org/project/claude-agent-sdk/0.0.23/) · [Repository created 2025-06-11](https://api.github.com/repos/anthropics/claude-agent-sdk-python) · PyPI [2026-12-24 · 0.2.205](https://pypi.org/project/claude-agent-sdk/0.2.205/)

**Claim** — Use the Claude Code runtime from a program with task-specific subagents. **Evidence** — The Python wrapper exposes programmatic agents and session forking. The wrapper license and the runtime terms have different scopes. [Guide or source](https://platform.claude.com/docs/en/agent-sdk/subagents)

**Start** — `pip install claude-agent-sdk` · Define specialist AgentDefinition objects in ClaudeAgentOptions.agents, give them limited tools and run query against a disposable folder.

**Follow-up** — Check runtime permissions, service terms and model charges. The Python license does not cover the bundled CLI or imply the same license for TypeScript. [Track changes](https://github.com/anthropics/claude-agent-sdk-python/releases)

### 2025-10-01 · [Microsoft Agent Framework](https://github.com/microsoft/agent-framework)

Earlier repository · Python, .NET · Library · Graph

Microsoft · [Contributors @eavanvalkenburg, @westey-m, @moonbox3](https://github.com/microsoft/agent-framework/graphs/contributors) · Package credit Microsoft

[MIT](https://github.com/microsoft/agent-framework/blob/main/LICENSE) · Open source · Free code. Azure-hosted models and tools are billed separately if selected. [Terms and pricing](https://azure.microsoft.com/en-us/pricing/details/ai-foundry/)

First record [PyPI 1.0.0b251001](https://pypi.org/project/agent-framework/1.0.0b251001/) · [Repository created 2025-04-28](https://api.github.com/repos/microsoft/agent-framework) · PyPI [2026-12-18 · 1.29.0](https://pypi.org/project/agent-framework/1.29.0/)

**Release detail** — AgentLoopMiddleware added control over token, cost and time budgets. [Release notes](https://github.com/microsoft/agent-framework/releases/tag/python-1.29.0)

**Claim** — Bring explicit workflows and agent reasoning into one SDK family. **Evidence** — The 2026 1.0 release follows AutoGen and Semantic Kernel. Its workflow model supports concurrent execution, requests for input and checkpoints. [Guide or source](https://learn.microsoft.com/en-us/agent-framework/migration-guide/from-autogen/)

**Start** — `pip install agent-framework` · Install agent-framework or the Microsoft.Agents.AI packages. Try a two-participant SequentialBuilder and then a concurrent workflow.

**Follow-up** — Move one existing team at a time, testing state, termination and approval behavior. Check which integrations remain in preview. [Track changes](https://github.com/microsoft/agent-framework/releases)

### 2025-10-04 · [Agentic Flow](https://github.com/ruvnet/agentic-flow)

Earlier repository · TypeScript, CLI · Coding tool · Coding

ruvnet · [Contributors @ruvnet, @rwliebs, @adambkovacs](https://github.com/ruvnet/agentic-flow/graphs/contributors) · Package credit ruv

[MIT in npm metadata](https://registry.npmjs.org/agentic-flow) · Verify grant · Free per publisher, verify terms. Budget for the selected coding CLI, model provider and any remote compute.

First record [npm 1.0.0](https://registry.npmjs.org/agentic-flow/1.0.0) · [Repository created 2024-09-02](https://api.github.com/repos/ruvnet/agentic-flow) · npm [2026-11-11 · 3.5.5](https://registry.npmjs.org/agentic-flow/3.5.5)

**Claim** — Combine model routing, agent orchestration and adaptive memory for coding work. **Evidence** — This package has its own release track and an initialization CLI alongside Ruflo. The npm metadata specifies MIT. [Guide or source](https://github.com/ruvnet/agentic-flow#readme)

**Start** — `npm install -g agentic-flow` · Inspect the npm package, then initialize a scratch checkout using npx agentic-flow init and try a single routing decision.

**Follow-up** — Verify the grant in the distributed package and assess routing claims with your own tasks. No root license was returned by GitHub. [Track changes](https://github.com/ruvnet/agentic-flow/releases)

### 2025-10-09 · [Google ADK JS](https://github.com/google/adk-js)

Earlier repository · TypeScript · Library · Graph

Google · [Contributors @kalenkevich, @AmaadMartin, @ScottMansfield](https://github.com/google/adk-js/graphs/contributors) · Package credit Google

[Apache-2.0](https://github.com/google/adk-js/blob/main/LICENSE) · Open source · Free code. Gemini API has free and paid tiers. Cloud deployment may add charges. [Terms and pricing](https://ai.google.dev/gemini-api/docs/pricing)

First record [npm 0.1.0](https://registry.npmjs.org/@google%2fadk/0.1.0) · [Repository created 2025-08-14](https://api.github.com/repos/google/adk-js) · npm [2026-12-18 · 2.7.0](https://registry.npmjs.org/@google%2fadk/2.7.0)

**Release detail** — The TypeScript SDK improved diagnostics when an agent cannot be located and added custom run metadata. [Release notes](https://github.com/google/adk-js/releases/tag/main-v2.7.0)

**Claim** — Use ADK-style delegation and tools from a Node application. **Evidence** — The TypeScript package documents multi-agent orchestration and an independent 2.x release line. [Guide or source](https://github.com/google/adk-js#readme)

**Start** — `npm install @google/adk` · Register two specialists as subAgents, start a runner and inspect emitted events.

**Follow-up** — Check what the parent can do after transfer and which session store the runner uses. [Track changes](https://github.com/google/adk-js/releases)

### 2025-10-14 · [OpenHands Software Agent SDK](https://github.com/OpenHands/software-agent-sdk)

Earlier repository · Python · Library · Coding

OpenHands · All Hands AI and contributors · [Contributors @enyst, @xingyaoww, @neubig](https://github.com/OpenHands/software-agent-sdk/graphs/contributors)

[MIT](https://github.com/OpenHands/software-agent-sdk/blob/main/LICENSE) · Open source · Free code. Hosted OpenHands plans have separate prices. [Terms and pricing](https://openhands.dev/pricing)

First record [PyPI 1.0.0a1](https://pypi.org/project/openhands-sdk/1.0.0a1/) · [Repository created 2025-08-23](https://api.github.com/repos/OpenHands/software-agent-sdk) · PyPI [2026-12-18 · 1.73.1](https://pypi.org/project/openhands-sdk/1.73.1/)

**Release detail** — Cost accounting improved for cached and reasoning tokens. [Release notes](https://github.com/OpenHands/software-agent-sdk/releases/tag/v1.73.1)

**Claim** — Embed coding agents as programmable workers inside a larger service. **Evidence** — The SDK repository includes a standalone file-based subagents example, tools and a separate agent server. [Guide or source](https://github.com/OpenHands/software-agent-sdk/blob/main/examples/01_standalone_sdk/42_file_based_subagents.py)

**Start** — `pip install openhands-sdk` · Install openhands-sdk, follow the standalone example’s companion dependencies and create a read-only reviewer.

**Follow-up** — Test against an isolated workspace. Price remote runtimes separately and check how the agent server handles cancellation. [Track changes](https://github.com/OpenHands/software-agent-sdk/releases)

### 2025-10-24 · [Letta Code](https://github.com/letta-ai/letta-code)

Earlier repository · TypeScript, CLI · Coding tool · Coding

Letta · Charles Packer and contributors · [Contributors @cpacker, @carenthomas, @devanshrj](https://github.com/letta-ai/letta-code/graphs/contributors)

[Apache-2.0](https://github.com/letta-ai/letta-code/blob/main/LICENSE) · Open source · Free code. Hosted Letta services have separate plans. [Terms and pricing](https://docs.letta.com/pricing)

First record [npm 0.1.0](https://registry.npmjs.org/@letta-ai%2fletta-code/0.1.0) · [Repository created 2025-10-25](https://api.github.com/repos/letta-ai/letta-code) · npm [2026-12-30 · 0.34.134](https://registry.npmjs.org/@letta-ai%2fletta-code/0.34.134)

**Claim** — Coordinate agents with persistent identities and memory. **Evidence** — The project documents general-purpose, recall and forked subagents running in the background, plus calls between existing agents. [Guide or source](https://docs.letta.com/letta-code/subagents)

**Start** — `npm install -g @letta-ai/letta-code` · Install @letta-ai/letta-code and try one recall worker and one general-purpose worker on a non-sensitive task.

**Follow-up** — Check the scope of shared memory across restarts. The current CLI repository differs from the earlier Letta server. [Track changes](https://github.com/letta-ai/letta-code/releases)

### 2025-11-06 · [AgentField](https://github.com/Agent-Field/agentfield)

Earlier repository · Python, Go, TypeScript · Library · Runtime

AgentField team · [Contributors @AbirAbbas, @santoshkumarradha, @pcbeingused33](https://github.com/Agent-Field/agentfield/graphs/contributors) · Package credit AgentField Maintainers

[Apache-2.0](https://github.com/Agent-Field/agentfield/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [PyPI 0.1.0](https://pypi.org/project/agentfield/0.1.0/) · [Repository created 2025-11-05](https://api.github.com/repos/Agent-Field/agentfield) · PyPI [2026-11-27 · 0.1.147](https://pypi.org/project/agentfield/0.1.147/)

**Claim** — Operate callable agent capabilities as network services. **Evidence** — The SDK and control plane register agent functions, route calls and record execution across services. [Guide or source](https://github.com/Agent-Field/agentfield#readme)

**Start** — `pip install agentfield` · Start the local control plane and register two reasoners. Invoke one from the other and inspect the execution tree.

**Follow-up** — Test a disconnected worker and duplicate request handling. SDK and control plane versions can differ. [Track changes](https://github.com/Agent-Field/agentfield/releases)

### 2025-11-11 · [Blades](https://github.com/go-kratos/blades)

Earlier repository · Go · Library · Graph

Go Kratos project · [Contributors @tonybase, @shenqidebaozi, @longXboy](https://github.com/go-kratos/blades/graphs/contributors)

[MIT](https://github.com/go-kratos/blades/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.1.0](https://github.com/go-kratos/blades/releases/tag/v0.1.0) · [Repository created 2025-09-15](https://api.github.com/repos/go-kratos/blades) · GitHub release [2026-12-25 · v0.10.0](https://github.com/go-kratos/blades/releases/tag/v0.10.0)

**Release detail** — A modular plugin mechanism bundles reusable agent capabilities. [Release notes](https://github.com/go-kratos/blades/releases/tag/v0.10.0)

**Claim** — Compose agents behind a small, provider-independent Go interface. **Evidence** — The draft design guide describes agent composition in the flow layer. Confirm the implementation against your tag. [Guide or source](https://github.com/go-kratos/blades/blob/main/docs/design-agent-orchestration.md)

**Start** — `go get github.com/go-kratos/blades` · Build two agents using the documented interface and compose them in the prescribed order.

**Follow-up** — Verify event ordering and error propagation when the second stage fails. [Track changes](https://github.com/go-kratos/blades/releases)

### 2025-11-21 · [Google ADK Go](https://github.com/google/adk-go)

Earlier repository · Go · Library · Graph

Google · [Contributors @baptmont, @wolo-lab, @dpasiukevich](https://github.com/google/adk-go/graphs/contributors)

[Apache-2.0](https://github.com/google/adk-go/blob/main/LICENSE) · Open source · Free code. Gemini API has free and paid tiers. Cloud deployment may add charges. [Terms and pricing](https://ai.google.dev/gemini-api/docs/pricing)

First record [GitHub release v0.2.0](https://github.com/google/adk-go/releases/tag/v0.2.0) · [Repository created 2025-05-05](https://api.github.com/repos/google/adk-go) · GitHub release [2026-12-18 · v2.11.0](https://github.com/google/adk-go/releases/tag/v2.11.0)

**Release detail** — The release added duration and call-count measurements for tools, agents and workflows. [Release notes](https://github.com/google/adk-go/releases/tag/v2.11.0)

**Claim** — Build typed agent hierarchies and workflow agents inside Go services. **Evidence** — The Go SDK publishes separate v2 releases, runnable examples and code-defined workflow composition. [Guide or source](https://github.com/google/adk-go#readme)

**Start** — Use the quickstart’s Go module path. Build two specialist agents and compose a parallel workflow agent.

**Follow-up** — Check Go-specific session persistence and cancellation. Python callbacks do not establish Go support. [Track changes](https://github.com/google/adk-go/releases)

### 2025-11-30 · [ADK Rust](https://github.com/zavora-ai/adk-rust)

Earlier repository · Rust · Library · Graph

Zavora AI · community port · [Contributors @jkmaina, @joseph-wortmann, @dux-web](https://github.com/zavora-ai/adk-rust/graphs/contributors)

[Apache-2.0](https://github.com/zavora-ai/adk-rust/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [Cargo 0.1.0](https://crates.io/api/v1/crates/adk-rust/0.1.0) · [Repository created 2025-11-23](https://api.github.com/repos/zavora-ai/adk-rust) · Cargo [2026-12-23 · 3.1.0](https://crates.io/api/v1/crates/adk-rust/3.1.0)

**Claim** — Offer ADK-style team and workflow primitives for Rust services. **Evidence** — The project provides multi-agent guidance, portable team definitions and examples of delegation and handoff. [Guide or source](https://github.com/zavora-ai/adk-rust/blob/main/docs/official_docs/agents/multi-agent.md)

**Start** — `cargo add adk-rust` · Use the adk-rust crate and reproduce the multi-agent guide’s simplest transfer with two roles.

**Follow-up** — This is a community implementation. Validate compatibility against the provider and tools you need. [Track changes](https://github.com/zavora-ai/adk-rust/releases)

### 2025-12-15 · [Swarm Tools](https://github.com/joelhooks/swarm-tools)

Earlier repository · TypeScript, CLI · Coding tool · Coding

Joel Hooks and contributors · [Contributors @joelhooks, @PKief, @bangedorrunt](https://github.com/joelhooks/swarm-tools/graphs/contributors)

[MIT stated in README](https://github.com/joelhooks/swarm-tools#readme) · Verify grant · Free per publisher, verify terms. Budget for the selected coding CLI, model provider and any remote compute.

First record [GitHub release opencode-swarm-plugin@0.23.0](https://github.com/joelhooks/swarm-tools/releases/tag/opencode-swarm-plugin%400.23.0) · [Repository created 2025-12-08](https://api.github.com/repos/joelhooks/swarm-tools) · GitHub release [2026-02-06 · swarm-mail@1.11.2](https://github.com/joelhooks/swarm-tools/releases/tag/swarm-mail%401.11.2)

**Claim** — Coordinate coding sessions through durable messages and file reservations. **Evidence** — The project publishes Swarm Mail, locks and checkpoint primitives. Its release history includes a 2026 swarm-mail update. [Guide or source](https://github.com/joelhooks/swarm-tools#readme)

**Start** — The README uses opencode-swarm-plugin, followed by swarm setup, swarm doctor and swarm init in a test repository.

**Follow-up** — This differs from ZaxbyHub’s plugin. Confirm the MIT statement against the package you deploy and check stale lock recovery. [Track changes](https://github.com/joelhooks/swarm-tools/releases)

### 2025-12-16 · [Swarm for Swift](https://github.com/christopherkarani/Swarm)

Earlier repository · Swift · Library · Graph

Christopher Karani · [Contributors @christopherkarani, @objectiveous](https://github.com/christopherkarani/Swarm/graphs/contributors)

[MIT](https://github.com/christopherkarani/Swarm/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release release](https://github.com/christopherkarani/Swarm/releases/tag/release) · [Repository created 2025-12-12](https://api.github.com/repos/christopherkarani/Swarm) · GitHub release [2026-09-26 · 0.6.6](https://github.com/christopherkarani/Swarm/releases/tag/0.6.6)

**Release detail** — The release added cancellable network voice adapters. [Release notes](https://github.com/christopherkarani/Swarm/releases/tag/0.6.6)

**Claim** — Build typed agent workflows on Apple platforms. **Evidence** — The package includes MultiAgentPipeline examples with sequential and parallel stages and recovery, plus an offline demo. [Guide or source](https://github.com/christopherkarani/Swarm#readme)

**Start** — Add the repository via Swift Package Manager and start from Examples/MultiAgentPipeline.

**Follow-up** — Try the deterministic demo before relying on on-device model availability and OS-specific entitlements. [Track changes](https://github.com/christopherkarani/Swarm/releases)

### 2025-12-19 · [Claude Code agent teams](https://github.com/anthropics/claude-code)

Earlier repository · Proprietary CLI · Coding tool · Coding

Anthropic · [Contributors @poteat, @bcherny, @ant-kurt](https://github.com/anthropics/claude-code/graphs/contributors)

[Proprietary · Claude terms](https://code.claude.com/docs/en/legal-and-compliance) · Commercial terms · Eligible plan or metered use. Claude runtime or plan access is separate. API tokens are metered. [Terms and pricing](https://www.anthropic.com/pricing)

First record [GitHub release v2.0.73](https://github.com/anthropics/claude-code/releases/tag/v2.0.73) · [Repository created 2025-02-22](https://api.github.com/repos/anthropics/claude-code) · GitHub release [2026-12-24 · v2.1.358](https://github.com/anthropics/claude-code/releases/tag/v2.1.358)

**Claim** — Run full sessions that share tasks and message teammates directly. **Evidence** — Documented experimental agent teams use a shared task list and separate contexts. Resumption and shutdown limitations remain. [Guide or source](https://code.claude.com/docs/en/agent-teams)

**Start** — With eligible access, enable CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 and ask the lead to start two readers plus a reviewer.

**Follow-up** — Check the installed CLI’s changelog before use. Budget each teammate separately and close the team after review. [Track changes](https://github.com/anthropics/claude-code/releases)

### 2025-12-22 · [MiroFish](https://github.com/666ghj/MiroFish)

Earlier repository · Python, web UI · Research · Research

666ghj · MiroFish contributors · [Contributors @666ghj, @Ghostubborn, @chinhkrb113](https://github.com/666ghj/MiroFish/graphs/contributors)

[AGPL-3.0](https://github.com/666ghj/MiroFish/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.1.0](https://github.com/666ghj/MiroFish/releases/tag/v0.1.0) · [Repository created 2025-11-26](https://api.github.com/repos/666ghj/MiroFish) · GitHub release [2026-03-07 · v0.1.2](https://github.com/666ghj/MiroFish/releases/tag/v0.1.2)

**Claim** — Generate simulated social responses to a seed document or scenario. **Evidence** — The repository links a knowledge graph, simulated agents, a social environment and report generation. It supplies a complete application. [Guide or source](https://github.com/666ghj/MiroFish#readme)

**Start** — Configure the backend with a harmless synthetic input and run the local development UI. Review the simulated interactions before the report.

**Follow-up** — Treat the report as scenario exploration. Validate against held-out outcomes before attributing predictive value. Review AGPL obligations. [Track changes](https://github.com/666ghj/MiroFish/releases)

### 2025-12-25 · [Shannon](https://github.com/Kocoro-lab/Shannon)

Earlier repository · Go, Rust, Python · Runtime · Runtime

Kocoro Lab · [Contributors @Awakehsh, @waylandzhang, @RheagalFire](https://github.com/Kocoro-lab/Shannon/graphs/contributors)

[MIT](https://github.com/Kocoro-lab/Shannon/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.1.0](https://github.com/Kocoro-lab/Shannon/releases/tag/v0.1.0) · [Repository created 2025-08-29](https://api.github.com/repos/Kocoro-lab/Shannon) · GitHub release [2026-06-02 · v0.5.1](https://github.com/Kocoro-lab/Shannon/releases/tag/v0.5.1)

**Claim** — Control long-running multi-agent jobs with budgets and durable execution. **Evidence** — The system documents multiple execution strategies, human approvals, a Python client and execution replay. [Guide or source](https://github.com/Kocoro-lab/Shannon#readme)

**Start** — Run its local stack and submit a small research job with the Shannon SDK and a strict budget.

**Follow-up** — Check the operational cost of its services and replay a job stopped at an approval gate. [Track changes](https://github.com/Kocoro-lab/Shannon/releases)

### 2026-01-02 · [OWL](https://github.com/camel-ai/owl)

Earlier repository · Python · Research · Research

Mengkang Hu, Yuhang Zhou, Wendong Fan et al. · CAMEL-AI · [Contributors @Wendong-Fan, @Aaron617, @zjrwtx](https://github.com/camel-ai/owl/graphs/contributors)

[Apache-2.0 stated in README](https://github.com/camel-ai/owl#readme) · Verify grant · Free per publisher, verify terms. Model calls, hosting and any connected services are separate.

First record [First 2026 commit 77cb396](https://github.com/camel-ai/owl/commit/77cb396be3ce14f3a9a82045815a8ed43a1621b1) · [Repository created 2025-03-03](https://api.github.com/repos/camel-ai/owl) · Commit [2026-03-18 · 83c5c37e](https://github.com/camel-ai/owl/commit/83c5c37e05bf48632d8c552d36675c3434bc3e3c) · Add run_gemini.py (#599)

**Claim** — Coordinate a tool-using workforce on open-ended information tasks. **Evidence** — The authors reported 69.09 on GAIA in April 2025 and linked a reproduction branch. In 2026 the code gained a Gemini runner. [Guide or source](https://github.com/camel-ai/owl/tree/gaia69)

**Start** — Use a pinned checkout and inspect the Workforce configuration in the example runner. Start with a small public task subset.

**Follow-up** — Recheck backend versions, task split and tool availability before comparing scores. Verify the README license statement before redistribution. [Track changes](https://github.com/camel-ai/owl/commits/main/)

### 2026-01-05 · [Agent Relay](https://github.com/AgentWorkforce/relay)

Earlier repository · TypeScript, CLI · Interop · Protocol

AgentWorkforce · [Contributors @khaliqgant, @willwashburn, @miyaontherelay](https://github.com/AgentWorkforce/relay/graphs/contributors)

[Apache-2.0](https://github.com/AgentWorkforce/relay/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v1.2.3](https://github.com/AgentWorkforce/relay/releases/tag/v1.2.3) · [Repository created 2025-12-17](https://api.github.com/repos/AgentWorkforce/relay) · GitHub release [2026-12-30 · v18.27.0](https://github.com/AgentWorkforce/relay/releases/tag/v18.27.0)

**Claim** — Connect existing coding agents through channels and direct messages. **Evidence** — The project implements shared channels, threads, files and events across machines. Agents still need their own decision logic. [Guide or source](https://github.com/AgentWorkforce/relay#readme)

**Start** — Initialize agent-relay in a disposable workspace, join two clients to one channel and exchange a task acknowledgment.

**Follow-up** — Verify message delivery after restart and review local versus hosted synchronization settings. [Track changes](https://github.com/AgentWorkforce/relay/releases)

### 2026-01-22 · [Gas Town](https://github.com/gastownhall/gastown)

Earlier repository · Go, CLI · Coding tool · Coding

Steve Yegge · Gas Town maintainers · [Contributors @steveyegge, @julianknutsen, @Thalia-geraghty](https://github.com/gastownhall/gastown/graphs/contributors)

[MIT](https://github.com/gastownhall/gastown/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [GitHub release v0.5.0](https://github.com/gastownhall/gastown/releases/tag/v0.5.0) · [Repository created 2025-12-16](https://api.github.com/repos/gastownhall/gastown) · GitHub release [2026-06-06 · v1.2.1](https://github.com/gastownhall/gastown/releases/tag/v1.2.1)

**Release detail** — The project supplied binaries across Linux, Windows and both Mac processor families. [Release notes](https://github.com/gastownhall/gastown/releases/tag/v1.2.1)

**Claim** — Persist assignments across multiple coding sessions and repository worktrees. **Evidence** — The Mayor coordinates workers and tracked units of work. The project now recommends the Gastown pack in Gas City. [Guide or source](https://github.com/gastownhall/gastown#readme)

**Start** — For an existing installation, add a test repository using gt rig add. For a new one, initialize Gas City with the gastown template.

**Follow-up** — New features and fixes land in Gas City first according to the project. Check migration of open work before upgrading. [Track changes](https://github.com/gastownhall/gastown/releases)

### 2026-01-23 · [CLI Agent Orchestrator](https://github.com/awslabs/cli-agent-orchestrator)

Earlier repository · Python, CLI · Coding tool · Coding

AWS Labs · [Contributors @fanhongy, @tedswinyar, @haofeif](https://github.com/awslabs/cli-agent-orchestrator/graphs/contributors)

[Apache-2.0](https://github.com/awslabs/cli-agent-orchestrator/blob/main/LICENSE) · Open source · Free code. Bedrock is metered if selected. Local model options depend on the adapter. [Terms and pricing](https://aws.amazon.com/bedrock/pricing/)

First record [GitHub release v1.0.0](https://github.com/awslabs/cli-agent-orchestrator/releases/tag/v1.0.0) · [Repository created 2025-07-29](https://api.github.com/repos/awslabs/cli-agent-orchestrator) · GitHub release [2026-12-28 · v2.8.0](https://github.com/awslabs/cli-agent-orchestrator/releases/tag/v2.8.0)

**Claim** — Let a supervisor coordinate existing terminal-based coding agents. **Evidence** — CAO supplies supervisor profiles and a server for managing separate CLI sessions and communication. [Guide or source](https://github.com/awslabs/cli-agent-orchestrator#readme)

**Start** — Follow the repository’s uv install instructions, run cao install code_supervisor and launch the profile with cao launch --agents code_supervisor.

**Follow-up** — Verify the installation source, terminal dependencies and cleanup when a child session exits unexpectedly. [Track changes](https://github.com/awslabs/cli-agent-orchestrator/releases)

### 2026-02-05 · [Laravel AI SDK](https://github.com/laravel/ai)

Earlier repository · PHP · Library · Team

Taylor Otwell · Laravel · [Contributors @pushpak1300, @taylorotwell, @sulimanbenhalim](https://github.com/laravel/ai/graphs/contributors)

[MIT](https://github.com/laravel/ai/blob/1.x/LICENSE.md) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v0.1.1](https://github.com/laravel/ai/releases/tag/v0.1.1) · [Repository created 2025-12-17](https://api.github.com/repos/laravel/ai) · GitHub release [2026-12-21 · v1.7.0](https://github.com/laravel/ai/releases/tag/v1.7.0)

**Claim** — Let a PHP agent call another agent as a tool. **Evidence** — The SDK contains an AgentTool implementation. It fits bounded delegation within a Laravel application. [Guide or source](https://github.com/laravel/ai/blob/1.x/src/Tools/AgentTool.php)

**Start** — `composer require laravel/ai` · Add laravel/ai through Composer. Wrap one specialist in AgentTool and expose it to the coordinating agent.

**Follow-up** — Keep track of the parent’s request timeout and run longer work through the queue. [Track changes](https://github.com/laravel/ai/releases)

### 2026-02-27 · [Agent Swarm](https://github.com/desplega-ai/agent-swarm)

Earlier repository · TypeScript, Docker · Coding tool · Coding

Desplega Labs · [Contributors @tarasyarema, @ZedingZhang, @fuvidani](https://github.com/desplega-ai/agent-swarm/graphs/contributors)

[MIT](https://github.com/desplega-ai/agent-swarm/blob/main/LICENSE) · Open source · Free code. Budget for the selected coding CLI, model provider and any remote compute.

First record [GitHub release v0.1.0](https://github.com/desplega-ai/agent-swarm/releases/tag/v0.1.0) · [Repository created 2025-12-19](https://api.github.com/repos/desplega-ai/agent-swarm) · GitHub release [2026-12-31 · v2.25.4](https://github.com/desplega-ai/agent-swarm/releases/tag/v2.25.4)

**Claim** — Give a lead agent a persistent pool of workers for incoming work. **Evidence** — The project documents isolated workers, durable workflows, parallel foreach steps and human approval gates. [Guide or source](https://github.com/desplega-ai/agent-swarm#readme)

**Start** — Use the example Docker Compose file, add a lead and one worker, and submit a local task before connecting external inboxes.

**Follow-up** — Check queue recovery, retained task memory and approval behavior. This project is unrelated to OpenAI Swarm. [Track changes](https://github.com/desplega-ai/agent-swarm/releases)

### 2026-03-12 · [Hermes Agent](https://github.com/NousResearch/hermes-agent)

Earlier repository · Python, CLI · Runtime · Runtime

Nous Research · [Contributors @teknium1, @kshitijk4poor, @c2h5oh](https://github.com/NousResearch/hermes-agent/graphs/contributors)

[MIT](https://github.com/NousResearch/hermes-agent/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v2026.3.12](https://github.com/NousResearch/hermes-agent/releases/tag/v2026.3.12) · [Repository created 2025-07-22](https://api.github.com/repos/NousResearch/hermes-agent) · GitHub release [2026-12-28 · v1.1.2](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.2)

**Claim** — Give a persistent assistant parallel helpers with isolated contexts. **Evidence** — Its delegation interface allows a parent to spawn subagents with configurable providers, models and limits. [Guide or source](https://github.com/NousResearch/hermes-agent#readme)

**Start** — Use the project’s current installer, choose a model with hermes model and ask for two independent, read-only summaries.

**Follow-up** — Follow GitHub release instructions for this project. Inspect whether tools and private memory propagate into delegated work. [Track changes](https://github.com/NousResearch/hermes-agent/releases)

### 2026-03-29 · [Jido](https://github.com/agentjido/jido)

Earlier repository · Elixir · Library · Runtime

Jido project · Mike Hostetler and contributors · [Contributors @mikehostetler, @nshkrdotcom, @icostan](https://github.com/agentjido/jido/graphs/contributors)

[Apache-2.0](https://github.com/agentjido/jido/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v2.2.0](https://github.com/agentjido/jido/releases/tag/v2.2.0) · [Repository created 2024-12-16](https://api.github.com/repos/agentjido/jido) · GitHub release [2026-12-19 · v2.4.1](https://github.com/agentjido/jido/releases/tag/v2.4.1)

**Release detail** — The 2.x patch updated dependency compatibility. The default branch also describes migration to 3.x. [Release notes](https://github.com/agentjido/jido/releases/tag/v2.4.1)

**Claim** — Run communicating agents as processes on the BEAM. **Evidence** — The project demonstrates workflow handoffs and durable execution. Version 2.x uses a separate jido_ai package. The v3 line integrates these capabilities. [Guide or source](https://github.com/agentjido/jido/blob/main/examples/03_flow_execution/03_10_handoff/README.md)

**Start** — For 2.x add jido and jido_ai via Mix. Start two supervised agents and send a handoff signal.

**Follow-up** — Restart a worker and verify message handling, parent state and duplicate suppression. [Track changes](https://github.com/agentjido/jido/releases)

### 2026-04-07 · [tRPC-Agent-Python](https://github.com/trpc-group/trpc-agent-python)

Earlier repository · Python · Library · Team

Tencent · tRPC community · [Contributors @raychen911, @weimch, @CongkeChen](https://github.com/trpc-group/trpc-agent-python/graphs/contributors)

[Apache-2.0 · third-party exceptions](https://github.com/trpc-group/trpc-agent-python/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v1.1.0](https://github.com/trpc-group/trpc-agent-python/releases/tag/v1.1.0) · [Repository created 2025-12-16](https://api.github.com/repos/trpc-group/trpc-agent-python) · GitHub release [2026-12-22 · v1.2.5](https://github.com/trpc-group/trpc-agent-python/releases/tag/v1.2.5)

**Claim** — Run a lead agent with an explicit team of workers. **Evidence** — The Python implementation has its own team module, documentation and runnable example. [Guide or source](https://github.com/trpc-group/trpc-agent-python/blob/main/examples/team/README.md)

**Start** — Start with examples/team, define roles with separate tools and process a single request.

**Follow-up** — Check Python event names and the Python release line before reusing Go middleware. [Track changes](https://github.com/trpc-group/trpc-agent-python/releases)

### 2026-06-25 · [DeerFlow 2](https://github.com/bytedance/deer-flow)

Earlier repository · Python, TypeScript · Runtime · Team

ByteDance · [Contributors @MagicCube, @WillemJiang, @hetaoBackend](https://github.com/bytedance/deer-flow/graphs/contributors)

[MIT](https://github.com/bytedance/deer-flow/blob/main/LICENSE) · Open source · Free code. Model calls, hosting and any connected services are separate.

First record [GitHub release v2.0.0](https://github.com/bytedance/deer-flow/releases/tag/v2.0.0) · [Repository created 2025-05-07](https://api.github.com/repos/bytedance/deer-flow) · GitHub release [2026-11-04 · v2.2.0](https://github.com/bytedance/deer-flow/releases/tag/v2.2.0)

**Claim** — Give a long-running lead agent memory, files, sandboxes and subagents. **Evidence** — Version 2 is a rewrite of the earlier deep research project. Its guide documents parallel delegation and a bounded worker pool. [Guide or source](https://github.com/bytedance/deer-flow/blob/main/docs/guide/subagents.md)

**Start** — Start with make setup in a checkout, select a sandbox backend and enable subagents for a small research task.

**Follow-up** — Compare file visibility and cancellation behavior across workers. Version 1 integrations need review. [Track changes](https://github.com/bytedance/deer-flow/releases)

### 2026-09-01 · [Microsoft Agent Framework for Go](https://github.com/microsoft/agent-framework-go)

Earlier repository · Go · Library · Graph

Microsoft · [Contributors @qmuntal, @PratikDhanave, @michelle-clayton-work](https://github.com/microsoft/agent-framework-go/graphs/contributors)

[MIT](https://github.com/microsoft/agent-framework-go/blob/main/LICENSE) · Open source · Free code. Azure-hosted models and tools are billed separately if selected. [Terms and pricing](https://azure.microsoft.com/en-us/pricing/details/ai-foundry/)

First record [GitHub release v0.1.0](https://github.com/microsoft/agent-framework-go/releases/tag/v0.1.0) · [Repository created 2025-10-24](https://api.github.com/repos/microsoft/agent-framework-go) · Preview [2026-12-10 · v0.4.0](https://github.com/microsoft/agent-framework-go/releases/tag/v0.4.0)

**Release detail** — The Go preview introduced middleware scoped to a run, provider call or local function. [Release notes](https://github.com/microsoft/agent-framework-go/releases/tag/v0.4.0)

**Claim** — Offer Go-native workflow composition in the Microsoft family. **Evidence** — A separate 0.x module supplies workflow executors, in-process examples and integration samples. [Guide or source](https://github.com/microsoft/agent-framework-go/blob/main/workflow/examples_test.go)

**Start** — Start from workflow/examples_test.go and connect two local executors before wiring an external model.

**Follow-up** — Treat this port as a separate release train. Check required integrations against the Go API. [Track changes](https://github.com/microsoft/agent-framework-go/releases)
