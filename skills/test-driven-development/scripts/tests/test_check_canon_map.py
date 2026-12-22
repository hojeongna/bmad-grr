import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).parent.parent / "check-canon-map.py"
HEADER = "| 바꾼 코드 | 하는 일 | 정본 path:line | 따른 모양 | 다르게 한 것 · 이유 |\n|---|---|---|---|---|\n"
SOURCES = ["app/self_leader", "app/traffic_light/", "docs/code-examples.md"]


def run(tmp_path, body, sources=SOURCES):
    story = tmp_path / "story.md"
    story.write_text(body, encoding="utf-8")
    args = [a for s in sources for a in ("--source", s)]
    result = subprocess.run([sys.executable, str(SCRIPT), str(story), *args], capture_output=True, text=True)
    return result.returncode, result.stdout


def row(canon, code="`save`"):
    return f"| {code} | 저장 | {canon} | 모양 | |\n"


def test_paths_inside_sources_pass(tmp_path):
    body = HEADER + row("`app/self_leader/a.py:3`") + row("app/traffic_light/b.py:9, docs/code-examples.md:32")
    code, out = run(tmp_path, body)
    assert code == 0
    assert "CANON_MAP: ok (2 rows, 0 without canon)" in out


def test_other_module_as_canon_fails(tmp_path):
    code, out = run(tmp_path, HEADER + row("`app/tutoring/planning/schedule/assembly.py:10`"))
    assert code == 1
    assert "app/tutoring/planning/schedule/assembly.py is outside" in out


def test_one_outside_path_in_a_mixed_cell_fails(tmp_path):
    code, _ = run(tmp_path, HEADER + row("app/self_leader/a.py:3 · app/tutoring/b.py:4"))
    assert code == 1


def test_folder_with_same_prefix_or_parent_escape_is_outside(tmp_path):
    assert run(tmp_path, HEADER + row("app/self_leader_old/a.py:3"))[0] == 1
    assert run(tmp_path, HEADER + row("app/self_leader/../term/a.py:3"))[0] == 1


def test_no_canon_row_passes_and_is_listed_even_with_a_reference(tmp_path):
    code, out = run(tmp_path, HEADER + row("없음 (참고: app/tutoring/b.py:4)", code="`chat`"))
    assert code == 0
    assert "NO CANON line 3: `chat`" in out


def test_empty_cell_or_missing_table_fails(tmp_path):
    assert run(tmp_path, HEADER + row(""))[0] == 1
    assert run(tmp_path, "# Story\n\n| a | b |\n|---|---|\n| 1 | 2 |\n")[0] == 1


def test_pipe_inside_code_does_not_shift_columns(tmp_path):
    code, _ = run(tmp_path, HEADER + row("app/self_leader/a.py:3", code="`find(x: int | None)`"))
    assert code == 0
