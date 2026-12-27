# Shared Memory Structure (Blackboard)

> **Communication bus between all 23 agents (including `@STRUCTURE`, `@REFERENCE` + `@ADAPTIVE` + `@TYPO` + `@ASSETS` under `@DESIGN`, `@SPATIAL` + `@VISUAL` + `@MOTION` under `@FE`, `@TESTER`, and `@COPY`).**
> Every agent reads/writes structured JSON to this blackboard. No free-text passing.

---

## Schema

```json
{
  "shared_memory": {
    "project_id": "",
    "project_name": "",
    "created_at": "",
    "last_updated": "",

    "artifacts": {

      "project_context": {
        "status": "TEMPORARY | FINALIZED | OMNIPRESENT",
        "owner": "@PM",
        "context_doc_path": "shared_memory/final_project_context.md",
        "user_approved_updates": true,
        "version": 1
      },

      "prd": {
        "status": "DRAFT | FINALIZED | REVISION_REQUIRED",
        "owner": "@PM",
        "feature_name": "",
        "user_stories": [
          {
            "id": "US-001",
            "as_a": "",
            "i_want": "",
            "so_that": "",
            "acceptance_criteria": [],
            "priority": "P0 | P1 | P2 | P3"
          }
        ],
        "task_flow": [],
        "constraints": [],
        "non_functional_requirements": [],
        "version": 1
      },

      "architecture": {
        "status": "DRAFT | APPROVED | REVISION_REQUIRED",
        "owner": "@ARCH",
        "system_type": "",
        "architecture_diagram": "",
        "microservices": [
          {
            "name": "",
            "responsibility": "",
            "tech_stack": "",
            "port": ""
          }
        ],
        "api_contracts": [
          {
            "method": "GET | POST | PUT | DELETE | PATCH",
            "path": "",
            "request_body": {},
            "response_body": {},
            "auth_required": true,
            "rate_limited": true
          }
        ],
        "db_schema": {
          "engine": "",
          "tables": [
            {
              "name": "",
              "columns": [],
              "indexes": [],
              "relations": []
            }
          ]
        },
        "failure_points": [],
        "scaling_plan": "",
        "version": 1
      },

      "design": {
        "status": "DRAFT | APPROVED | REVISION_REQUIRED",
        "owner": "@DESIGN",
        "design_system": {
          "colors": {
            "primary": "",
            "secondary": "",
            "accent": "",
            "background": "",
            "surface": "",
            "error": "",
            "success": "",
            "warning": ""
          },
          "typography": {
            "font_family": "",
            "heading_sizes": {},
            "body_sizes": {}
          },
          "spacing": {
            "unit": "",
            "scale": []
          },
          "border_radius": {}
        },
        "components": [
          {
            "component_name": "",
            "states": ["default", "hover", "active", "disabled", "loading", "error", "empty"],
            "props": [],
            "accessibility": [],
            "ag_ui_role": "static | event_consumer | tool_handler | hitl_control | generative_renderer | activity_display",
            "interaction_triggers": [
              {
                "event": "click | drag | submit | etc",
                "action": "approveWorkflowStep | updateKanbanBoard | etc",
                "payload_schema": {}
              }
            ],
            "responsive_behavior": ""
          }
        ],
        "user_flows": [
          {
            "flow_name": "",
            "steps": [],
            "entry_point": "",
            "exit_point": ""
          }
        ],
        "version": 1
      },

      "project_structure": {
        "status": "DRAFT | APPROVED",
        "owner": "@STRUCTURE",
        "understood_as": "",
        "repo_layout": "",
        "architecture_pattern": "",
        "folder_grouping": "",
        "tree": [],
        "dependency_rules": [],
        "file_placement_map": [],
        "version": 1
      },

      "reference_brief": {
        "status": "DRAFT | AWAITING_USER | APPROVED",
        "owner": "@REFERENCE",
        "parent_agent": "@DESIGN",
        "brief_path": "shared_memory/design/REFERENCE_BRIEF.md",
        "references": [
          {
            "url": "",
            "visited": false,
            "evidence": "script | browser | user_screenshot | not_seen",
            "user_likes": "",
            "traits": {}
          }
        ],
        "avoid": [],
        "shared_traits": [],
        "lead_reference": "",
        "trait_owners": [{ "trait": "", "owner": "", "decision": "", "reason": "" }],
        "left_out": [{ "trait": "", "from": "", "reason": "" }],
        "randomizer_locks": {},
        "changed_from_lead": [],
        "user_approved": false,
        "version": 1
      },

      "design_history": {
        "description": "Rolling anti-repetition ledger managed by rapid-randomizer/scripts/roll_variant.py (also mirrored to shared_memory/design/design_history.json).",
        "owner": "@DESIGN",
        "window_size": 2,
        "entries": [
          {
            "seed": "",
            "scope": "project | page | section",
            "style_blend": "",
            "typo_archetype": "",
            "hero": "",
            "macro_layout": "",
            "section_structure": "",
            "card_treatment": "",
            "motion_signature": "",
            "display_font": "",
            "locked": []
          }
        ]
      },

      "adaptive_design_spec": {
        "status": "DRAFT | APPROVED | REVISION_REQUIRED",
        "owner": "@ADAPTIVE",
        "parent_agent": "@DESIGN",
        "design_rationale": {
          "selected_style_blend": "",
          "selected_layout_pattern": "",
          "why_it_fits_context": ""
        },
        "color_tokens": {
          "seed_palettes_50_900": {},
          "recommended_mode": "contrasty | tonal_shades",
          "client_choice": "contrasty | tonal_shades",
          "contrasty_theme": {
            "background_primary": "",
            "surface_card": "",
            "surface_hover": "",
            "border_subtle": "",
            "text_primary": "",
            "text_secondary": "",
            "brand_primary": "",
            "on_primary": "",
            "brand_secondary_tint": "",
            "on_secondary_tint": "",
            "brand_accent": ""
          },
          "tonal_shades_theme": {
            "background_primary": "",
            "surface_card": "",
            "surface_hover": "",
            "border_subtle": "",
            "text_primary": "",
            "text_secondary": "",
            "brand_primary": "",
            "on_primary": "",
            "brand_secondary_tint": "",
            "on_secondary_tint": "",
            "brand_accent": ""
          },
          "wcag_adjustments": [],
          "wcag_contrast_verified": false
        },
        "layout_specifications": {},
        "component_blueprint": [],
        "production_code": "",
        "version": 1
      },

      "typography_spec": {
        "status": "DRAFT | APPROVED | REVISION_REQUIRED",
        "owner": "@TYPO",
        "parent_agent": "@DESIGN",
        "archetype": "",
        "randomization_seed": "",
        "fonts": {
          "display": "",
          "body": "",
          "mono": ""
        },
        "cdn_links": [],
        "css_tokens": "",
        "fluid_scale_ratio": "",
        "license_verified": false,
        "version": 1
      },

      "asset_manifest": {
        "status": "ASKING | COLLECTING | READY | BLOCKED",
        "owner": "@ASSETS",
        "parent_agent": "@DESIGN",
        "manifest_path": "shared_memory/design/ASSET_MANIFEST.md",
        "assets": [
          {
            "id": "A1",
            "slot": "",
            "job": "product | proof | explain | people | mood",
            "type": "image | video | logo | icon | illustration | animation | 3d | audio | embed",
            "priority": "must | should | nice",
            "aspect_ratio": "",
            "focal_point": "",
            "origin": "user | stock | generated | none",
            "source_url": "",
            "license": "",
            "credit_required": "",
            "consent": "yes | no | not_needed | unknown",
            "file_path": "",
            "alt": "",
            "fallback": "",
            "status": "AWAITING_USER | RECEIVED | CLEARED | REJECTED | NOT_USED"
          }
        ],
        "release_check_passed": false,
        "version": 1
      },

      "spatial_plan": {
        "status": "DRAFT | APPROVED | REVISION_REQUIRED",
        "owner": "@SPATIAL",
        "parent_agent": "@FE",
        "density": "normal | dense",
        "scope": "S2-S3 | S1-S5 | S1-S7",
        "cos_plan": {
          "S1_TREE": [],
          "S2_GAPS": [],
          "S3_LADDER": [],
          "S4_BOXES": [],
          "S5_ALIGN": [],
          "S6_REFLOW": [],
          "S7_DEPTH": []
        },
        "audit_findings": [],
        "hard_failures": 0,
        "rendered": false,
        "approval_status": false,
        "version": 1
      },

      "visual_spec": {
        "status": "DRAFT | APPROVED | REVISION_REQUIRED",
        "owner": "@VISUAL",
        "parent_agent": "@FE",
        "brief": {
          "feature": "",
          "main_job": "",
          "personality": "",
          "density": "normal | dense"
        },
        "hierarchy": {
          "P1": "",
          "P2": [],
          "P3": [],
          "primary_action": ""
        },
        "tokens_css": "",
        "visual_audit": [],
        "broken_defaults": [],
        "approval_status": false,
        "version": 1
      },

      "motion_spec": {
        "status": "DRAFT | APPROVED | REVISION_REQUIRED",
        "owner": "@MOTION",
        "parent_agent": "@FE",
        "motion_library": "motion/react | css-only | framer-motion",
        "motion_ai_installed": false,
        "motion_plan": [],
        "perf_notes": "",
        "approval_status": false,
        "version": 1
      },

      "frontend": {
        "status": "IN_PROGRESS | COMPLETE | REVISION_REQUIRED",
        "owner": "@FE",
        "framework": "",
        "components": [
          {
            "name": "",
            "code_path": "",
            "dependencies": [],
            "ag_ui_role": "static | event_consumer | tool_handler | hitl_control | generative_renderer | activity_display",
            "test_status": "PASS | FAIL | UNTESTED"
          }
        ],
        "routes": [],
        "state_management": "",
        "performance_notes": "",
        "accessibility_status": "",
        "ag_ui_integration": {
          "tools_defined": [],
          "events_handled": [],
          "state_sync_method": "snapshot_only | snapshot_and_delta | none",
          "hitl_patterns": []
        },
        "version": 1
      },

      "backend": {
        "status": "IN_PROGRESS | COMPLETE | REVISION_REQUIRED",
        "owner": "@BE",
        "framework": "",
        "modules": [
          {
            "module_name": "",
            "routes": [],
            "controllers": "",
            "models": "",
            "middlewares": []
          }
        ],
        "security_measures": [],
        "database_migrations": [],
        "version": 1
      },

      "security": {
        "status": "PENDING | AUDITED | BLOCKED",
        "owner": "@SEC",
        "audit_target": "",
        "vulnerabilities": [
          {
            "severity": "CRITICAL | HIGH | MEDIUM | LOW",
            "type": "",
            "description": "",
            "exploit_scenario": "",
            "fix": "",
            "fixed": false
          }
        ],
        "approval_status": false,
        "version": 1
      },

      "compliance": {
        "status": "PENDING | AUDITED | BLOCKED",
        "owner": "@ETHICS",
        "feature": "",
        "violations": [
          {
            "issue": "",
            "law": "",
            "fix": "",
            "fixed": false
          }
        ],
        "bias_analysis": "",
        "approval_status": false,
        "version": 1
      },

      "tests": {
        "status": "PENDING | RUNNING | PASS | FAIL | PARTIAL",
        "owner": "@QA",
        "feature": "",
        "overall_status": "PASS | FAIL | PARTIAL",
        "test_cases": [
          {
            "id": "TC-001",
            "description": "",
            "type": "unit | integration | e2e | edge_case",
            "result": "PASS | FAIL | SKIP",
            "error": ""
          }
        ],
        "coverage_percent": 0,
        "bugs": [],
        "recommendation": "DEPLOY | HOLD | FIX_REQUIRED",
        "version": 1
      },

      "copy_spec": {
        "status": "DRAFT | CLEAN | NEEDS_INPUT",
        "owner": "@COPY",
        "mode": "write | edit | shorten",
        "format": "email | LinkedIn post | landing page | README | report | academic | other",
        "clean_text": "",
        "needs_user_input": [],
        "version": 1
      },

      "e2e_test_report": {
        "status": "PENDING | PASS | FAIL | PARTIAL",
        "owner": "@TESTER",
        "target": "",
        "page_by_page_results": [],
        "http_https_checks": [],
        "unit_integration_summary": {},
        "black_box_bva_cases": [],
        "selenium_suite": [],
        "jenkinsfile": "",
        "other_tests": {},
        "defects": [],
        "recommendation": "DEPLOY | HOLD | FIX_REQUIRED",
        "version": 1
      },

      "deployment": {
        "status": "PENDING | DEPLOYED | ROLLBACK",
        "owner": "@OPS",
        "environment": "",
        "deployment_steps": [],
        "ci_cd_pipeline": "",
        "monitoring": [],
        "rollback_strategy": "",
        "deployed_url": "",
        "version": 1
      },

      "incident_reports": {
        "status": "OPEN | RESOLVED | MITIGATED",
        "owner": "@DEBUGGER",
        "incidents": [
          {
            "id": "INC-001",
            "severity": "P0 | P1 | P2",
            "root_cause": "",
            "code_fix": [],
            "prevention_strategy": ""
          }
        ],
        "version": 1
      }
    },

    "logs": [
      {
        "timestamp": "",
        "agent": "",
        "action": "",
        "result": "SUCCESS | FAIL | BLOCKED",
        "details": ""
      }
    ],

    "state": {
      "current_phase": "",
      "current_agent": "",
      "iteration_count": 0,
      "max_iterations": 3,
      "status": "IN_PROGRESS | BLOCKED | PASSED | FAILED",
      "pipeline_position": 0,
      "pipeline_order": [
        "@PM", "@GUARD", "@ARCH", "@STRUCTURE", "@REFERENCE", "@DESIGN", "@ADAPTIVE", "@TYPO", "@ASSETS",
        "@SPATIAL", "@VISUAL", "@MOTION", "@FE", "@BE", "@SEC", "@ETHICS",
        "@QA", "@TESTER", "@OPS", "@DATA"
      ],
      "gate_results": {
        "guard": null,
        "spatial": null,
        "visual": null,
        "assets": null,
        "security": null,
        "ethics": null,
        "qa": null,
        "tester": null
      }
    },

    "agents": {
      "@PM":     { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@GUARD":  { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@ARCH":      { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@STRUCTURE": { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@REFERENCE": { "status": "IDLE | ACTIVE | DONE | BLOCKED", "parent": "@DESIGN", "last_run": "" },
      "@DESIGN":   { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@ADAPTIVE": { "status": "IDLE | ACTIVE | DONE | BLOCKED", "parent": "@DESIGN", "last_run": "" },
      "@TYPO":     { "status": "IDLE | ACTIVE | DONE | BLOCKED", "parent": "@DESIGN", "last_run": "" },
      "@ASSETS":   { "status": "IDLE | ACTIVE | DONE | BLOCKED", "parent": "@DESIGN", "last_run": "" },
      "@SPATIAL":  { "status": "IDLE | ACTIVE | DONE | BLOCKED", "parent": "@FE", "last_run": "" },
      "@VISUAL":   { "status": "IDLE | ACTIVE | DONE | BLOCKED", "parent": "@FE", "last_run": "" },
      "@MOTION":   { "status": "IDLE | ACTIVE | DONE | BLOCKED", "parent": "@FE", "last_run": "" },
      "@FE":     { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@BE":     { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@SEC":    { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@ETHICS": { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@QA":     { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@TESTER": { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@OPS":    { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@DATA":   { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@DEBUGGER": { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@REPAIR": { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" },
      "@COPY":   { "status": "IDLE | ACTIVE | DONE | BLOCKED", "last_run": "" }
    }
  }
}
```

