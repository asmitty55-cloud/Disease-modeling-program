# Flask Admin Dashboard Architecture for Manual Operations

This document uses [ADMIN_OPERATIONS.md](ADMIN_OPERATIONS.md) as the source of truth and translates every manual Python operation into a safe, authenticated web-control design.

## 1. Operation inventory to expose in the admin dashboard

| Manual operation from ADMIN_OPERATIONS | Proposed admin control | Risk level | Required safeguards |
|---|---|---:|---|
| Start web application | Dashboard status + service control | Low | Read-only by default; start/stop only for admins |
| Run backend for one station | Run task form with station selector | Medium | Confirm dialog, role check, job logging, timeout, dry-run option |
| Run backend for one production site | Run task form with site selector | Medium | Confirm dialog, role check, job logging |
| Run backend for all enabled stations | Bulk operation action | High | Admin-only, explicit confirmation, preview mode, rate limit |
| Run backend for all enabled sites | Bulk operation action | High | Admin-only, explicit confirmation, preview mode |
| Run backend without downloading new weather data | Run task form with no-download toggle | Medium | Clear warning about using cached data |
| Run weather processing for a station | Weather refresh action | Medium | Parameter validation, audit log, job status |
| Run station validation | Validation action | Medium | Admin-only, review mode, no overwrite by default |
| Run station validation with write-back | Validation action with write-stations toggle | High | Admin-only, explicit confirmation, backup/rollback plan |
| Run station validation with auto-enable/disable | Validation action with flags | High | Admin-only, confirmation, preview summary |
| Run temperature gapfill utilities | Gapfill diagnostic action | Medium | Read-only or diagnostic-only mode |
| Build HRDPS blight forecast for one target | Forecast run action | Medium | Target validation, timeout, job tracking |
| Build HRDPS blight forecast for all enabled targets | Bulk forecast action | High | Admin-only, confirmation, preview of targets |
| Attach HRDPS output into existing blight outputs | Attach forecast action | Medium | Target validation, idempotent behavior |
| Attach HRDPS output for all targets | Bulk attach action | High | Admin-only, confirmation |
| Discover forecast location matches | Discovery action | Low/Medium | Read-only output preview |
| Restore or install blight UI data | Restore action | Medium | Dry-run first, target selection |
| Run seasonal fallback smoke test | Diagnostics action | Low | Read-only test output |

## 2. Proposed Flask admin dashboard architecture

### 2.1 High-level design

Use a single Flask admin blueprint that exposes operations as authenticated web forms and background jobs.

Core components:
- Flask application with an admin blueprint
- Flask-Login or a session-based auth layer
- Role-based access control with viewer/operator/admin roles
- CSRF protection for all state-changing actions
- A background job runner for long-running operations
- A persistent job store and audit log
- A simple UI for job history, logs, and artifact previews

### 2.2 Recommended modules

1. Auth and access control
   - Login page for admins
   - User table with role assignment
   - Password hashing via Werkzeug
   - Optional MFA for admin accounts
   - Session timeout and inactivity logout

2. Admin dashboard pages
   - Overview page with health, recent jobs, current data freshness, and warnings
   - Operations page with one card or form per operation group
   - Jobs page showing queued, running, completed, failed, and cancelled tasks
   - Logs page for runtime output and audit events
   - Artifacts page for generated files and previews

3. Operation execution layer
   - Each manual Python script is wrapped by a thin Flask service function
   - The dashboard calls those functions instead of launching shell commands directly
   - Operations run in a background worker so the web request returns quickly
   - Every run creates a job record with ID, user, target, parameters, status, start/end times

4. Safety controls
   - Least-privilege roles
   - Explicit confirmation for destructive or bulk operations
   - Dry-run previews for high-impact actions
   - Timeout and retry limits for network-dependent operations
   - Allowed target lists and validation of input values
   - Audit trail for every action taken

### 2.3 Suggested Flask blueprint structure

- /admin
  - Overview dashboard
- /admin/ops
  - Operation landing page
- /admin/ops/weather/run
  - Weather refresh form and submit endpoint
- /admin/ops/backend/run
  - Backend run form with target selection and flags
- /admin/ops/station-validation/run
  - Validation form with preview and write-back options
- /admin/ops/forecast/run
  - Forecast and attachment actions
- /admin/ops/diagnostics/run
  - Gapfill, discovery, and smoke-test actions
- /admin/jobs
  - Job monitoring and history
- /admin/logs
  - Structured logs and error details

## 3. Security model

