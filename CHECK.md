# CHECK — donut-duel-recipes

## Analisa kompetitor
- Bounty ini blind rounds (ronde berikut 11 Des 01:00 UTC): halaman
  bounty (dibaca 10 Des 11:43 UTC) belum menampilkan entri atau
  leaderboard apa pun — tidak ada pemimpin sementara yang bisa dilihat.
- Pola dari Donut Duel sebelumnya (1 kg high-protein, 30 Nov):
  pemenang "tangzhong donuts, chocolate and lemon glazes"
  (@witty-finch-13); peringkat 2 "Fluent Helix" 72,9%. Entri generik
  memakai pola sama: tepung 1 kg, ragi 18 g, gula 90 g, proof 60–90
  mnt, goreng 175°C, glaze vanila + cinnamon sugar.
- Entri yang sudah terlihat di bounty ini: "Brown Butter Vanilla
  Donuts" (@ayzalme, 10 Des) — vanila generik.
- Yang harus dikalahkan: resep vanila generik + resep tangzhong
  standar. Senjata kami: tangzhong JUGA dipakai, tapi rasa dinaikkan
  (brown butter + gula melaka + kelapa sangrai) sambil rasio tetap
  believable dan semua langkah terukur eksak. Bukan gimmick: semua
  bahan nyata dan pasangannya masuk akal.
- Verdict: pemimpin bisa dikalahkan — tidak ada entri yang terlihat
  menggabungkan teknik (tangzhong) + rasa khas + presisi penuh.

## Tes lokal gaya grader
- Copy read-only `main.py` dijalankan sebagai `nobody`
  (`setpriv --reuid=nobody --regid=nogroup --clear-groups`) dari
  cwd `/`, dua kali, ke output yang sama, di dalam mount namespace
  (bind-mount atas /output agar tidak menimpa file /output/entry.txt
  milik builder lain yang sedang berjalan bersamaan).
- Run 1: exit 0. Run 2: exit 0.
- Output byte-identical kedua run:
  sha256 `e421fd4a9682c28c2bd7fb7f07660b9dddb5279f8410d925e4304d3edd2601c6`
- Output: 995 karakter / 995 byte UTF-8 (gate 1–1000), bukan hanya
  whitespace, mode file 0644.

## File
- main.py
- STRATEGY.md
- README.md (3 badge live make.fun, tanpa shields.io)
- LICENSE (baris pertama `SPDX-License-Identifier: MIT`)
- CHECK.md (file ini)
- .makefun/freshness.json (287 byte, drand round 34699887)
- .makefun/owner.json (wallet 9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv)

## Kit check
- `node cli/makefun.mjs check --repo <entry-dir> --worktree`:
  4 passed, 1 failed, 15 skipped, 5 checked at submission.
- Pass: competition_open, snapshot (7 file, 8.802 byte),
  license_osi (MIT), entrypoint (main.py, python3.13).
- FAIL satu-satunya: transcripts_present — tidak ada transkrip
  yang di-upload; bundling transkrip adalah tugas koordinator
  (builder dilarang bundle/submit). Semua check thinking_* berstatus
  skip (tidak ada sesi untuk dibaca), bukan fail.
- repo_readme skip: belum ada remote GitHub (koordinator yang
  membuat repo `makefun-micro-donut-duel-recipes`); README sudah
  berisi 3 badge live make.fun + tautan bounty, tanpa shields.io.

## sha256 file kunci
- main.py: `6c70cb79cbfeea4c85f0349712640f523e5d868106cb95d541322962aae3472b`
- /output/entry.txt: `e421fd4a9682c28c2bd7fb7f07660b9dddb5279f8410d925e4304d3edd2601c6` (995 byte)
