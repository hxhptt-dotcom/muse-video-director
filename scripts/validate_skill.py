import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

REQUIRED_DIRS = ["references", "templates", "examples", "experiments", "scripts"]
REQUIRED_TEMPLATES = [
    "T01-phone-candid.md",
    "T02-complex-camera-motion.md",
    "T03-multi-shot-narrative.md",
    "T04-selfie-pov-interaction.md",
    "T05-micro-expression-closeup.md",
    "T06-ancient-period-realism.md",
    "T07-custom-director.md",
    "T08-daily-beauty-vlog.md",
]
REQUIRED_SECTIONS = [
    "1. 视频技术规格",
    "2. 首帧与参考图锁定",
    "3. 人物设定",
    "4. 服装和配饰",
    "5. 场景和环境",
    "6. 光线",
    "7. 摄影机初始位置",
    "8. 逐秒分镜",
    "9. 物理反馈",
    "10. 微表情",
    "11. 音频",
    "12. 连续性要求",
    "13. 负面提示词",
]
BEST_20_IDS = [
    "2129784426859262076", "2130486932094451919", "2130484091233734780", "2113823150815453207",
    "2114963539811303572", "2108711804725813526", "2124440312429134245", "2122182874862588224",
    "2108491698712265033", "2129787995465142485", "2129756185821946318", "2130529106836221974",
    "2128308239599329358", "2116033102573347229", "2115990283431395718", "2117459617051713837",
    "2116479544127300077", "2115654641442759143", "2117928570873934003", "2130540099847033156",
]
FORBIDDEN_PERSONAL_STRINGS = [
    "C:\\Users\\hxh",
    "d:\\临时项目",
    "D:\\临时项目",
]


def fail(msg: str) -> None:
    print(f"[FAIL] {msg}")
    sys.exit(1)


def check_timeline(block: str, label: str) -> None:
    if "1. 视频技术规格" not in block or "2. 首帧与参考图锁定" not in block:
        fail(f"{label}: missing section 1 or 2")
    sec1 = block.split("1. 视频技术规格", 1)[1].split("2. 首帧与参考图锁定", 1)[0]
    dur_match = re.search(r"(\d+(?:\.\d+)?)\s*秒", sec1)
    expected_duration = float(dur_match.group(1)) if dur_match else 10.0
    if expected_duration > 12.0 + 1e-6:
        fail(f"{label}: single clip duration {expected_duration}s exceeds MUSE 12.0s limit")

    if "8. 逐秒分镜" not in block or "9. 物理反馈" not in block:
        fail(f"{label}: missing section 8 or 9")
    sec8 = block.split("8. 逐秒分镜", 1)[1].split("9. 物理反馈", 1)[0]

    shot_ranges = re.findall(r"镜头\d+｜(\d+(?:\.\d+)?)[—–-](\d+(?:\.\d+)?)秒", sec8)
    if shot_ranges:
        intervals = [(float(a), float(b)) for a, b in shot_ranges]
    else:
        line_ranges = re.findall(r"^(\d+(?:\.\d+)?)[—–-](\d+(?:\.\d+)?)秒：", sec8, flags=re.M)
        if not line_ranges:
            fail(f"{label}: no timeline intervals parsed in section 8")
        intervals = [(float(a), float(b)) for a, b in line_ranges]

    if abs(intervals[0][0] - 0.0) > 1e-6:
        fail(f"{label}: timeline does not start at 0.0 (starts at {intervals[0][0]})")
    for idx, (s, e) in enumerate(intervals):
        if e <= s:
            fail(f"{label}: invalid interval {s}-{e}")
        if idx > 0 and abs(s - intervals[idx - 1][1]) > 1e-6:
            fail(f"{label}: gap or overlap between {intervals[idx - 1][1]} and {s}")
    if abs(intervals[-1][1] - expected_duration) > 1e-6:
        fail(f"{label}: timeline does not end at {expected_duration} (ends at {intervals[-1][1]})")


