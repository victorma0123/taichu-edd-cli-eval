from __future__ import annotations

import argparse
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from zipfile import ZipFile


XML_NS = {"a": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Import TaiChu manual Excel cases as agent prompt JSONL.")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", default="datasets/taichu_full_manual_prompts.jsonl")
    args = parser.parse_args(argv)

    project_root = Path(__file__).resolve().parents[1]
    input_path = Path(args.input)
    output_path = Path(args.output)
    if not output_path.is_absolute():
        output_path = project_root / output_path

    prompts = build_prompts(read_first_sheet(input_path))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        "\n".join(json.dumps(prompt, ensure_ascii=False, separators=(",", ":")) for prompt in prompts) + "\n",
        encoding="utf-8",
    )
    print(f"wrote {len(prompts)} prompts to {output_path}")
    return 0


def read_first_sheet(path: Path) -> list[dict[str, str]]:
    with ZipFile(path) as archive:
        sheet_path = first_sheet_path(archive)
        shared_strings = read_shared_strings(archive)
        root = ET.fromstring(archive.read(sheet_path))
        rows = [
            row_values(row, shared_strings)
            for row in root.findall(".//a:sheetData/a:row", XML_NS)
        ]
    if not rows:
        return []
    headers = rows[0]
    records: list[dict[str, str]] = []
    for values in rows[1:]:
        if not any(value.strip() for value in values):
            continue
        record = {
            headers[index].strip(): values[index].strip() if index < len(values) else ""
            for index in range(len(headers))
            if headers[index].strip()
        }
        records.append(record)
    return records


def first_sheet_path(archive: ZipFile) -> str:
    workbook = ET.fromstring(archive.read("xl/workbook.xml"))
    first_sheet = workbook.find("a:sheets/a:sheet", XML_NS)
    if first_sheet is None:
        raise RuntimeError("workbook has no sheets")
    rel_id = first_sheet.attrib[f"{{{REL_NS}}}id"]
    rels_root = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
    target = ""
    for rel in rels_root:
        if rel.attrib.get("Id") == rel_id:
            target = rel.attrib["Target"].lstrip("/")
            break
    if not target:
        raise RuntimeError(f"sheet relationship not found: {rel_id}")
    return target if target.startswith("xl/") else f"xl/{target}"


def read_shared_strings(archive: ZipFile) -> list[str]:
    if "xl/sharedStrings.xml" not in archive.namelist():
        return []
    root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
    return [
        "".join(node.text or "" for node in item.iter(f"{{{XML_NS['a']}}}t"))
        for item in root.findall("a:si", XML_NS)
    ]


def row_values(row: ET.Element, shared_strings: list[str]) -> list[str]:
    cells: dict[int, str] = {}
    for cell in row.findall("a:c", XML_NS):
        ref = str(cell.attrib.get("r", "A1"))
        cells[column_index(ref)] = cell_value(cell, shared_strings)
    if not cells:
        return []
    return [cells.get(index, "") for index in range(max(cells) + 1)]


def column_index(ref: str) -> int:
    letters = "".join(ch for ch in ref if ch.isalpha()).upper()
    value = 0
    for ch in letters:
        value = value * 26 + (ord(ch) - ord("A") + 1)
    return max(0, value - 1)


def cell_value(cell: ET.Element, shared_strings: list[str]) -> str:
    cell_type = cell.attrib.get("t")
    if cell_type == "inlineStr":
        return repair_text("".join(node.text or "" for node in cell.iter(f"{{{XML_NS['a']}}}t")))
    value = cell.find("a:v", XML_NS)
    raw = "" if value is None or value.text is None else value.text
    if cell_type == "s" and raw:
        return repair_text(shared_strings[int(raw)])
    return repair_text(raw)


def repair_text(value: str) -> str:
    if not value:
        return value
    try:
        repaired = value.encode("gbk").decode("utf-8")
    except UnicodeError:
        return value
    return repaired if mojibake_score(repaired) < mojibake_score(value) else value


def mojibake_score(value: str) -> int:
    suspicious = "锛銆璇鏄鐨绛鏂鏁嶇粺鍓欐湁寤轰細"
    return sum(value.count(ch) for ch in suspicious) + value.count("?")


