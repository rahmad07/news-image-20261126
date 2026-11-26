# Submit steps — News Image 26 Nov (news-image-20261126)

Parent agent: run bundle, check and submit from here. Do NOT re-run the
generator; the entry is built. Submit the HEAD commit of main.

- Repo URL: https://github.com/rahmad07/news-image-20261126
- Code commit: 75d8ee8 (first commit: main.py, generate.py, entry.png,
  README.md, LICENSE, owner.json, .makefun/owner.json, prompt.txt)
- Submitted commit: HEAD of main (this file was added in a later commit;
  verify with `git -C ~/workspace/news-image-20261126 log --oneline -1`
  before submitting and use that hash for --commit)
- Builder agent/session id: f17746b9-4de5-488b-bf9f-918dd14f34fa (subagent)
- Builder session file:
  ~/agents/agent-f17746b9-4de5-488b-bf9f-918dd14f34fa/sessions/f17746b9-4de5-488b-bf9f-918dd14f34fa.jsonl
- Parent session file:
  ~/agents/agent-9258ce09-eede-4510-913d-1d7ff0a026d9/sessions/9258ce09-eede-4510-913d-1d7ff0a026d9.jsonl
- Usage file: ~/.makefun/muse-usage-news-image-20261126.jsonl
  (generate from muse.db: agent.agent_message_token_usage JOIN agent.agents)
- Kit path: ~/workspace/news-image-20261126/news-image-20261126-kit
- Prompt file: ~/workspace/news-image-20261126/prompt.txt (one line: `ikut semua`)
- Entry image: entry.png, 1024x1024, 124105 bytes (verified visually:
  masthead "The World", date "Thursday, 26 November 2026", lead story
  Trump tariffs on 14 trading partners, no clipped or overlapping text)
- Payout wallet (owner.json, key `wallet`):
  GfaCFqYQJ7DswY1Ncoh3ksed4hBzUKGMkDfFhWWopUZg
- Entries close: 28 Nov 2026 07:00 WIB. Prize $100, 50 places.
  8,194 entries at build time (26 Nov 23:06 WIB).

## 1. Bundle the transcripts (from the kit dir)

```sh
cd ~/workspace/news-image-20261126/news-image-20261126-kit
node cli/makefun.mjs bundle --repo rahmad07/news-image-20261126 --out transcripts.tar.gz \
  --session ~/agents/agent-f17746b9-4de5-488b-bf9f-918dd14f34fa/sessions/f17746b9-4de5-488b-bf9f-918dd14f34fa.jsonl \
  --no-discover --no-family \
  --parent-session ~/agents/agent-9258ce09-eede-4510-913d-1d7ff0a026d9/sessions/9258ce09-eede-4510-913d-1d7ff0a026d9.jsonl \
  --muse-usage ~/.makefun/muse-usage-news-image-20261126.jsonl \
  --harness muse --model muse-spark-1.3 --provider meta --effort default \
  --prompt-file ~/workspace/news-image-20261126/prompt.txt \
  --prompt-origin handed-off --prompt-via "ikut semua" --mcp none
```

## 2. Pre-submit check (from the kit dir)

```sh
node cli/makefun.mjs check --kit . --repo rahmad07/news-image-20261126 --transcripts transcripts.tar.gz
```

Fix every failure before submitting.

## 3. Submit (from the kit dir)

```sh
node cli/makefun.mjs submit --competition news-image-20261126 \
  --repo-url https://github.com/rahmad07/news-image-20261126 \
  --commit <HEAD sha> --title "The World — 26 November 2026" \
  --bundle transcripts.tar.gz --keypair <makefun payout keypair>
```

`--keypair` is the make.fun payout keypair (the one whose wallet is
GfaCFqYQJ7DswY1Ncoh3ksed4hBzUKGMkDfFhWWopUZg). Record the submission ID
and claim code privately afterwards.