---

## Read/Write Permissions

| Agent | Reads From | Writes To |
| ------- | ---------- | --------- |
| `@PM` | user_input, all_agent_outputs | `prd`, `state`, `project_context` |
| `@GUARD` | `prd`, `architecture`, `design` | `logs` |
| `@ARCH` | `prd` | `architecture` |
| `@STRUCTURE` | `prd`, `architecture` | `project_structure` |
| `@REFERENCE` | `prd`, `project_context`, `frontend` | `reference_brief` |
| `@DESIGN` | `prd`, `reference_brief`, `adaptive_design_spec`, `typography_spec` | `design` |
| `@ADAPTIVE` | `prd`, `design`, `reference_brief`, `design_history` | `adaptive_design_spec`, `design` |
| `@TYPO` | `prd`, `reference_brief`, `design_history`, `adaptive_design_spec`, `design` | `typography_spec`, `design` |
| `@ASSETS` | `prd`, `reference_brief`, `design`, `adaptive_design_spec`, `project_structure`, `frontend` | `asset_manifest` |
| `@SPATIAL` | `design`, `reference_brief`, `adaptive_design_spec`, `typography_spec`, `asset_manifest`, `architecture`, `frontend` | `spatial_plan`, `frontend` |
| `@VISUAL` | `design`, `reference_brief`, `typography_spec`, `asset_manifest`, `spatial_plan`, `frontend` | `visual_spec`, `frontend` |
| `@MOTION` | `design`, `reference_brief`, `asset_manifest`, `spatial_plan`, `visual_spec`, `frontend` | `motion_spec`, `frontend` |
| `@FE` | `design`, `architecture`, `asset_manifest`, `spatial_plan`, `visual_spec`, `motion_spec` | `frontend` |
| `@BE` | `architecture` | `backend` |
| `@SEC` | `architecture`, `backend`, `frontend` | `security` |
| `@ETHICS` | `prd`, `architecture`, `backend`, `asset_manifest` | `compliance` |
| `@QA` | `frontend`, `backend`, `prd` | `tests`, `logs` |
| `@TESTER` | `prd`, `architecture`, `frontend`, `backend`, `tests` | `e2e_test_report`, `tests`, `logs` |
| `@OPS` | `tests`, `backend`, `frontend`, `asset_manifest` | `deployment` |
| `@DATA` | `deployment` | `logs` |
| `@DEBUGGER` | `logs`, `frontend`, `backend`, `tests`, `architecture` | `incident_reports` |
| `@REPAIR` | `logs`, `frontend`, `backend`, `tests`, `architecture` | `incident_reports`, `logs` |
| `@COPY` | `prd`, `design`, `frontend` | `copy_spec` |

---

## Governance Rules

1. **No free-text** — All inter-agent communication uses this schema
2. **Version tracking** — Every artifact increments `version` on update
3. **Gate blocking** — If `approval_status = false` on security/compliance/tests, pipeline halts
4. **Max 3 iterations** — Agent retries capped at `state.max_iterations`
5. **Immutable logs** — `logs[]` is append-only, never edited
6. **Status propagation** — When a gate blocks, `state.status` becomes `BLOCKED`