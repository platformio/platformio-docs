// Checks that every option page of platformio.ini and library.json has a
// front matter `description` and at least one fenced code block (an example).
// Group overview pages (`index.md`, `*-options.md`) are skipped.
//
// Usage: node scripts/check-option-pages.mjs
// Exits with 1 and lists each file and reason when a page fails.

import {readdirSync, readFileSync} from 'node:fs';
import {join, relative} from 'node:path';
import {fileURLToPath} from 'node:url';

const root = join(fileURLToPath(new URL('.', import.meta.url)), '..');
const folders = [
  'docs/reference/platformio-ini/env',
  'docs/reference/platformio-ini/platformio',
  'docs/reference/library-json',
];

function* optionPages(dir) {
  for (const entry of readdirSync(dir, {withFileTypes: true})) {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) {
      // Subfolders of library-json (build/, export/) hold option pages too;
      // the platformio.ini folders are walked separately
      if (dir.endsWith('library-json')) yield* optionPages(path);
    } else if (
      /\.mdx?$/.test(entry.name) &&
      !/^index\.mdx?$/.test(entry.name) &&
      !/-options\.mdx?$/.test(entry.name)
    ) {
      yield path;
    }
  }
}

function problems(text) {
  const found = [];
  const frontMatter = text.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n/);
  // The value without its quotes: `description: ""` counts as missing
  const description = (frontMatter?.[1].match(/^description:(.*)$/m)?.[1] ?? '')
    .trim()
    .replace(/^(["'])(.*)\1$/, '$2');
  if (!description.trim()) {
    found.push('no front matter `description`');
  }
  const body = frontMatter ? text.slice(frontMatter[0].length) : text;
  if (!/^ {0,3}(```|~~~)/m.test(body)) {
    found.push('no fenced code block (add an `## Example`)');
  }
  return found;
}

const failures = [];
let checked = 0;
for (const folder of folders) {
  for (const path of optionPages(join(root, folder))) {
    checked += 1;
    for (const reason of problems(readFileSync(path, 'utf8'))) {
      failures.push(`${relative(root, path)}: ${reason}`);
    }
  }
}

if (failures.length) {
  console.error(failures.join('\n'));
  console.error(
    `\n${failures.length} problem(s) in ${checked} option pages. ` +
      'Every option page needs a front matter `description` and an example ' +
      'in a fenced code block.',
  );
  process.exit(1);
}
console.log(`All ${checked} option pages have a description and an example.`);