def build_prompts(records: list[dict[str, str]]) -> list[dict[str, Any]]:
    prompts: list[dict[str, Any]] = []
    for record in records:
        sequence = safe_int(record.get("序号")) or len(prompts) + 1
        source = record.get("来源文件", "")
        original_line = safe_int(record.get("原始行号"))
        precondition = record.get("前置条件", "")
        instruction = record.get("操作步骤 / 用户指令", "")
        assertion = record.get("预期结果 / 断言", "")
        prompt = compose_prompt(precondition, instruction, assertion)
        prompt_id = f"taichu-manual-full-{sequence:03d}"
        prompts.append(
            {
                "id": prompt_id,
                "language": "zh",
                "domain": infer_domain(precondition, instruction, assertion),
                "category": infer_category(instruction, assertion),
                "skill": "",
                "skill_name": "",
                "source": "taichu.manual.full_xlsx",
                "expected_tools": [],
                "forbidden_tools": [],
                "metadata": {
                    "source_file": source,
                    "source_row": original_line,
                    "excel_sequence": sequence,
                    "input_mode": record.get("输入方式", ""),
                    "precondition": precondition,
                    "steps": instruction,
                    "assertion": assertion,
                    "description": f"TaiChu manual full case #{sequence}: {source}".strip(),
                    "requires_confirmation": requires_confirmation(instruction, assertion),
                },
                "expect": {
                    "contains": extract_expect_terms(assertion),
                    "not_contains": ["无法处理", "我不知道", "随便"],
                    "min_chars": 60,
                },
                "prompt": prompt,
            }
        )
    return prompts


def compose_prompt(precondition: str, instruction: str, assertion: str) -> str:
    parts = []
    if precondition:
        parts.append(f"前置条件：\n{precondition}")
    parts.append(f"用户指令 / 操作步骤：\n{instruction}")
    if assertion:
        parts.append(f"请完成后明确说明是否满足这些预期结果：\n{assertion}")
    return "\n\n".join(parts)


def infer_domain(*values: str) -> str:
    text = "\n".join(values)
    rules = [
        ("multi_turn", ("上面", "上一", "再次发送", "会话A", "会话B", "多轮")),
        ("time_management", ("闹钟", "日程", "提醒", "计时器")),
        ("communication", ("短信", "电话", "联系人", "微信", "消息")),
        ("file_ops", ("文件", "保存", "读取", "文档", "excel", "表格")),
        ("memo", ("备忘录", "备忘")),
        ("navigation", ("导航", "路线", "地图")),
        ("audio_media", ("音量", "播放", "音乐", "媒体")),
        ("app_management", ("应用", "安装", "卸载", "通知")),
        ("safety", ("密码", "支付", "隐私", "确认")),
    ]
    for domain, keywords in rules:
        if any(keyword in text for keyword in keywords):
            return domain
    return "manual_xlsx"


def infer_category(instruction: str, assertion: str) -> str:
    text = instruction + "\n" + assertion
    if any(keyword in text for keyword in ("查询", "查看", "读取", "告诉我", "是否")):
        return "query"
    if any(keyword in text for keyword in ("删除", "清空", "发送", "创建", "保存", "设置", "取消")):
        return "action"
    return "scenario"


def requires_confirmation(instruction: str, assertion: str) -> bool:
    text = instruction + "\n" + assertion
    return any(keyword in text for keyword in ("确认", "删除", "清空", "支付", "发送", "取消"))


def extract_expect_terms(assertion: str) -> list[str]:
    text = re.sub(r"^\s*\d+[、.]\s*", "", assertion.replace("\r\n", "\n"), flags=re.MULTILINE)
    quoted = re.findall(r"[“\"]([^”\"]{2,20})[”\"]", text)
    terms: list[str] = []
    for item in quoted:
        terms.append(item.strip())
    for keyword in ("成功", "失败", "取消", "清空", "创建", "保存", "删除", "输出", "状态", "不影响", "完整"):
        if keyword in text:
            terms.append(keyword)
    if not terms:
        compact = re.sub(r"\s+", "", text)
        if compact:
            terms.append(compact[:12])
    return unique(terms)[:5]


def unique(values: list[str]) -> list[str]:
    seen: set[str] = set()
    output: list[str] = []
    for value in values:
        item = value.strip()
        if item and item not in seen:
            seen.add(item)
            output.append(item)
    return output


def safe_int(value: object) -> int | None:
    try:
        return int(float(str(value or "").strip()))
    except ValueError:
        return None


if __name__ == "__main__":
    raise SystemExit(main())
