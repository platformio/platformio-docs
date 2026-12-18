// Writes the star count of platformio/platformio-core for the navbar to
// src/generated/github-stars.json. Never fails the build: when GitHub cannot be
// reached, it warns and writes FALLBACK.

import {mkdir, writeFile} from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const TARGET = path.join(ROOT, 'src', 'generated', 'github-stars.json');
const API = 'https://api.github.com/repos/platformio/platformio-core';
const FALLBACK = '9.7K';

export function formatStars(count) {
  if (count < 1000) return String(count);
  if (count < 10000) return `${(Math.floor(count / 100) / 10).toFixed(1)}K`;
  return `${Math.round(count / 1000)}K`;
}

async function fetchStars() {
  const headers = {Accept: 'application/vnd.github+json'};
  if (process.env.GITHUB_TOKEN) {
    headers.Authorization = `Bearer ${process.env.GITHUB_TOKEN}`;
  }
  const response = await fetch(API, {
    headers,
    signal: AbortSignal.timeout(10000),
  });
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  const {stargazers_count: count} = await response.json();
  if (!Number.isInteger(count)) throw new Error('no stargazers_count in response');
  return formatStars(count);
}

let stars = FALLBACK;
try {
  stars = await fetchStars();
  console.log(`[github-stars] ${stars}`);
} catch (error) {
  console.warn(`[github-stars] cannot fetch ${API}: ${error.message}; using ${FALLBACK}`);
}
await mkdir(path.dirname(TARGET), {recursive: true});
await writeFile(TARGET, JSON.stringify({stars}) + '\n');
