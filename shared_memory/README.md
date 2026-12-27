# Shared Memory: project instance

> The communication bus between all agents. Copy this whole folder into each new project.
> The JSON shape of every artifact is in `Shared_memory_structure.md`.

## Folder structure

Files marked with * are created when the agent first runs. The others are blank templates.

| Path | Written by | Holds |
| :--- | :--- | :--- |
| `temporary_project_context.md` | `@PM` | The idea, before planning is finished |
| `final_project_context.md` | `@PM` | The agreed plan. Changed only when the user says yes |
| `prd/PRD.md` | `@PM` | Features and acceptance criteria |
| `architecture/ARCHITECTURE.md` | `@ARCH` | APIs, database and system design |
| `architecture/PROJECT_STRUCTURE.md` * | `@STRUCTURE` | Folder tree and import rules |
| `design/CLIENT_DESIGN.md` * | the client | Answers to `client_design.md` |
| `design/REFERENCE_BRIEF.md` * | `@REFERENCE` | Sites the client likes and the agreed mix |
| `design/DESIGN_SYSTEM.md` | `@DESIGN` | Components, states and user flows |
| `design/ADAPTIVE_SPEC.json` * | `@ADAPTIVE` | Style, shade ladders, contrasty and tonal themes |
| `design/TYPOGRAPHY.md` * | `@TYPO` | Fonts, links and type scale |
| `design/ASSET_MANIFEST.md` | `@ASSETS` | Every image, video and icon, with its license |
| `design/design_history.json` * | `rapid-randomizer` | Past design choices, so nothing repeats |
| `frontend/SPATIAL_PLAN.md` * | `@SPATIAL` | Layout plan in symbols and audit results |
| `frontend/VISUAL_SPEC.md` * | `@VISUAL` | Hierarchy, tokens and visual audit |
| `frontend/MOTION_SPEC.md` * | `@MOTION` | Animation plan |
| `frontend/FRONTEND.md` * | `@FE` | Components, routes and state |
| `frontend/COPY.md` * | `@COPY` | Finished text for the interface |
| `backend/BACKEND.md` * | `@BE` | Modules, routes and migrations |
| `security/SECURITY_AUDIT.md` | `@SEC` | Security findings |
| `compliance/COMPLIANCE.md` | `@ETHICS` | Privacy and compliance findings |
| `tests/QA_REPORT.md` | `@QA` | Feature test results |
| `tests/E2E_REPORT.md` * | `@TESTER` | Full end-to-end test results |
| `deployment/DEPLOY_LOG.md` | `@OPS` | Deployments and rollback plan |
| `logs/risk_report.md` | `@GUARD` | Risks found before building |
| `logs/ANALYTICS.md` * | `@DATA` | Findings after launch |
| `logs/INCIDENTS.md` * | `@DEBUGGER`, `@REPAIR` | Bugs, causes and fixes |

## Rules

1. **After every agent session,** save its output to the path above.
2. **Before starting an agent,** give it the files it reads (see the permissions table in `Shared_memory_structure.md`).
3. **Never delete.** Add to files or create new versions.
4. **Gates stop the pipeline** when `@SEC` or `@ETHICS` has `approval_status: false`, when `@QA` or `@TESTER` is not `PASS`, or when the `@ASSETS` release check has not passed.