def main() -> None:
    for fname in ["SKILL.md", "README.md", "README_EN.md", "LICENSE"]:
        p = ROOT / fname
        if not p.exists():
            fail(f"{fname} missing")

    skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if not skill_text.startswith("---\n"):
        fail("SKILL.md missing YAML frontmatter")
    fm_end = skill_text.find("\n---\n", 4)
    if fm_end == -1:
        fail("SKILL.md YAML frontmatter not closed")
    fm = skill_text[4:fm_end]
    if "name: muse-video-director" not in fm or "description:" not in fm:
        fail("SKILL.md frontmatter missing name or description")

    for d in REQUIRED_DIRS:
        if not (ROOT / d).is_dir():
            fail(f"Missing directory: {d}")

    for t in REQUIRED_TEMPLATES:
        p = ROOT / "templates" / t
        if not p.exists() or p.stat().st_size == 0:
            fail(f"Missing or empty template: {t}")

    for doc_name in ["SKILL.md", "README.md", "README_EN.md"]:
        doc_text = (ROOT / doc_name).read_text(encoding="utf-8")
        for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", doc_text):
            rel = m.group(1)
            if rel.startswith(("http://", "https://", "#")):
                continue
            if not (ROOT / rel).exists():
                fail(f"Broken relative link in {doc_name}: {rel}")

    case_index = (ROOT / "references" / "case-index.md").read_text(encoding="utf-8")
    for cid in BEST_20_IDS:
        if cid not in case_index:
            fail(f"case-index.md missing best case ID: {cid}")

    sim_text = (ROOT / "examples" / "simulation-tests-A-to-F.md").read_text(encoding="utf-8")
    for label in ["测试 A", "测试 B", "测试 C", "测试 D", "测试 E", "测试 F"]:
        if label not in sim_text:
            fail(f"Missing {label} in simulation-tests-A-to-F.md")

    blocks = re.findall(r"```text\n(.*?)```", sim_text, flags=re.S)
    if len(blocks) != 6:
        fail(f"Expected 6 inline prompt blocks in simulation-tests-A-to-F.md, found {len(blocks)}")
    for idx, blk in enumerate(blocks, 1):
        for sec in REQUIRED_SECTIONS:
            if sec not in blk:
                fail(f"simulation-tests-A-to-F.md block #{idx} missing section: {sec}")
        check_timeline(blk, f"simulation-tests-A-to-F.md block #{idx}")

    t08_ex = ROOT / "examples" / "output-example-t08-daily-vlog.md"
    if not t08_ex.exists():
        fail("Missing examples/output-example-t08-daily-vlog.md")
    t08_text = t08_ex.read_text(encoding="utf-8")
    t08_blocks = re.findall(r"```text\n(.*?)```", t08_text, flags=re.S)
    if len(t08_blocks) < 3:
        fail(f"Expected at least 3 prompt blocks in output-example-t08-daily-vlog.md, found {len(t08_blocks)}")
    for kw in ["禁止白屏闪白", "喘气声", "马路车流"]:
        if kw not in t08_text:
            fail(f"output-example-t08-daily-vlog.md missing v2 anti-leak constraint: {kw}")
    if not (ROOT / "experiments" / "2026-12-09-t08-vlog-v1-postmortem.md").exists():
        fail("Missing experiments/2026-12-09-t08-vlog-v1-postmortem.md")

    for ex_file in (ROOT / "examples").glob("output-example-*.md"):
        ex_blocks = re.findall(r"```text\n(.*?)```", ex_file.read_text(encoding="utf-8"), flags=re.S)
        for idx, blk in enumerate(ex_blocks, 1):
            for sec in REQUIRED_SECTIONS:
                if sec not in blk:
                    fail(f"{ex_file.name} block #{idx} missing section: {sec}")
            check_timeline(blk, f"{ex_file.name} block #{idx}")

    for ef in ["README.md", "EXPERIMENT_TEMPLATE.md", "2026-12-09-sim-smoke-test.md"]:
        if not (ROOT / "experiments" / ef).exists():
            fail(f"Missing experiments/{ef}")

    self_path = pathlib.Path(__file__).resolve()
    for fpath in ROOT.rglob("*.md"):
        if fpath.resolve() == self_path:
            continue
        content = fpath.read_text(encoding="utf-8")
        for bad in FORBIDDEN_PERSONAL_STRINGS:
            if bad in content:
                fail(f"Forbidden personal path '{bad}' found in {fpath.relative_to(ROOT)}")

    print("PASS: muse-video-director dual-host, 20 cases, 8 templates, 6 inline A-F prompts, T08 12s/20s examples, timeline math, and zero personal paths all passed.")


if __name__ == "__main__":
    main()
