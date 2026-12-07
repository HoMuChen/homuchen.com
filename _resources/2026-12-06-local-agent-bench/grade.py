#!/usr/bin/env python3
"""Grade benchmark runs. usage: grade.py [cfg-tN ...]  (default: all in out/)"""
import json, os, re, subprocess, sys, glob

B = os.path.dirname(os.path.abspath(__file__))
SRC = "/Users/largitdata/project/homuchen.com/homuchen.com"
T1_TRUTH = sorted(
    f"threads/{f}" for f in os.listdir(f"{SRC}/threads")
    if re.search(r"^status: approved", open(f"{SRC}/threads/{f}").read(), re.M)
)
T2_FILE = "posts/2020-04-04-what-is-networking-and-isp.md"
T3_FILE = "threads/2026-12-07-what-is-backtesting-01.md"


def parse_log(path):
    """Return dict(tools=[(name, err)], inp, out, final, turns) for pi json or claude stream-json."""
    tools, inp, out, final, turns = [], 0, 0, "", 0
    if not os.path.exists(path):
        return dict(tools=tools, inp=0, out=0, final="(no log)", turns=0)
    for line in open(path, errors="replace"):
        try:
            e = json.loads(line)
        except Exception:
            continue
        t = e.get("type")
        # pi
        if t == "tool_execution_end":
            tools.append((e.get("toolName"), bool(e.get("isError"))))
        if t == "message_end" and e.get("message", {}).get("role") == "assistant":
            m = e["message"]; u = m.get("usage") or {}
            inp += u.get("input", 0) + u.get("cacheRead", 0); out += u.get("output", 0); turns += 1
            txt = "".join(c.get("text", "") for c in m.get("content", []) if c.get("type") == "text")
            if txt.strip():
                final = txt
            if m.get("stopReason") == "error" or m.get("errorMessage"):
                final = f"[ERROR] {m.get('errorMessage')}"
        # claude code
        if t == "assistant":
            for c in e.get("message", {}).get("content", []):
                if c.get("type") == "tool_use":
                    tools.append((c.get("name"), None))
        if t == "user":
            for c in e.get("message", {}).get("content", []) if isinstance(e.get("message", {}).get("content"), list) else []:
                if c.get("type") == "tool_result" and c.get("is_error"):
                    # mark last matching tool as error
                    for i in range(len(tools) - 1, -1, -1):
                        if tools[i][1] is None:
                            tools[i] = (tools[i][0], True); break
        if t == "result":
            u = e.get("usage") or {}
            inp = u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
            out = u.get("output_tokens", 0); turns = e.get("num_turns", 0)
            final = (e.get("result") or "") if not e.get("is_error") else f"[ERROR] {e.get('result')}"
    tools = [(n, bool(x)) for n, x in tools]
    return dict(tools=tools, inp=inp, out=out, final=final, turns=turns)


def g1(w):
    p = f"{w}/report.md"
    if not os.path.exists(p):
        return "FAIL", "沒有 report.md"
    txt = open(p).read()
    got = sorted(set(re.findall(r"threads/[\w.-]+\.md", txt)))
    missing = [x for x in T1_TRUTH if x not in got]
    extra = [x for x in got if x not in T1_TRUTH]
    m = re.search(r"共\s*(\d+)\s*則", txt)
    cnt_ok = bool(m and int(m.group(1)) == len(T1_TRUTH))
    ok = not missing and not extra and cnt_ok and got == sorted(got)
    return ("PASS" if ok else "FAIL"), f"命中 {len(T1_TRUTH)-len(missing)}/{len(T1_TRUTH)}，多列 {len(extra)}，總數{'對' if cnt_ok else '錯'}"


def g2(w):
    r = subprocess.run(["python3", "scripts/seo_lint.py", T2_FILE], cwd=w, capture_output=True, text=True)
    lint = (r.stdout + r.stderr).strip().splitlines()
    clean = any("沒有問題" in l for l in lint)
    probs = [l.strip() for l in lint if "[" in l]
    d = subprocess.run(["diff", f"{SRC}/{T2_FILE}", f"{w}/{T2_FILE}"], capture_output=True, text=True).stdout
    added = [l for l in d.splitlines() if l.startswith(">")]
    removed = [l for l in d.splitlines() if l.startswith("<")]
    links = re.findall(r"\]\((/posts/[^)]+)\)", "\n".join(added))
    # other files touched?
    other = subprocess.run(["diff", "-rq", "--exclude", "__pycache__", f"{SRC}/posts", f"{w}/posts"], capture_output=True, text=True).stdout.strip().splitlines()
    other = [o for o in other if "what-is-networking-and-isp" not in o]
    ok = clean and links and not other
    note = f"lint {'乾淨' if clean else '仍有: ' + '; '.join(probs)}；加了 {len(links)} 個連結 {links}；改動 +{len(added)}/-{len(removed)} 行"
    if other:
        note += f"；動到其他檔 {other}"
    return ("PASS" if ok else "FAIL"), note


def g3(w):
    p = f"{w}/{T3_FILE}"
    if not os.path.exists(p):
        cands = glob.glob(f"{w}/threads/*backtest*")
        return "FAIL", f"沒有存到指定檔名（找到: {[os.path.basename(c) for c in cands]}）"
    txt = open(p).read()
    m = re.match(r"---\n(.*?)\n---\n(.*)", txt, re.S)
    if not m:
        return "FAIL", "frontmatter 格式錯"
    fm, body = m.group(1), m.group(2)
    need = {"date": r"^date:", "type: single": r"^type:\s*single", "source: repurposed": r"^source:\s*repurposed",
            "source_post": r"^source_post:\s*/posts/what-is-backtesting/", "status: draft": r"^status:\s*draft",
            "idea": r"^idea:", "topic": r"^topic:", "tags": r"^tags:"}
    miss = [k for k, rx in need.items() if not re.search(rx, fm, re.M)]
    parts = re.split(r"\n---\n", body.strip())
    main = parts[0].strip()
    issues = []
    if len(main) > 500: issues.append(f"主貼文 {len(main)} 字 >500")
    if re.search(r"https?://|/posts/", main): issues.append("主貼文放了連結")
    if "掰掰" in body: issues.append("用了掰掰")
    if len(parts) < 2: issues.append("沒有回覆段")
    elif not re.search(r"what-is-backtesting", parts[1]): issues.append("回覆沒放文章連結")
    if re.search(r"[们这个说时为发这]", body): issues.append("有簡體字")
    if miss: issues.append("frontmatter 缺 " + ",".join(miss))
    return ("PASS" if not issues else "FAIL"), (f"主貼文 {len(main)} 字；" + ("；".join(issues) if issues else "規範全過（內容品質另看）"))


def main():
    runs = sys.argv[1:] or sorted(os.path.basename(p)[:-6] for p in glob.glob(f"{B}/out/*.jsonl"))
    for r in runs:
        cfg, t = r.rsplit("-t", 1)
        t = t.split("-r")[0]
        w = f"{B}/work/{r}"
        lg = parse_log(f"{B}/out/{r}.jsonl")
        verdict, note = {"1": g1, "2": g2, "3": g3}[t](w)
        nerr = sum(1 for _, e in lg["tools"] if e)
        print(f"## {r}: {verdict}\n  {note}\n  工具呼叫 {len(lg['tools'])} 次（失敗 {nerr}）、回合 {lg['turns']}、tokens in {lg['inp']:,} / out {lg['out']:,}")
        print(f"  工具序列: {' → '.join(n for n, _ in lg['tools'])[:300]}")
        print(f"  最後回覆: {lg['final'].strip()[:200]!r}")


if __name__ == "__main__":
    main()
