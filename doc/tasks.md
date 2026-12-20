# 🛠️ Tasks

The **`nmk-workspace`** plugin defines the tasks described below.

---

## Setup tasks

All tasks in this chapter are dependencies of the base [**`setup`**](https://nmk-base.readthedocs.io/en/stable/tasks.html#setup-task) task.

---

(workspace.setup)=

### 📚.🛫 **`workspace.setup`** -- subprojects setup

This task iterates on specified subprojects, and call their own [**`setup`**](https://nmk-base.readthedocs.io/en/stable/tasks.html#setup-task) task.

| Property | Value/description                                                                                                                  |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| builder  | {py:class}`nmk_workspace.builders.SubProjectsBuilder`                                                                              |
| if       | {ref}`${workspaceBuildEnabled.setup}<workspaceBuildEnabled>`                                                                       |
| unless   | {ref}`${workspaceDisableLocalTasks}<workspaceDisableLocalTasks>`<br> <br>_<span style="color:green">Added in version 1.2.0</span>_ |

Builder is called with following parameters:

| Parameter       | Value                                                                                       |
| --------------- | ------------------------------------------------------------------------------------------- |
| root            | [**`${PROJECTDIR}`**](https://nmk.readthedocs.io/en/stable/file.html#built-in-config-items) |
| to_build_first  | {ref}`${workspaceSubProjectsToBuildFirst}<workspaceSubProjectsToBuildFirst>`                |
| to_build        | {ref}`${workspaceSubProjectsToBuild}<workspaceSubProjectsToBuild>`                          |
| to_build_after  | {ref}`${workspaceSubProjectsToBuildAfter}<workspaceSubProjectsToBuildAfter>`                |
| excluded        | {ref}`${workspaceSubProjectsToExclude}<workspaceSubProjectsToExclude>`                      |
| args            | setup {ref}`${workspaceBuildExtraArgs}<workspaceBuildExtraArgs>`                            |
| ignore_failures | {ref}`${workspaceBuildIgnoreFailures.setup}<workspaceBuildIgnoreFailures>`                  |

---

## Build tasks

All tasks in this chapter are dependencies of the base [**`build`**](https://nmk-base.readthedocs.io/en/stable/tasks.html#build-task) task.

---

(workspace.build)=

### 📚.🛠 **`workspace.build`** -- subprojects build

This task iterates on specified subprojects, and call their own [**`build`**](https://nmk-base.readthedocs.io/en/stable/tasks.html#build-task) task.

| Property | Value/description                                                                                                                  |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| builder  | {py:class}`nmk_workspace.builders.SubProjectsBuilder`                                                                              |
| if       | {ref}`${workspaceBuildEnabled.build}<workspaceBuildEnabled>`                                                                       |
| unless   | {ref}`${workspaceDisableLocalTasks}<workspaceDisableLocalTasks>`<br> <br>_<span style="color:green">Added in version 1.2.0</span>_ |

Builder is called with following parameters:

| Parameter       | Value                                                                                       |
| --------------- | ------------------------------------------------------------------------------------------- |
| root            | [**`${PROJECTDIR}`**](https://nmk.readthedocs.io/en/stable/file.html#built-in-config-items) |
| to_build_first  | {ref}`${workspaceSubProjectsToBuildFirst}<workspaceSubProjectsToBuildFirst>`                |
| to_build        | {ref}`${workspaceSubProjectsToBuild}<workspaceSubProjectsToBuild>`                          |
| to_build_after  | {ref}`${workspaceSubProjectsToBuildAfter}<workspaceSubProjectsToBuildAfter>`                |
| excluded        | {ref}`${workspaceSubProjectsToExclude}<workspaceSubProjectsToExclude>`                      |
| args            | build {ref}`${workspaceBuildExtraArgs}<workspaceBuildExtraArgs>`                            |
| ignore_failures | {ref}`${workspaceBuildIgnoreFailures.build}<workspaceBuildIgnoreFailures>`                  |

---

## Tests tasks

All tasks in this chapter are dependencies of the base [**`tests`**](https://nmk-base.readthedocs.io/en/stable/tasks.html#tests-task) task.

---

(workspace.tests)=

### 📚.🤞 **`workspace.tests`** -- subprojects tests

This task iterates on specified subprojects, and call their own [**`tests`**](https://nmk-base.readthedocs.io/en/stable/tasks.html#tests-task) task.

| Property | Value/description                                                                                                                  |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| builder  | {py:class}`nmk_workspace.builders.SubProjectsBuilder`                                                                              |
| if       | {ref}`${workspaceBuildEnabled.tests}<workspaceBuildEnabled>`                                                                       |
| unless   | {ref}`${workspaceDisableLocalTasks}<workspaceDisableLocalTasks>`<br> <br>_<span style="color:green">Added in version 1.2.0</span>_ |

Builder is called with following parameters:

| Parameter       | Value                                                                                       |
| --------------- | ------------------------------------------------------------------------------------------- |
| root            | [**`${PROJECTDIR}`**](https://nmk.readthedocs.io/en/stable/file.html#built-in-config-items) |
| to_build_first  | {ref}`${workspaceSubProjectsToBuildFirst}<workspaceSubProjectsToBuildFirst>`                |
| to_build        | {ref}`${workspaceSubProjectsToBuild}<workspaceSubProjectsToBuild>`                          |
| to_build_after  | {ref}`${workspaceSubProjectsToBuildAfter}<workspaceSubProjectsToBuildAfter>`                |
| excluded        | {ref}`${workspaceSubProjectsToExclude}<workspaceSubProjectsToExclude>`                      |
| args            | tests {ref}`${workspaceBuildExtraArgs}<workspaceBuildExtraArgs>`                            |
| ignore_failures | {ref}`${workspaceBuildIgnoreFailures.tests}<workspaceBuildIgnoreFailures>`                  |

---

## Package tasks

All tasks in this chapter are dependencies of the base [**`package`**](https://nmk-base.readthedocs.io/en/stable/tasks.html#package-task) task.

---

(workspace.package)=

### 📚.📦 **`workspace.package`** -- subprojects package

This task iterates on specified subprojects, and call their own [**`package`**](https://nmk-base.readthedocs.io/en/stable/tasks.html#package-task) task.

| Property | Value/description                                                                                                                  |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| builder  | {py:class}`nmk_workspace.builders.SubProjectsBuilder`                                                                              |
| if       | {ref}`${workspaceBuildEnabled.package}<workspaceBuildEnabled>`                                                                     |
| unless   | {ref}`${workspaceDisableLocalTasks}<workspaceDisableLocalTasks>`<br> <br>_<span style="color:green">Added in version 1.2.0</span>_ |

Builder is called with following parameters:

| Parameter       | Value                                                                                       |
| --------------- | ------------------------------------------------------------------------------------------- |
| root            | [**`${PROJECTDIR}`**](https://nmk.readthedocs.io/en/stable/file.html#built-in-config-items) |
| to_build_first  | {ref}`${workspaceSubProjectsToBuildFirst}<workspaceSubProjectsToBuildFirst>`                |
| to_build        | {ref}`${workspaceSubProjectsToBuild}<workspaceSubProjectsToBuild>`                          |
| to_build_after  | {ref}`${workspaceSubProjectsToBuildAfter}<workspaceSubProjectsToBuildAfter>`                |
| excluded        | {ref}`${workspaceSubProjectsToExclude}<workspaceSubProjectsToExclude>`                      |
| args            | package {ref}`${workspaceBuildExtraArgs}<workspaceBuildExtraArgs>`                          |
| ignore_failures | {ref}`${workspaceBuildIgnoreFailures.package}<workspaceBuildIgnoreFailures>`                |

---

## Clean tasks

All tasks in this chapter are dependencies of the base [**`clean`**](https://nmk-base.readthedocs.io/en/stable/tasks.html#clean-task) task.

---

(workspace.clean)=

### 📚.🧹 **`workspace.clean`** -- subprojects clean

This task iterates on specified subprojects, and call their own [**`clean`**](https://nmk-base.readthedocs.io/en/stable/tasks.html#clean-task) task.

| Property | Value/description                                                                                                                  |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| builder  | {py:class}`nmk_workspace.builders.SubProjectsBuilder`                                                                              |
| if       | {ref}`${workspaceBuildEnabled.clean}<workspaceBuildEnabled>`                                                                       |
| unless   | {ref}`${workspaceDisableLocalTasks}<workspaceDisableLocalTasks>`<br> <br>_<span style="color:green">Added in version 1.2.0</span>_ |

Builder is called with following parameters:

| Parameter       | Value                                                                                       |
| --------------- | ------------------------------------------------------------------------------------------- |
| root            | [**`${PROJECTDIR}`**](https://nmk.readthedocs.io/en/stable/file.html#built-in-config-items) |
| to_build_first  | {ref}`${workspaceSubProjectsToBuildFirst}<workspaceSubProjectsToBuildFirst>`                |
| to_build        | {ref}`${workspaceSubProjectsToBuild}<workspaceSubProjectsToBuild>`                          |
| to_build_after  | {ref}`${workspaceSubProjectsToBuildAfter}<workspaceSubProjectsToBuildAfter>`                |
| excluded        | {ref}`${workspaceSubProjectsToExclude}<workspaceSubProjectsToExclude>`                      |
| args            | clean {ref}`${workspaceBuildExtraArgs}<workspaceBuildExtraArgs>`                            |
| ignore_failures | {ref}`${workspaceBuildIgnoreFailures.clean}<workspaceBuildIgnoreFailures>`                  |

---

## Other tasks

---

(workspace.sync)=

### 📚.🔄 **`workspace.sync`** -- submodules synchronization

This task triggers a recursive submodules update process, and checks out the corresponding branch (i.e. the remote branch identified in **.gitmodules** root file) for each submodule.

| Property | Value/description                                                                                                  |
| -------- | ------------------------------------------------------------------------------------------------------------------ |
| builder  | {py:class}`nmk_workspace.builders.SubProjectsSyncBuilder`                                                          |
| if       | {ref}`${workspaceSyncEnabled}<workspaceSyncEnabled>`<br/>_<span style="color:green">Added in version 1.4.0</span>_ |

Builder is called with following parameters:

| Parameter   | Value/description                                                                                                 |
| ----------- | ----------------------------------------------------------------------------------------------------------------- |
| root        | [**`${PROJECTDIR}`**](https://nmk.readthedocs.io/en/stable/file.html#built-in-config-items)                       |
| to_sync     | {ref}`${workspaceSubModules}<workspaceSubModules>`                                                                |
| remote_name | {ref}`${workspaceRemoteName}<workspaceRemoteName>` <br/>_<span style="color:green">Added in version 1.5.0</span>_ |

_<span style="color:green">Added in version 1.2.0</span>_

---

(workspace.versions)=

### 📚.🏷 **`workspace.versions`** -- subprojects versions dump

This task refreshes all the sub-projects version (by recursively calling the [git.version task](https://nmk-base.readthedocs.io/en/stable/tasks.html#git-version) on all of them), and then dumps all detected versions.

It also highlights detected versions to help detecting pending updates:

- if a project is "dirty" (i.e. with non-committed files), version will be highlighted in <span style="color:red">red</span>
- if a project is not currently on a tag, version will be highlighted in <span style="color:yellow">yellow</span>

Example:

```
2026-12-20 16:45:14 (I) [workspace.versions] 📚.🏷  - tools/nmk-vscode:        1.4.4-1-ge82cd4a (in yellow)
2026-12-20 16:45:14 (I) [workspace.versions] 📚.🏷  - tools/nmk-workspace:     1.6.0-1-gc20a8a6-dirty (in red)
2026-12-20 16:45:14 (I) [workspace.versions] 📚.🏷  - tools/pytest-multilog:   1.7.0
```

| Property | Value/description                                             |
| -------- | ------------------------------------------------------------- |
| builder  | {py:class}`nmk_workspace.builders.SubProjectsVersionsBuilder` |

Builder is called with following parameters:

| Parameter | Value/description                                                                           |
| --------- | ------------------------------------------------------------------------------------------- |
| root      | [**`${PROJECTDIR}`**](https://nmk.readthedocs.io/en/stable/file.html#built-in-config-items) |
| to_build  | {ref}`${workspaceSubProjects}<workspaceSubProjects>`                                        |

_<span style="color:green">Added in version 2.0.0</span>_
