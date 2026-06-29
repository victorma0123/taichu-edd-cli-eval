from __future__ import annotations

import argparse
import html
import json
import statistics
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="TaiChu CLI JSONL result file.")
    parser.add_argument("--output", required=True, help="Output HTML report path.")
    parser.add_argument("--title", default="TaiChu CLI 单框架评测报告")
    parser.add_argument("--http-report", default="")
    args = parser.parse_args()

    rows = read_jsonl(Path(args.input))
    if not rows:
        raise RuntimeError(f"no JSON records found in {args.input}")
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_report(rows, args), encoding="utf-8")
    print(output)
    return 0


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        text = line.strip()
        if not text.startswith("{"):
            continue
        try:
            value = json.loads(text)
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict) and value.get("task_id"):
            rows.append(value)
    return rows


def render_report(rows: list[dict[str, Any]], args: argparse.Namespace) -> str:
    summary = build_summary(rows)
    rows_json = json.dumps(rows, ensure_ascii=False, separators=(",", ":"))
    summary_json = json.dumps(summary, ensure_ascii=False, separators=(",", ":"))
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    source = str(Path(args.input).resolve())
    http_note = (
        f'<a href="{html.escape(args.http_report)}">TaiChu HTTP 参考报告</a>'
        if args.http_report
        else "未内嵌 HTTP 数据；本报告只展示 taichu_cli，便于和 HTTP 报告并排对比。"
    )
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(args.title)}</title>
<style>
body{{margin:0;font-family:Arial,'Microsoft YaHei',sans-serif;background:#f6f7f9;color:#111827}}
header{{position:sticky;top:0;background:#fff;border-bottom:1px solid #e5e7eb;padding:20px 28px 14px;z-index:3}}
h1{{font-size:24px;margin:0 0 8px}} .meta{{font-size:13px;color:#6b7280;line-height:1.55}}
.tabs{{display:flex;gap:12px;flex-wrap:wrap;margin-top:16px}}.tabs button{{border:1px solid #cfd6df;background:#fff;border-radius:8px;padding:10px 24px;font-size:18px;color:#374151;cursor:pointer}}.tabs button.active{{background:#111827;color:#fff;border-color:#0b61d8;box-shadow:0 0 0 2px #0b61d8}}
main{{padding:18px 28px 36px}}section{{display:none}}section.active{{display:block}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}}.card{{background:#fff;border:1px solid #e5e7eb;border-radius:8px;padding:14px 16px;margin-bottom:12px}}
.label{{color:#6b7280;font-size:12px}}.value{{font-size:26px;font-weight:700;margin-top:4px}}.sub{{font-size:12px;color:#6b7280;margin-top:4px}}
.pill{{display:inline-block;border-radius:999px;padding:2px 8px;font-size:12px;background:#eef0f3;margin:2px}}.pass{{background:#dcfce7;color:#166534}}.fail{{background:#fee2e2;color:#991b1b}}.warn{{background:#fef3c7;color:#92400e}}
table{{width:100%;border-collapse:collapse;background:#fff;font-size:13px}}th,td{{border:1px solid #e5e7eb;padding:8px 10px;vertical-align:top}}th{{background:#f9fafb;cursor:pointer;position:sticky;top:96px;z-index:1}}td.num{{text-align:right;font-variant-numeric:tabular-nums}}td.case{{min-width:260px;word-break:break-word}}
.controls{{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px}}.controls input,.controls select{{border:1px solid #d1d5db;border-radius:6px;padding:8px;background:#fff}}
.barrow{{display:grid;grid-template-columns:220px 1fr 80px;gap:10px;align-items:center;margin:7px 0}}.track{{height:18px;background:#eef0f3;border-radius:4px;overflow:hidden}}.bar{{height:100%;background:#2563eb}}.bar.failbar{{background:#dc2626}}.bar.warnbar{{background:#ea580c}}
.detail{{display:grid;grid-template-columns:minmax(260px,1fr) minmax(320px,1.4fr);gap:12px}}.pre{{white-space:pre-wrap;background:#f9fafb;border:1px solid #e5e7eb;border-radius:6px;padding:10px;max-height:220px;overflow:auto;font-size:12px}}.muted{{color:#6b7280}}a{{color:#1d4ed8;text-decoration:none}}a:hover{{text-decoration:underline}}
@media(max-width:900px){{header,main{{padding-left:14px;padding-right:14px}}.detail{{grid-template-columns:1fr}}.barrow{{grid-template-columns:120px 1fr 60px}}}}
</style>
</head>
<body>
<header>
<h1>{esc(args.title)}</h1>
<div class="meta">来源 JSONL: {esc(source)}<br>生成时间: {esc(generated_at)}<br>{http_note}</div>
<div class="tabs">
<button class="active" data-tab="diagnosis">TaiChu CLI诊断</button>
<button data-tab="table">用例表格</button>
<button data-tab="chart">用例图表</button>
<button data-tab="details">用例评分详情</button>
</div>
</header>
<main>
<section id="diagnosis" class="active"></section>
<section id="table"></section>
<section id="chart"></section>
<section id="details"></section>
</main>
<script>
const rows={rows_json};
const summary={summary_json};
function esc(s){{return String(s==null?'':s).replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));}}
function pct(v){{return (Number(v||0)*100).toFixed(1)+'%';}}
function ms(v){{return Number(v||0).toLocaleString()+' ms';}}
function num(v){{return Number(v||0).toLocaleString();}}
function tools(r){{return (r.logical_tool_calls||r.actual_tool_calls||[]).map(c=>c.name).join(', ');}}
function tokens(r){{return (r.token_usage||{{}}).total_tokens||0;}}
function apiCalls(r){{return ((r.raw||{{}}).token_usage||{{}}).api_calls||'';}}
function statusPill(ok){{return ok?'<span class="pill pass">PASS</span>':'<span class="pill fail">FAIL</span>';}}
function renderDiagnosis(){{
 const d=document.getElementById('diagnosis');
 d.innerHTML=`<div class="grid">
 <div class="card"><div class="label">样本数</div><div class="value">${{summary.total}}</div><div class="sub">单框架 taichu_cli</div></div>
 <div class="card"><div class="label">成功率</div><div class="value">${{pct(summary.success_rate)}}</div><div class="sub">${{summary.success}} / ${{summary.total}}</div></div>
 <div class="card"><div class="label">平均延迟</div><div class="value">${{ms(summary.avg_latency_ms)}}</div><div class="sub">case session duration，不含 batch build</div></div>
 <div class="card"><div class="label">P95 延迟</div><div class="value">${{ms(summary.p95_latency_ms)}}</div><div class="sub">最大 ${{ms(summary.max_latency_ms)}}</div></div>
 <div class="card"><div class="label">平均 Token</div><div class="value">${{num(summary.avg_tokens)}}</div><div class="sub">最大 ${{num(summary.max_tokens)}}</div></div>
 <div class="card"><div class="label">工具命中</div><div class="value">${{pct(summary.tool_hit_rate)}}</div><div class="sub">${{summary.tool_hit}} / ${{summary.tool_cases}} 有期望工具用例</div></div>
 </div>
 <div class="card"><h2>诊断结论</h2>
 <p>该报告只包含 <b>taichu_cli</b>，没有混入 TaiChu HTTP / Hermes / OpenClaw / OpenSquilla。适合和已有 HTTP 报告并排打开对比。</p>
 <p>batch 运行方式为：一个 Rust runner / 一个 TaiChu SDK runtime / 每个 case 一个独立 session。case 级 <code>latency_ms</code> 来自 session duration，不包含 cargo build 或 batch 启动时间。</p>
 <p>Plugin 模式：${{esc(summary.plugin_mode)}}。如果是 <code>none</code>，Jiuwen context/memory 不参与；如果是 <code>both</code>，token/latency 会包含更多插件链路影响。</p>
 </div>
 <div class="card"><h2>Domain 汇总</h2>${{domainTable()}}</div>
 <div class="card"><h2>Top 风险用例</h2>${{riskTable()}}</div>`;
}}
function domainTable(){{
 let domains=Object.entries(summary.domains).sort((a,b)=>b[1].count-a[1].count);
 return '<table><thead><tr><th>Domain</th><th>数量</th><th>成功率</th><th>平均延迟</th><th>平均 Token</th><th>平均工具数</th></tr></thead><tbody>'+domains.map(([k,v])=>`<tr><td>${{esc(k)}}</td><td class="num">${{v.count}}</td><td class="num">${{pct(v.success_rate)}}</td><td class="num">${{ms(v.avg_latency_ms)}}</td><td class="num">${{num(v.avg_tokens)}}</td><td class="num">${{Number(v.avg_tool_count).toFixed(2)}}</td></tr>`).join('')+'</tbody></table>';
}}
function riskTable(){{
 let risky=[...rows].sort((a,b)=>((b.latency_ms||0)-(a.latency_ms||0)) || (tokens(b)-tokens(a))).slice(0,12);
 return '<table><thead><tr><th>Case</th><th>Domain</th><th>状态</th><th>延迟</th><th>Token</th><th>工具</th></tr></thead><tbody>'+risky.map(r=>`<tr><td class="case">${{esc(r.task_id)}}</td><td>${{esc(r.domain)}}</td><td>${{statusPill(r.success)}}</td><td class="num">${{ms(r.latency_ms)}}</td><td class="num">${{num(tokens(r))}}</td><td>${{esc(tools(r))}}</td></tr>`).join('')+'</tbody></table>';
}}
function renderTable(){{
 const d=document.getElementById('table');
 d.innerHTML=`<div class="controls"><input id="q" placeholder="搜索 case/domain/tool"><select id="status"><option value="">全部状态</option><option value="pass">PASS</option><option value="fail">FAIL</option></select><select id="domainFilter"><option value="">全部 domain</option>${{[...new Set(rows.map(r=>r.domain))].sort().map(x=>`<option>${{esc(x)}}</option>`).join('')}}</select></div><div id="caseTable"></div>`;
 ['q','status','domainFilter'].forEach(id=>document.getElementById(id).oninput=drawCaseTable);
 drawCaseTable();
}}
let sortKey='task_id', sortAsc=true;
function drawCaseTable(){{
 let q=(document.getElementById('q').value||'').toLowerCase(), st=document.getElementById('status').value, dom=document.getElementById('domainFilter').value;
 let data=rows.filter(r=>(!q||[r.task_id,r.domain,tools(r),r.response].join(' ').toLowerCase().includes(q))&&(!dom||r.domain===dom)&&(!st||(st==='pass'?r.success:!r.success)));
 data.sort((a,b)=>{{let av=valueFor(a,sortKey),bv=valueFor(b,sortKey);let r=(typeof av==='number'&&typeof bv==='number')?av-bv:String(av).localeCompare(String(bv));return sortAsc?r:-r;}});
 const cols=[['task_id','Case'],['domain','Domain'],['success','状态'],['latency_ms','延迟'],['tokens','Token'],['tool_call_count','工具数'],['expected_tools','Expected'],['actual','Actual']];
 document.getElementById('caseTable').innerHTML='<table><thead><tr>'+cols.map(c=>`<th data-k="${{c[0]}}">${{c[1]}}</th>`).join('')+'</tr></thead><tbody>'+data.map(r=>`<tr><td class="case"><a href="#details" onclick="showDetail('${{esc(r.task_id)}}')">${{esc(r.task_id)}}</a></td><td>${{esc(r.domain)}}</td><td>${{statusPill(r.success)}}</td><td class="num">${{ms(r.latency_ms)}}</td><td class="num">${{num(tokens(r))}}</td><td class="num">${{r.tool_call_count||0}}</td><td>${{esc((r.expected_tools||[]).join(', '))}}</td><td>${{esc(tools(r))}}</td></tr>`).join('')+'</tbody></table>';
 document.querySelectorAll('#caseTable th').forEach(th=>th.onclick=()=>{{let k=th.dataset.k;if(sortKey===k)sortAsc=!sortAsc;else{{sortKey=k;sortAsc=true;}}drawCaseTable();}});
}}
function valueFor(r,k){{if(k==='tokens')return tokens(r);if(k==='actual')return tools(r);if(k==='expected_tools')return (r.expected_tools||[]).join(', ');return r[k];}}
function renderChart(){{
 const d=document.getElementById('chart');
 let byLatency=[...rows].sort((a,b)=>(b.latency_ms||0)-(a.latency_ms||0)).slice(0,20);
 let byToken=[...rows].sort((a,b)=>tokens(b)-tokens(a)).slice(0,20);
 d.innerHTML=`<div class="card"><h2>延迟最高 Top 20</h2>${{barList(byLatency,'latency_ms',summary.max_latency_ms,'ms')}}</div><div class="card"><h2>Token 最高 Top 20</h2>${{barList(byToken,'tokens',summary.max_tokens,'token')}}</div><div class="card"><h2>Domain 平均延迟</h2>${{domainBars('avg_latency_ms',summary.max_domain_latency_ms,'ms')}}</div>`;
}}
function barList(data,key,maxv,unit){{return data.map(r=>{{let v=key==='tokens'?tokens(r):r[key]||0;let cls=v>45000&&unit==='ms'?'failbar':(v>30000&&unit==='ms'?'warnbar':'');return `<div class="barrow"><div><a href="#details" onclick="showDetail('${{esc(r.task_id)}}')">${{esc(r.task_id)}}</a></div><div class="track"><div class="bar ${{cls}}" style="width:${{Math.max(2,Math.min(100,v/(maxv||1)*100))}}%"></div></div><div class="num">${{unit==='ms'?ms(v):num(v)}}</div></div>`;}}).join('');}}
function domainBars(key,maxv,unit){{return Object.entries(summary.domains).sort((a,b)=>b[1][key]-a[1][key]).map(([k,v])=>`<div class="barrow"><div>${{esc(k)}}</div><div class="track"><div class="bar" style="width:${{Math.max(2,Math.min(100,v[key]/(maxv||1)*100))}}%"></div></div><div class="num">${{unit==='ms'?ms(v[key]):num(v[key])}}</div></div>`).join('');}}
function renderDetails(selected){{
 const d=document.getElementById('details');
 const data=selected?[rows.find(r=>r.task_id===selected)].filter(Boolean):rows;
 d.innerHTML=data.map(r=>`<div class="card" id="case-${{esc(r.task_id)}}"><h2>${{esc(r.task_id)}} ${{statusPill(r.success)}}</h2><div class="detail"><div><p><b>Domain:</b> ${{esc(r.domain)}}<br><b>Latency:</b> ${{ms(r.latency_ms)}}<br><b>Tokens:</b> ${{num(tokens(r))}}<br><b>Tools:</b> ${{esc(tools(r))}}</p><p><b>Expected:</b> ${{esc((r.expected_tools||[]).join(', '))}}</p><p><b>Prompt</b></p><div class="pre">${{esc(r.prompt)}}</div></div><div><p><b>Response</b></p><div class="pre">${{esc(r.response)}}</div><p><b>Judge / Raw Tool Calls</b></p><div class="pre">${{esc(JSON.stringify({{judge:r.judge,actual_tool_calls:r.actual_tool_calls,token_usage:r.token_usage}},null,2))}}</div></div></div></div>`).join('');
}}
function showDetail(id){{switchTab('details');renderDetails(id);setTimeout(()=>document.getElementById('case-'+id)?.scrollIntoView({{block:'start'}}),0);}}
function switchTab(id){{document.querySelectorAll('section').forEach(s=>s.classList.toggle('active',s.id===id));document.querySelectorAll('.tabs button').forEach(b=>b.classList.toggle('active',b.dataset.tab===id));if(id==='details')renderDetails();}}
document.querySelectorAll('.tabs button').forEach(b=>b.onclick=()=>{{switchTab(b.dataset.tab); if(b.dataset.tab==='diagnosis')renderDiagnosis(); if(b.dataset.tab==='table')renderTable(); if(b.dataset.tab==='chart')renderChart(); if(b.dataset.tab==='details')renderDetails();}});
renderDiagnosis();renderTable();renderChart();renderDetails();
</script>
</body>
</html>"""


def build_summary(rows: list[dict[str, Any]]) -> dict[str, Any]:
    latencies = [number(row.get("latency_ms")) for row in rows]
    token_values = [number((row.get("token_usage") or {}).get("total_tokens")) for row in rows]
    tool_cases = [row for row in rows if row.get("expected_tools")]
    tool_hit = sum(1 for row in tool_cases if expected_tool_hit(row))
    domain_rows: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        domain_rows[str(row.get("domain") or "unknown")].append(row)
    domains = {}
    for domain, items in domain_rows.items():
        domains[domain] = {
            "count": len(items),
            "success_rate": mean([1.0 if item.get("success") else 0.0 for item in items]),
            "avg_latency_ms": mean([number(item.get("latency_ms")) for item in items]),
            "avg_tokens": mean([number((item.get("token_usage") or {}).get("total_tokens")) for item in items]),
            "avg_tool_count": mean([number(item.get("tool_call_count")) for item in items]),
        }
    plugin_modes = Counter(json.dumps(((row.get("raw") or {}).get("taichu_cli") or {}).get("plugin_slots") or {}, ensure_ascii=False, sort_keys=True) for row in rows)
    return {
        "total": len(rows),
        "success": sum(1 for row in rows if row.get("success")),
        "success_rate": mean([1.0 if row.get("success") else 0.0 for row in rows]),
        "avg_latency_ms": mean(latencies),
        "p95_latency_ms": percentile(latencies, 95),
        "max_latency_ms": max(latencies) if latencies else 0,
        "avg_tokens": mean(token_values),
        "max_tokens": max(token_values) if token_values else 0,
        "tool_cases": len(tool_cases),
        "tool_hit": tool_hit,
        "tool_hit_rate": tool_hit / len(tool_cases) if tool_cases else 1.0,
        "domains": domains,
        "max_domain_latency_ms": max((item["avg_latency_ms"] for item in domains.values()), default=0),
        "plugin_mode": plugin_modes.most_common(1)[0][0] if plugin_modes else "{}",
    }


def expected_tool_hit(row: dict[str, Any]) -> bool:
    actual = {str(call.get("name") or "") for call in row.get("logical_tool_calls") or row.get("actual_tool_calls") or []}
    groups = row.get("allowed_tool_groups") if isinstance(row.get("allowed_tool_groups"), list) else []
    if groups:
        required = [group for group in groups if isinstance(group, dict) and group.get("required", True)]
        if required:
            return all(
                actual
                & {str(tool) for tool in (group.get("equivalent_tools") or group.get("tools") or []) if str(tool)}
                for group in required
            )
    return any(str(name) in actual for name in row.get("expected_tools") or [])


def number(value: Any) -> float:
    try:
        return float(value or 0)
    except (TypeError, ValueError):
        return 0.0


def mean(values: list[float]) -> float:
    return float(statistics.mean(values)) if values else 0.0


def percentile(values: list[float], p: int) -> float:
    if not values:
        return 0.0
    data = sorted(values)
    index = int(round((len(data) - 1) * p / 100))
    return float(data[max(0, min(index, len(data) - 1))])


def esc(value: Any) -> str:
    return html.escape(str(value), quote=True)


if __name__ == "__main__":
    raise SystemExit(main())
