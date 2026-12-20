import json
import shutil
import subprocess
from pathlib import Path
from typing import Any

import pytest
from nmk.tests.tester import NmkBaseTester
from nmk.utils import run_with_logs  # type: ignore


class TestWorkspacePlugin(NmkBaseTester):
    @property
    def templates_root(self) -> Path:
        return Path(__file__).parent / "templates"

    def test_version(self):
        self.nmk(self.prepare_project("ref_workspace.yml"), extra_args=["version"])

    def test_no_subprojects(self):
        self.nmk(self.prepare_project("ref_workspace.yml"), extra_args=["--print", "workspaceSubProjects"])
        self.check_logs('Config dump: { "workspaceSubProjects": [] }')

    def test_with_real_submodules(self):
        # Use git to preare a project with a real submodule
        p = self.prepare_project("ref_workspace.yml")
        run_with_logs(["git", "init"], cwd=self.test_folder)
        run_with_logs(["git", "submodule", "add", "--depth", "1", "https://github.com/dynod/nmk-workspace.git", "some/sub/folder"], cwd=self.test_folder)
        run_with_logs(["git", "submodule", "add", "--depth", "1", "https://github.com/dynod/empty-project.git", "some/empty"], cwd=self.test_folder)

        # Check submodules list
        self.nmk(p, extra_args=["--print", "workspaceSubProjects"])
        self.check_logs(
            [
                "Sub-project some/empty does not have some of expected files (nmk.yml), skipping it.",
                'Config dump: { "workspaceSubProjects": [ "some/sub/folder" ] }',
            ],
            check_order=True,
        )

        # Check python subprojects list
        self.nmk(p, extra_args=["--print", "workspacePythonSubProjects"])
        self.check_logs(
            [
                "Sub-project some/empty does not have some of expected files (nmk.yml, pyproject.toml), skipping it.",
                'Config dump: { "workspacePythonSubProjects": [ "some/sub/folder" ] }',
            ],
            check_order=True,
        )

        # Check python subprojects packages list
        self.nmk(p, extra_args=["--print", "workspacePythonSubProjectsPackages"])
        self.check_logs(
            ['Config dump: { "workspacePythonSubProjectsPackages": [ "nmk-workspace" ] }'],
        )

        # Generate python project file
        self.nmk(p, extra_args=["py.project"])
        assert (self.test_folder / "pyproject.toml").is_file()
        project_file_content = (self.test_folder / "pyproject.toml").read_text().splitlines()
        assert 'members = ["some/sub/folder"]' in project_file_content

    def run_workspace_task(self, task: str, extra_config: dict[str, Any] | None = None, expected_rc: int = 0, extra_sub_projects: list[str] | None = None):
        sub_projects = ["libs/foo", "tools/bar"] + (extra_sub_projects if extra_sub_projects else [])
        for sub_project in sub_projects:
            sub_p_folder = self.test_folder / sub_project
            sub_p_folder.mkdir(parents=True, exist_ok=True)
            template = self.template(f"{sub_p_folder.name}.yml")
            if not template.is_file():
                template = self.template("default.yml")
            shutil.copy(template, sub_p_folder / "nmk.yml")

        p = self.prepare_project("ref_workspace.yml")
        whole_extra_config = {
            "workspaceSubProjects": sub_projects,
            "workspaceSubModules": sub_projects,
            "workspaceBuildExtraArgs": "--skip setup --config gitEnableDirtyCheck=false",
            "workspaceDisableLocalTasks": False,
            "gitEnableDirtyCheck": False,
        }
        if extra_config:
            whole_extra_config.update(extra_config)
        self.nmk(
            p,
            extra_args=[task, "--skip", "setup", "--config", json.dumps(whole_extra_config)],
            expected_rc=expected_rc,
        )

    def test_subprojects_clean(self):
        self.run_workspace_task("clean")

    def test_subprojects_package(self):
        self.run_workspace_task("package")

    def test_subprojects_tests_default(self):
        self.run_workspace_task("tests")

        # Some tests are expected to fail, but without raising an error
        self.check_logs("!! Failed to build sub-project: libs/foo !!")

    def test_subprojects_tests_explode(self):
        self.run_workspace_task("tests", {"workspaceBuildIgnoreFailures": {"tests": False}}, expected_rc=1)

        # Some tests are expected to fail, but without raising an error
        self.check_logs("!! Failed to build sub-project: libs/foo !!")

    def test_subprojects_clean_duplicate(self):
        self.run_workspace_task("clean", {"workspaceSubProjects": ["libs/foo", "libs/foo"]})

    def test_subprojects_clean_exclude(self):
        self.run_workspace_task("clean", {"workspaceSubProjectsToExclude": ["libs/foo"]})
        self.check_logs(">> skipped (excluded)")

    def test_subprojects_sync(self, monkeypatch: pytest.MonkeyPatch):
        real_run = subprocess.run
        checkout_args: list[list[str]] = []

        def fake_git(args: list[str], *other_args: Any, **kwargs: Any) -> subprocess.CompletedProcess[str]:
            if args[:2] == ["git", "for-each-ref"]:
                return subprocess.CompletedProcess(args, 0, " 'origin/foo'\n origin\n HEAD", "")
            if args[:2] == ["git", "checkout"]:
                checkout_args.append(list(args))
                return subprocess.CompletedProcess(args, 0, "", "")
            return real_run(args, *other_args, **kwargs)  # type: ignore

        monkeypatch.setattr(subprocess, "run", fake_git)

        self.run_workspace_task("workspace.sync")
        self.check_logs(
            [
                "INFO 📚.🔄 - >> libs/foo: foo",
                "INFO 📚.🔄 - >> tools/bar: foo",
            ]
        )
        assert len(checkout_args) == 2
        assert all(args == ["git", "checkout", "-B", "foo", "origin/foo"] for args in checkout_args)

    def test_subprojects_sync_unknown_branch(self, monkeypatch: pytest.MonkeyPatch):
        real_run = subprocess.run

        def fake_git(args: list[str], *other_args: Any, **kwargs: Any) -> subprocess.CompletedProcess[str]:
            if args[:2] == ["git", "for-each-ref"]:
                return subprocess.CompletedProcess(args, 1, "", "error: refname not found\n")
            return real_run(args, *other_args, **kwargs)  # type: ignore

        monkeypatch.setattr(subprocess, "run", fake_git)

        self.run_workspace_task("workspace.sync")
        self.check_logs(
            [
                "WARNING ❗ - >> libs/foo: failed to determine branch, skipping checkout",
                "WARNING ❗ - >> tools/bar: failed to determine branch, skipping checkout",
            ]
        )

    def test_subprojects_sync_multiple_branches(self, monkeypatch: pytest.MonkeyPatch):
        real_run = subprocess.run

        def fake_git(args: list[str], *other_args: Any, **kwargs: Any) -> subprocess.CompletedProcess[str]:
            if args[:2] == ["git", "for-each-ref"]:
                return subprocess.CompletedProcess(args, 0, " origin/foo\n origin/bar\n", "")
            return real_run(args, *other_args, **kwargs)  # type: ignore

        monkeypatch.setattr(subprocess, "run", fake_git)

        self.run_workspace_task("workspace.sync")
        self.check_logs(
            [
                "WARNING ❗ - >> libs/foo: ambiguous branches (origin/foo, origin/bar), skipping checkout",
                "WARNING ❗ - >> tools/bar: ambiguous branches (origin/foo, origin/bar), skipping checkout",
            ]
        )

    def test_subprojects_version(self, monkeypatch: pytest.MonkeyPatch):
        # Fake version by subproject
        real_run = subprocess.run

        def fake_git(args: list[str], cwd: Path, *other_args: Any, **kwargs: Any) -> subprocess.CompletedProcess[str]:
            if args[:1] == ["nmk"]:
                out_path = cwd / "out"
                out_path.mkdir(parents=True, exist_ok=True)
                if cwd.name == "dirty":
                    (out_path / ".gitversion").write_text("1.2.3-3-g123456-dirty")
                elif cwd.name == "good":
                    (out_path / ".gitversion").write_text("4.5.6")
                elif cwd.name == "nontagged":
                    (out_path / ".gitversion").write_text("7.8.9-g6546")
                elif cwd.name == "noversion":
                    pass
                else:
                    return real_run(args, *other_args, cwd=cwd, **kwargs)  # type: ignore
                return subprocess.CompletedProcess(args, 0, "", "")
            return real_run(args, *other_args, **kwargs)  # type: ignore

        monkeypatch.setattr(subprocess, "run", fake_git)

        self.run_workspace_task("workspace.versions", extra_sub_projects=["noversion", "good", "dirty", "nontagged"])
