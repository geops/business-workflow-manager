## Release 1.8.0

- Allow updating `status`, `finished_at` and `deadline` of document nodes with `update_document_node`. Without a status, saving a document still completes it.
- **Behaviour change:** `create_document_node` now creates ad-hoc documents open (`STARTED`), without `finished_at` and with the current time as `deadline`. Before, they were created completed with all timestamps equal to `started_at`.
- **Behaviour change:** documents created from a workflow config without `time_period` now get the current time as `deadline`. Before, they had none.

## Release 1.7.0

- Add nullable `file_number` field to document nodes

## Release 1.6.1

- Fix sync with github

## Release 1.6.0

- Update dependencies related to certificate vulnerability

## Release 1.5.0

- Simplify API for loading multiple workflows

## Release 1.4.0

- Allow multiple workflows to be loaded via configuration file
- Give user additional information if no next task is available

## Release 1.3.0

- Allow tasks to be created as subtasks to tasks
- Allow modified tasks to be updated

## Release 1.2.0

- Fix Project Metadata

## Release 1.1.0

- Fix Licences

## Release 1.0.0

- First public release as `business-workflow-manager` (previously `workflow-manager`).
