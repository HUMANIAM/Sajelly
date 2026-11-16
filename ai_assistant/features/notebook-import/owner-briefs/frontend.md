# Frontend owners — Notebook Import

Status: future implementation brief; proposed paths do not exist yet.

- **Scope/files:** all locations here are proposed beneath `Sajelly/frontend/src/`:
  entry `main.tsx`; app composition `app/App.tsx` and `app/routes.tsx`;
  `features/notebook-import/{api,contract,repo,service,hooks}.ts`;
  `features/notebook-import/ui/{ImportSubmission,ImportReview,CandidateEditor,SourceImage}.tsx`;
  minimal login/session `features/auth/{api,contract,repo,service,hooks}.ts` and
  `features/auth/ui/Login.tsx`. No source definitions or links exist yet.
- **Inspect first:** [Academy feature API](../../../../../frontend/src/features/skill/api.ts),
  [repository](../../../../../frontend/src/features/skill/repo.ts),
  [service](../../../../../frontend/src/features/skill/service.ts),
  [hooks](../../../../../frontend/src/features/skill/hooks.ts); the
  [Sajelly UI reference](../../../../frontend/docs/app_ui.jpeg) anchors main-screen intent.
- **Reuse:** follow UI → hooks → service → repo → API and thin app-shell patterns
  locally. Share presentation primitives only when useful; do not import Academy's
  application or transplant its learning UI into Sajelly. Preserve distinct DTO states.
- **Dependencies:** reviewed API/state contract and real runtime/auth foundation.
- **Acceptance:** Android capture/choose, separate source-and-candidate review,
  explicit per-entry confirm/correct/reject, visible uncertainty and truthful
  pending/conflict/imported results; edits send the reviewed customer and expected
  version, while confirmation sends candidate ID/version and uses server-owned details.
  Reload after conflict/reconnect and revalidate access; revoke stale success cues.
- **Non-goals:** ledger arithmetic, provider interpretation, client-authorized writes,
  dashboards or a new voice workflow. Hooks call services, UI never calls transport.
- **DoD/self-verification:** [matrix](https://github.com/HUMANIAM/WebAcademy/blob/3f2e5dd5822fd8b955c222f41b3ff58cc4c8b89a/Sajelly/ai_assistant/features/notebook-import/design-verification.md) browser evidence
  covers main path, camera denial, keyboard/focus, loading/empty/error, stale tabs,
  permissions and response loss; requirement/test/class links and layer reviews recorded.
