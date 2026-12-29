import inchpy.main as app


def test_replace_placeholders(tmp_path):
    project_dir = tmp_path / "my_project"
    project_dir.mkdir()

    readme = project_dir / "README.md"
    readme.write_text("# {{PROJECT_NAME}}", encoding="utf-8")

    app.replace_placeholders(project_dir, "my_project")

    assert readme.read_text(encoding="utf-8") == "# my_project"


def test_create_project_success(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    template_dir = tmp_path / "templates"
    template_dir.mkdir()

    readme = template_dir / "README.md"
    readme.write_text("# {{PROJECT_NAME}}", encoding="utf-8")

    monkeypatch.setattr(app, "template_dir", template_dir)

    git_calls = []

    def mock_run(*args, **kwargs):
        git_calls.append((args, kwargs))

    monkeypatch.setattr(app.subprocess, "run", mock_run)

    app.create_project("demo")

    project_dir = tmp_path / "demo"

    assert project_dir.exists()
    assert (project_dir / "README.md").read_text(encoding="utf-8") == "# demo"

    assert len(git_calls) == 1
    assert git_calls[0][0][0] == ["git", "init"]


def test_create_project_already_exists(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    project_dir = tmp_path / "demo"
    project_dir.mkdir()

    monkeypatch.setattr(
        app,
        "subprocess",
        type(
            "MockSubprocess",
            (),
            {
                "run": staticmethod(
                    lambda *args, **kwargs: (_ for _ in ()).throw(
                        AssertionError("Git should not run")
                    )
                )
            },
        ),
    )

    app.create_project("demo")

    assert project_dir.exists()


def test_unknown_command(monkeypatch):
    monkeypatch.setattr(
        "sys.argv",
        ["inchpy", "invalid", "demo"],
    )

    monkeypatch.setattr(app, "show_welcome", lambda: None)

    app.main()


def test_main_new_command(monkeypatch):
    monkeypatch.setattr(
        "sys.argv",
        ["inchpy", "new", "demo"],
    )

    monkeypatch.setattr(app, "show_welcome", lambda: None)

    created_projects = []

    monkeypatch.setattr(
        app,
        "create_project",
        lambda name: created_projects.append(name),
    )

    app.main()

    assert created_projects == ["demo"]
