# 📝 Changelog

Here are listed all the meaningfull changes done on **`nmk-workspace`** since version 1.0

```{note}
Only interface and important behavior changes are listed here.

The fully detailed changelog is also available on [Github](https://github.com/dynod/nmk-workspace/releases)
```

## Release 2.0

### Supported python versions

- Added support for <font color="green">Python 3.15</font>

### Breaking changes

- Removed support for <font color="red">Python 3.10</font>

### Tasks

- Added {ref}`workspace.versions<workspace.versions>` task, to dump all sub-projects versions at once.

---

## Release 1.6

- New **{ref}`${workspacePythonSubProjectsPackages}<workspacePythonSubProjectsPackages>`** config item listing all python subprojects package names.
- Added {ref}`workspace option<uv-contrib>` generation in workspace-level **`pyproject.toml`** file.

---

## Release 1.5

- New **{ref}`${workspaceRemoteName}<workspaceRemoteName>`** config item to help filtering remote branches when running the **{ref}`workspace.sync<workspace.sync>`** task.

---

## Release 1.4

- New **{ref}`${workspaceSyncEnabled}<workspaceSyncEnabled>`** config item enabling the **{ref}`workspace.sync<workspace.sync>`** task.
- Fixed workspace synchronization, using `git checkout -B ...` to refresh existing local branches

---

## Release 1.3

- Updated documentation theme.
- New **{ref}`${workspacePythonSubProjects}<workspacePythonSubProjects>`** config item listing all python subprojects.
- Added {ref}`uv workspace members<uv-contrib>` generation in workspace-level **`pyproject.toml`** file.
- Add template support for buildenv 2.

---

## Release 1.2

- New **{ref}`${workspaceDisableLocalTasks}<workspaceDisableLocalTasks>`** config item, used to disable all subprojects builds locally (no effect in CI).
- New **{ref}`${workspaceSubModules}<workspaceSubModules>`** config item listing all project submodules.
- New **{ref}`workspace.sync<workspace.sync>`** task, used to synchronize all workspace submodules.

---

## Release 1.1

- New **{ref}`${workspaceBuildExtraArgsByStage}<workspaceBuildExtraArgsByStage>`** config item, used to specify nmk options per metatask.
- Build behavior changed for projects specified in **{ref}`${workspaceSubProjectsToBuildFirst}<workspaceSubProjectsToBuildFirst>`** and **{ref}`${workspaceSubProjectsToBuildAfter}<workspaceSubProjectsToBuildAfter>`** config items:<br>
  they are ignored in build if not also listed in **{ref}`${workspaceSubProjectsToBuild}<workspaceSubProjectsToBuild>`** config item.
