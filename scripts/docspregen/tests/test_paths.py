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


def test_slugify():
    assert paths.slugify("Atmel_AVR.v2") == "atmel-avr-v2"


def test_doc_paths():
    assert paths.platform_doc("ststm32") == "hardware/platforms/ststm32"
    assert paths.framework_doc("Arduino") == "hardware/frameworks/arduino"
    assert paths.board_doc("atmel_avr", "uno") == "hardware/boards/atmel-avr/uno"
    assert paths.debug_probe_doc("jlink") == "debugging/probes/jlink"


def test_partials_and_extension(content_dir):
    directory = content_dir / "hardware" / "platforms"
    directory.mkdir(parents=True)
    assert paths.partials_for("hardware/platforms/native") == {}
    assert paths.doc_file("hardware/platforms/native") == (
        "hardware/platforms/native.md"
    )
    (directory / "_native-extra.md").write_text("")
    assert paths.partials_for("hardware/platforms/native") == {
        "extra": "_native-extra.md"
    }
    assert paths.doc_file("hardware/platforms/native") == (
        "hardware/platforms/native.mdx"
    )
    # An existing page keeps its extension
    (directory / "native.md").write_text("")
    assert paths.doc_file("hardware/platforms/native") == (
        "hardware/platforms/native.md"
    )


def test_registry_package_url():
    assert paths.registry_package_url("library", "a", "b") == (
        paths.REGISTRY_URL + "/libraries/a/b"
    )
    assert paths.registry_package_url("tool", "a", "b") == (
        paths.REGISTRY_URL + "/tools/a/b"
    )


def test_campaign_url():
    assert paths.campaign_url("https://example.com/a") == (
        "https://example.com/a?utm_source=docs.piolabs.com&utm_medium=docs"
    )
    assert paths.campaign_url("https://example.com/a?x=1#h", "github", "examples") == (
        "https://example.com/a?x=1&utm_source=github&utm_medium=examples#h"
    )