### 3.1 Roles

- Viewer
  - Can view dashboard, jobs, logs, and outputs
  - Cannot start operations
- Operator
  - Can run single-target operations and diagnostics
  - Cannot run bulk or write-back actions
- Admin
  - Can run all operations, including high-impact bulk tasks and overwrite actions

### 3.2 Required protections

- CSRF protection on all POST forms
- Rate limiting on job submission endpoints
- Input validation and allowlists for station/site IDs
- Background execution with job ownership and cancellation support
- Audit log entries for who started what and when
- Environment-based secrets for admin credentials and API tokens
- Optional IP allowlisting for admin access in production

### 3.3 Safe defaults

- Default to preview-only mode for validation and bulk actions
- Require a second confirmation for destructive actions such as writing stations.json
- Do not allow direct shell execution from the web layer
- Restrict writes to known data directories only

## 4. Execution model

### Recommended approach

Use a background job model with a lightweight queue such as RQ or Celery.

Why:
- The operations can take time
- The web UI should remain responsive
- Job history and retries become much easier

### Alternative for MVP

Use a simple in-process background thread plus SQLite-backed job status if the deployment is small.

This is acceptable for initial rollout if the workload is modest.

## 5. Data model ideas

Suggested tables:
- users
  - id, username, password_hash, role, is_active, created_at
- jobs
  - id, user_id, operation_name, target, parameters_json, status, started_at, finished_at, result_path
- job_logs
  - id, job_id, level, message, created_at
- audit_events
  - id, user_id, action, target, details_json, created_at

## 6. Implementation plan

### Phase 1 — Foundation

- Add authentication and session management
- Create the admin blueprint and base layout
- Add role-based access control
- Add CSRF protection and secure session settings

### Phase 2 — Job framework

- Add job submission endpoints
- Create a simple job store and status page
- Capture stdout/stderr into structured logs
- Add job cancellation for running tasks

### Phase 3 — Expose core operations

- Weather refresh control
- Backend run for one station/site
- Forecast run and attach controls
- Diagnostics and smoke-test controls

### Phase 4 — Expose high-impact operations safely

- Bulk operations for all stations/sites
- Station validation with preview and write-back modes
- Restore/install UI operations with confirmation flow

### Phase 5 — Hardening and operations

- Audit logging and approval workflow
- Email or notification integration for failures
- Artifact preview and download support
- Production deployment hardening and monitoring

## 7. Task breakdown

### Task 1 — Scaffold admin UI
- Create the admin blueprint and routes
- Add base templates, navigation, and dashboard landing page
- Add login/logout routes

### Task 2 — Implement auth and roles
- Add user model and password hashing
- Add role-based access checks
- Add session expiry and logout handling

### Task 3 — Add CSRF and security middleware
- Enable CSRF protection on forms
- Add rate limiting for job endpoints
- Add audit logging on all state-changing requests

### Task 4 — Build job execution framework
- Introduce job model and persistence
- Add background execution for long-running operations
- Add job status polling and history page

### Task 5 — Wrap the weather workflow
- Expose weather refresh control
- Map the existing weather_engine flow into the admin service layer
- Show job output and generated artifact paths

### Task 6 — Wrap backend model runs
- Expose single-target backend runs
- Add target selection and no-download toggle
- Show results and warnings on completion

### Task 7 — Wrap forecast/attachment operations
- Expose HRDPS forecast and attach actions
- Add target selection and bulk run support
- Show input/output summaries

### Task 8 — Wrap validation and station management
- Expose station validation actions
- Add preview mode and write-back confirmation
- Add a summary of proposed station changes before applying

### Task 9 — Add diagnostics and restore operations
- Expose gapfill, forecast discovery, and smoke-test actions
- Add restore/install UI controls with confirmation flow

### Task 10 — Add operational polish
- Add artifact previews and download links
- Add health and uptime indicators
- Add notifications for completed or failed tasks
- Document admin usage and rollback steps

## 8. MVP scope recommendation

For the first release, implement:
- Authentication and roles
- Dashboard overview
- Weather refresh
- Single-target backend run
- Forecast run/attach
- Job history and logs
- Preview-only station validation

Defer until later:
- Full bulk-write actions without explicit admin confirmation
- Complex approval workflows
- External notification integrations

## 9. Recommended rollout order

1. Build the admin shell and auth layer
2. Expose read-only dashboard views
3. Add single-target operations
4. Add background jobs and logs
5. Add bulk and write-back actions with approval gates
6. Harden for production
