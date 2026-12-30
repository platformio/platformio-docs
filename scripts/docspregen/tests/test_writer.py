# Copyright (c) 2014-present PlatformIO <contact@piolabs.com>
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import pytest
from click import ClickException

from docspregen import paths, writer


def test_write_doc_creates_the_page(content_dir):
    writer.write_doc("hardware/boards/x/y", "# Y\n\n\n")
    page = content_dir / "hardware" / "boards" / "x" / "y.md"
    assert page.read_text() == "# Y\n"
    assert writer.changed_paths() == [str(page)]


def test_write_doc_drops_the_duplicate_with_the_other_extension(content_dir):
    (content_dir / "hardware" / "platforms").mkdir(parents=True)
    stale = content_dir / "hardware" / "platforms" / "p.md"
    stale.write_text("old")
    (content_dir / "hardware" / "platforms" / "p.mdx").write_text("old")
    writer.write_doc("hardware/platforms/p", "new")
    assert not stale.exists()
    assert (content_dir / "hardware" / "platforms" / "p.mdx").read_text() == "new\n"


def test_unchanged_file_is_not_reported(content_dir):
    writer.write_doc("a", "text")
    writer.configure(check=False)
    writer.write_doc("a", "text")
    assert writer.changed_paths() == []


def test_check_mode_writes_nothing(content_dir):
    (content_dir / "a.md").write_text("old\n")
    writer.configure(check=True)
    writer.write_doc("a", "new")
    writer.write_doc("b", "new")
    assert (content_dir / "a.md").read_text() == "old\n"
    assert not (content_dir / "b.md").exists()
    assert writer.changed_paths() == [
        str(content_dir / "a.md"),
        str(content_dir / "b.md"),
    ]


def test_replace_generated_tail_keeps_the_head(content_dir):
    page = content_dir / "a.md"
    page.write_text("Head\n\n%s\n\nold tail\n" % paths.GENERATED_MARKER)
    writer.replace_generated_tail("a", ["one", "two"])
    assert page.read_text() == "Head\n\n%s\n\none\n\ntwo\n" % paths.GENERATED_MARKER


def test_replace_generated_tail_needs_the_marker(content_dir):
    (content_dir / "a.md").write_text("no marker")
    with pytest.raises(ClickException):
        writer.replace_generated_tail("a", ["x"])
