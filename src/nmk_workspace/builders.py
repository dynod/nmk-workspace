"""
Nmk workspace plugin builders.
"""

import fnmatch
import subprocess
from pathlib import Path

from humanfriendly.terminal import ansi_wrap  # type: ignore
from nmk.model.builder import NmkTaskBuilder
from nmk.utils import run_with_logs  # type: ignore


class SubProjectsSyncBuilder(NmkTaskBuilder):
    """
    Builder for syncing sub-projects in the workspace tree.
    """

    def build(self, root: str, to_sync: list[str], remote_name: str):  # type: ignore
        """
        Synchronizes all sub-modules on their git remote branch (the one declared in the .gitmodules file).

        :param root: Root path of the workspace
        :param to_sync: List of sub-modules to sync
        :param remote_name: Name of the remote to use when checking out branches (e.g., "origin")
        """

        # Build root path
        root_path = Path(root)

        # Step 1: recursively update all submodules
        self.logger.info(self.task.emoji, "> recursively update all submodules")  # type: ignore
        sync_cmd = ["git", "submodule", "update", "--remote", "--recursive"]
        self.logger.debug("Running command: " + " ".join(sync_cmd))
        subprocess.run(sync_cmd, cwd=root_path, check=True)

        # Step 2: checkout branches
        self.logger.info(self.task.emoji, "> checkout submodules branches")  # type: ignore
        for submodule_path in map(lambda p: root_path / p, to_sync):
            # Get branch name
            cp: subprocess.CompletedProcess[str] = run_with_logs(  # type: ignore
                ["git", "for-each-ref", "--format='%(refname:short)'", "--points-at", "HEAD", "refs/remotes"], cwd=submodule_path, check=False
            )
            submodule_log_path = submodule_path.relative_to(root_path).as_posix()
            remote_prefix = f"{remote_name}/"
            if (cp.returncode == 0) and cp.stdout:
                # Parse branch name, filtering only those with remote name prefix and which are not a HEAD
                branch_names = list(
                    filter(
                        lambda b: b.startswith(remote_prefix) and ("HEAD" not in b), map(lambda b: b.strip().strip("'"), cp.stdout.splitlines(keepends=False))
                    )
                )
                self.logger.debug(f"Candidate remote branches for {submodule_log_path}: {branch_names}")
                if len(branch_names) != 1:
                    self.logger.warning(f">> {submodule_log_path}: ambiguous branches ({', '.join(branch_names)}), skipping checkout")
                else:
                    # Prepare branch names
                    remote_branch_name = branch_names[0]
                    local_branch_name = branch_names[0][len(remote_prefix) :]
                    self.logger.info(self.task.emoji, f">> {submodule_log_path}: {local_branch_name}")  # type: ignore

                    # Check it out
                    run_with_logs(["git", "checkout", "-B", local_branch_name, remote_branch_name], cwd=submodule_path, check=True)
            else:
                # Skip unknown branch
                self.logger.warning(f">> {submodule_log_path}: failed to determine branch, skipping checkout")


