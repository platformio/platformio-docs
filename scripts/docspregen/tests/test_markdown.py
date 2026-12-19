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

from docspregen import paths
from docspregen.markdown import (
    front_matter,
    import_partials,
    link,
    md_escape,
    md_table,
    ref,
)


def test_md_escape_special_characters():
    assert md_escape("a*b [c] `d`") == "a\\*b \\[c\\] \\`d\\`"
    assert md_escape("  many   spaces\n here ") == "many spaces here"
    assert md_escape(None) == ""


def test_md_escape_underscores_only_at_word_edges():
    assert md_escape("board_build") == "board_build"
    assert md_escape("_private") == "\\_private"


def test_md_escape_pipe_only_in_tables():
    assert md_escape("a|b") == "a|b"
    assert md_escape("a|b", table=True) == "a\\|b"


def test_md_table():
    assert md_table(["A", "B"], [["1", "2"], ["3", "4"]]) == (
        "| A | B |\n|---|---|\n| 1 | 2 |\n| 3 | 4 |"
    )


def test_front_matter():
    assert front_matter("Title", "About", displayed_sidebar="hardware") == (
        "---\n"
        'title: "Title"\n'
        'custom_edit_url: "%s"\n'
        'description: "About"\n'
        'displayed_sidebar: "hardware"\n'
        "---" % paths.EDIT_URL
    )


def test_front_matter_without_description():
    assert "description" not in front_matter("Title")


def test_import_partials_sorted_by_kind():
    assert import_partials({"extra": "_a-extra.md", "debug": "_a-debug.md"}) == (
        "import DebugExtra from './_a-debug.md';\n" "import Extra from './_a-extra.md';"
    )


def test_link_is_relative_to_the_page(content_dir):
    assert link("hardware/boards/uno", "hardware/platforms/atmelavr", "AVR") == (
        "[AVR](../platforms/atmelavr.md)"
    )
    assert link("hardware/index", "hardware/boards/index", "Boards") == (
        "[Boards](./boards/index.md)"
    )


def test_link_keeps_anchor_and_existing_extension(content_dir):
    (content_dir / "guides").mkdir()
    (content_dir / "guides" / "page.mdx").write_text("")
    assert link("hardware/a", "guides/page#top", "Page") == (
        "[Page](../guides/page.mdx#top)"
    )
    assert link("hardware/a", "guides/page", "Page", anchor="x") == (
        "[Page](../guides/page.mdx#x)"
    )


def test_ref_uses_the_text_of_the_target(content_dir):
    assert ref("hardware/boards/uno", "cmd_boards") == (
        "[pio boards](../../reference/cli/pio-boards.md)"
    )
