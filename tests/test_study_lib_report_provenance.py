"""Shared study helpers: lib/report.py (section headers) and lib/provenance.py (git)."""
from __future__ import annotations

import subprocess

import pytest

from scripts.backtest_study.lib import provenance, report


def test_hdr_prints_blank_line_rule_title_rule(capsys):
    report.hdr("A TITLE")
    assert capsys.readouterr().out == "\n" + "=" * 78 + "\nA TITLE\n" + "=" * 78 + "\n"


def test_hdr100_is_the_same_header_with_a_100_column_rule(capsys):
    report.hdr100("A TITLE")
    assert capsys.readouterr().out == "\n" + "=" * 100 + "\nA TITLE\n" + "=" * 100 + "\n"


@pytest.mark.parametrize("fn", ["hdr", "hdr100"])
def test_hdr_matches_the_old_per_study_copies(fn, capsys):
    """The two print forms the studies used (f-string and three prints) agree."""
    getattr(report, fn)("T")
    width = 78 if fn == "hdr" else 100
    got = capsys.readouterr().out
    print()
    print("=" * width)
    print("T")
    print("=" * width)
    assert got == capsys.readouterr().out


def test_hdr_is_the_one_implementation_in_the_studies():
    from scripts.backtest_study.f2_management import volume_signal
    from scripts.backtest_study.f1_selection.benchmark import focus_list
    assert volume_signal.hdr is report.hdr
    assert focus_list.hdr is report.hdr100


def test_repo_root_is_the_checkout_root():
    assert (provenance.REPO_ROOT / "CLAUDE.md").exists()


def _fake_run(monkeypatch, result=None, exc=None):
    seen = {}

    def run(cmd, **kw):
        seen["cmd"], seen["kw"] = cmd, kw
        if exc:
            raise exc
        return subprocess.CompletedProcess(cmd, 0, stdout=result, stderr="")
    monkeypatch.setattr(provenance.subprocess, "run", run)
    return seen


def test_git_strips_output_and_runs_in_the_repo_root(monkeypatch):
    seen = _fake_run(monkeypatch, result="abc1234\n")
    assert provenance.git("rev-parse", "--short", "HEAD") == "abc1234"
    assert seen["cmd"] == ["git", "rev-parse", "--short", "HEAD"]
    assert seen["kw"]["cwd"] == provenance.REPO_ROOT
    assert seen["kw"]["timeout"] == 10


def test_git_honours_an_explicit_root(monkeypatch, tmp_path):
    seen = _fake_run(monkeypatch, result="x")
    provenance.git("status", root=tmp_path)
    assert seen["kw"]["cwd"] == tmp_path


def test_git_returns_question_mark_on_any_error(monkeypatch):
    _fake_run(monkeypatch, exc=subprocess.TimeoutExpired("git", 10))
    assert provenance.git("status") == "?"


def test_git_blank_returns_empty_on_oserror_and_has_no_timeout(monkeypatch):
    seen = _fake_run(monkeypatch, result=" v \n")
    assert provenance.git_blank("describe") == "v"
    assert "timeout" not in seen["kw"] and seen["kw"]["check"] is False
    _fake_run(monkeypatch, exc=FileNotFoundError("no git"))
    assert provenance.git_blank("describe") == ""


def test_git_blank_does_not_swallow_non_oserror(monkeypatch):
    _fake_run(monkeypatch, exc=RuntimeError("boom"))
    with pytest.raises(RuntimeError):
        provenance.git_blank("describe")


def test_git_works_for_real_in_the_repo():
    assert provenance.git("rev-parse", "--is-inside-work-tree") in {"true", "?"}