class SubProjectsBuilder(NmkTaskBuilder):
    """
    Builder for sub-projects in the workspace tree.

    This builder is used to iterate on workspace sub-projects and trigger nmk build for each.
    """

    def iterate_build(self, root: str, sub_projects: list[str], excluded: list[str], args: list[str] | str, ignore_failures: bool = False):
        """
        Iterate on sub_project, and trigger build

        :param root: Root path of the workspace
        :param sub_projects: ordered list of sub-projects to be built
        :param excluded: List of sub-projects glob patterns to exclude from building
        :param args: List of nmk args to use for each sub-project
        :param ignore_failures: Whether to ignore failure of sub-project builds
        """

        # Prepare args list
        args_list = args if isinstance(args, list) else [a for a in args.split(" ") if a]

        # Iterate on sub-projects
        built_projects: set[str] = set()
        for sub_project in sub_projects:
            # Handle duplicates
            if sub_project in built_projects:
                # Already done, skip
                continue
            built_projects.add(sub_project)

            # Some log info...
            self.logger.info(self.task.emoji, ">> ----------------------------------------------------------------")  # type: ignore
            self.logger.info(self.task.emoji, f">> Building sub-project: {sub_project}")  # type: ignore
            self.logger.info(self.task.emoji, ">> ----------------------------------------------------------------")  # type: ignore

            # Handle exclusions
            if any(fnmatch.fnmatch(sub_project, pattern) for pattern in excluded):
                self.logger.info(self.task.emoji, ">> skipped (excluded)")  # type: ignore
                continue

            # Delegate build
            sub_project_path = Path(root) / sub_project
            nmk_args = ["nmk", "--log-prefix", f"{sub_project}/"] + args_list
            self.logger.debug(">> Running command: " + " ".join(nmk_args))
            cp = subprocess.run(nmk_args, cwd=sub_project_path)

            # Handle build failure
            if cp.returncode != 0:
                error_msg = f"!! Failed to build sub-project: {sub_project} !!"
                if ignore_failures:
                    self.logger.error(error_msg)
                else:
                    raise RuntimeError(error_msg)

    def build(  # type: ignore
        self,
        root: str,
        to_build_first: list[str],
        to_build: list[str],
        to_build_after: list[str],
        excluded: list[str],
        args: list[str] | str,
        ignore_failures: bool = False,
    ):
        """
        Build specified tasks for each sub-project.

        :param root: Root path of the workspace
        :param to_build_first: List of sub-projects paths to build first
        :param to_build: List of all sub-projects paths to be built (including the ones in to_build_first and to_build_after)
        :param to_build_after: List of sub-projects paths to build after all the others
        :param excluded: List of sub-projects glob patterns to exclude from building
        :param args: List of nmk args to use for each sub-project
        :param ignore_failures: Whether to ignore failure of sub-project builds
        """

        # Prepare global list of sub-projects to be built
        sub_projects: list[str] = []
        sub_projects.extend([p for p in to_build_first if p in to_build])
        sub_projects.extend([p for p in to_build if p not in to_build_after])
        sub_projects.extend([p for p in to_build_after if p in to_build])

        # Delegate to build method
        self.iterate_build(root, sub_projects, excluded, args, ignore_failures)


class SubProjectsVersionsBuilder(SubProjectsBuilder):
    """
    Builder used to get versions of all sub-projects
    """

    def build(self, root: str, to_build: list[str]):  # type: ignore
        """
        Triggers git.version task for all sub-projects (to compute version); then dumps all these versions.

        :param root: Root path of the workspace
        :param to_build: List of nmk sub-projects to build
        """

        # Trigger all git.version tasks (disabling dirty check)
        self.iterate_build(root, to_build, [], ["git.version", "--config", "gitEnableDirtyCheck=false"])

        # Get max subproject name len
        max_len = max(len(p) for p in to_build)

        # Dump all versions
        self.logger.info(self.task.emoji, "All subprojects versions:")  # type: ignore
        root_path = Path(root)
        for sub_project in sorted(to_build):
            extra_spaces = " " * (max_len - len(sub_project))
            # Get version
            try:
                version = (root_path / sub_project / "out" / ".gitversion").read_text(encoding="utf-8", errors="ignore").splitlines()[0].strip()
            except Exception as e:
                self.logger.debug(f"{sub_project}: version file error: {e}")
                self.logger.warning(f"{sub_project}: {extra_spaces}(failed to read version file)")
                continue

            # Decorate non-tagged and dirty versions
            if "-dirty" in version:
                version = ansi_wrap(version, color="red", bold=True)
            elif "-g" in version:
                version = ansi_wrap(version, color="yellow", bold=True)

            self.logger.info(self.task.emoji, f"{sub_project}: {extra_spaces}{version}")  # type: ignore
