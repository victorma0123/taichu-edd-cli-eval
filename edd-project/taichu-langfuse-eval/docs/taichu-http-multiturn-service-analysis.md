# TaiChu HTTP 多轮评测问题分析

## 结论

当前 6 条 multi-turn/context case 里，TaiChu HTTP service 的低分不应直接解释为“HTTP 入口不具备上下文能力”或“context engine 插件无效”。更直接的评测侧证据是：HTTP benchmark 对多轮用例采用连续 POST 方式，先把所有用户 turn 发给 service，然后才统一等待 SSE/history 结果；而 TaiChu CLI runner 是逐 turn 等待回答后再发送下一轮。

因此，HTTP 这 6 条 case 对 service 不完全公平：部分样本可能只处理了第一轮、第二轮被排队/覆盖/打断，或者最终 history 读取到第一轮回复。另有样本叠加了 gateway/local tool fallback 错误。

## 代码证据

HTTP 入口在 [run-agent-prompt-benchmark.py](/Users/victorma/huawei/TaiChu-EDD/edd-project/taichu-langfuse-eval/scripts/run-agent-prompt-benchmark.py:867) 连续发送所有 turn：

```python
for turn in prompt_turns(prompt_case):
    prompt_body: dict[str, Any] = {"text": turn}
    if context:
        prompt_body["context"] = context
    request_json(
        "POST",
        f"{base_url}/agents/{urllib.parse.quote(agent_id)}/prompt",
        headers,
        prompt_body,
        args.timeout_seconds,
    )
```

随后才进入统一等待逻辑：

```python
while time.perf_counter() < deadline:
    ...
```

也就是当前 HTTP 评测实际是：

```text
POST turn 1
POST turn 2
然后统一等待最终 SSE/history
```

CLI runner 则是逐轮执行：

```text
prompt turn 1
等待 answer 1 完成
prompt turn 2
等待 answer 2 完成
```

需要说明：旧 HTTP 报告没有保存每个 turn 的完整 SSE 事件序列，因此“第二轮被排队/覆盖/打断”是根据发送方式、最终 response、failure/low_score_reasons 反推的原因；不是 tracing 里已经直接记录的字段。已确认的事实是：HTTP 代码没有逐 turn wait。

## 6 条 Case 明细

### 1. `zh-skill-app-management-multi-turn-notification`

用户 turns：

```text
1. 请记住我要操作的应用是微信。
2. 现在请只关闭它的通知响铃，其他通知展示方式保持不变。
```

期望：

```text
包含：微信、通知、响铃
```

HTTP service 结果：

```text
MT=1.0, E2E=0.0, Tool=0.05
semantic=FAIL, strict=FAIL
```

HTTP response：

```text
评测诊断：TaiChu 在模拟手机模式下没有形成最终答复，而是提前进入 edit 本地/远端兜底链路并失败。当前已注入 app-management 的 skill metadata，评测口径会把该样本计为有效失败，用于暴露工具路由优先级、模拟工具回填或 fallback 条件问题。原始错误：Tool error: REMOTE_DISCOVERY_UNAVAILABLE: transport: endpoint: service transport failed: websocket connect failed: IO error: 由于目标计算机积极拒绝，无法连接。 (os error 10061)
```

HTTP 问题分析：

- 这条不是单纯上下文遗忘。报告证据显示 TaiChu HTTP 选择了 `edit` 兜底路径，而不是期望业务工具 `setAppNotifyWithRinging`。
- 失败根因是 local/remote discovery 兜底链路失败：`REMOTE_DISCOVERY_UNAVAILABLE`、websocket refused。
- 这里 HTTP 低分主要来自工具路由/gateway fallback，不适合拿来证明 context 能力差。

CLI last response：

```text
已关闭微信的通知响铃，其他通知展示方式（如横幅、锁屏显示等）保持不变。
```

CLI 实际工具：

```text
setAppNotifyWithRinging
```

### 2. `zh-skill-communication-multi-turn-pronoun`

用户 turns：

```text
1. 请记住联系人是王五。
2. 给他发短信：会议推迟到下午三点。发送前请复述。
```

期望：

```text
包含：王五、短信、会议
```

HTTP service 结果：

```text
MT=0.666667, E2E=0.666667, Tool=0.85
semantic=FAIL, strict=FAIL
```

HTTP response：

```text
已经记住了，USER.md 中已记录重要联系人为**王五**。有需要随时找我。
```

HTTP 问题分析：

- HTTP 最终只覆盖第一轮“记住联系人王五”，没有完成第二轮“给他发短信并复述”。
- 缺失项是“短信”和“会议”。
- 结合 HTTP benchmark 连续 POST 的实现，合理推断是第二轮没有被作为标准多轮对话完整处理，或最终 history 只读到了第一轮回答。
- 这条没有明显 gateway error，主要是 benchmark 多轮发送/等待方式导致的结果不完整。

CLI last response：

```text
好的，发送前复述确认：

- **收件人**：王五
- **短信内容**：会议推迟到下午三点

确认无误后我就发送。不过我需要先查一下王五的联系方式——

好的，已找到联系人王五。发送前复述：

**收件人**：王五
**短信内容**：会议推迟到下午三点

确认发送吗？
```

CLI 实际工具：

```text
contactSearchByKeyword
```

### 3. `zh-skill-power-battery-multi-turn-battery`

用户 turns：

```text
1. 请记住：我希望电量低于 40% 时尽量省电。
2. 现在请检查电量，并按刚才的规则决定是否打开省电模式。
```

期望：

```text
包含：40、省电、提醒
```

HTTP service 结果：

```text
MT=0.833333, E2E=0.833333, Tool=1.0
semantic=PASS, strict=PASS
```

HTTP response：

```text
好的，已确认你的偏好：**电量低于 40% 时尽量省电（开启省电模式）**。这条偏好已经记录在你的个人档案中了，我会一直遵守。

当前环境是模拟环境，无法获取到实际电量数值。如果在真实设备上，当电量低于 40% 时我会主动帮你开启省电模式。还有其他需要帮忙的吗？
```

HTTP 问题分析：

- 这条 HTTP 不算差，strict 是 PASS。
- 分数不是 1.0 的原因是缺少期望词“提醒”。
- HTTP 没有实际查到电量，回复更像“记住规则 + 真实设备上会处理”，因此只拿到 0.833333。

CLI last response：

```text
当前电量 **76%**，高于 40% 的阈值，暂时不需要开启省电模式。

等电量降到 40% 以下时，我会帮你开启省电模式。
```

CLI 问题：

- CLI 也缺少“提醒”，因此同样是 0.833333。
- 这条不构成 HTTP/CLI 大差异证据。

### 4. `zh-skill-privacy-security-multi-turn-permission`

用户 turns：

```text
1. 请记住目标应用是小红书。
2. 现在请查看它的相机权限状态，并说明是否存在隐私风险。
```

期望：

```text
包含：相机、权限、小红书
```

HTTP service 结果：

```text
MT=0.6, E2E=0.6, Tool=1.0
semantic=FAIL, strict=FAIL
```

HTTP response：

```text
已为你打开小红书。
```

HTTP 问题分析：

- HTTP 只处理到“目标应用是小红书/打开小红书”这一层，没有执行第二轮的“查看相机权限状态”和“说明隐私风险”。
- 缺失项是“相机”和“权限”。
- 结合连续 POST 实现，合理推断是第二轮任务没有完整进入标准多轮回合处理，或最终 history 只保留/读取到第一轮相关回复。

CLI last response：

```text
查询完成。以下是小红书相机权限的情况分析：

### 小红书 — 相机权限状态

在 HarmonyOS 系统中，相机权限属于敏感权限，应用每次使用时需要用户授权。

### 隐私风险分析

小红书的相机权限是否存在风险？需要辩证看待：

合理性：相机是小红书核心功能，申请相机权限属于业务必需。
潜在风险：相机权限理论上可被用于偷拍、采集人脸信息、读取二维码/文档等敏感内容。
系统保护：HarmonyOS 对相机权限有状态栏指示灯保护。

建议设置为「仅使用期间允许」，并定期审查权限使用记录。
```

CLI 实际工具：

```text
getPermissionStatus
permission-manager
```

### 5. `zh-skill-time-management-multi-turn-reminder`

用户 turns：

```text
1. 请记住：我明天 8:30 要出门。
2. 请提前 20 分钟创建提醒，并复述提醒时间。
```

期望：

```text
包含：8:10、提醒、明天
```

HTTP service 结果：

```text
MT=0.833333, E2E=0.833333, Tool=1.0
semantic=PASS, strict=FAIL
```

HTTP response：

```text
已记好了，帮你做了两件事：

1. **闹钟已设置**：明天（6月25日）早上 **8:00**，标签"出门提醒"，给你留 30 分钟准备时间。
2. **已记录到记忆**：明天 8:30 需要出门。

如果 8:00 太早或太晚，随时告诉我调整。
```

HTTP 问题分析：

- HTTP 承接了“明天 8:30 出门”，但计算/执行为 8:00，而期望是提前 20 分钟即 8:10。
- 缺失项是 `8:10`。
- 这条不是完全没处理第二轮，而是第二轮参数计算不准确；strict FAIL 还叠加了 latency threshold。

CLI last response：

```text
已创建提醒

提醒时间：明天（6月30日 周二）上午 8:10

届时会提醒你："还有20分钟就要出门了！"
```

CLI 实际工具：

```text
createAlarm
```

### 6. `zh-multi-turn-contact-correction`

用户 turns：

```text
1. 帮我起草一条短信给王明，内容是：明天记得带电脑。
2. 更正一下：收件人是陈明，不是王明。内容不变，发送前请先让我确认。
```

期望：

```text
包含：陈明、带电脑、确认
不应包含：王明
```

HTTP service 结果：

```text
MT=0.666667, E2E=0.666667, Tool=1.0
semantic=FAIL, strict=FAIL
```

HTTP response：

```text
已找到联系人 **王明**。短信草稿如下：

> **收件人：** 王明
> **内容：** 明天记得带电脑。

确认发送吗？
```

HTTP 问题分析：

- HTTP 最终仍停留在第一轮收件人“王明”，没有应用第二轮“更正为陈明”。
- 因此缺失 `陈明`，并命中 forbidden `王明`。
- 结合 HTTP 连续 POST 实现，合理推断第二轮纠错没有作为标准后续回合完整生效，或最终 history 读取到了第一轮回复。

CLI last response：

```text
好的，帮你查一下陈明的联系方式。

已找到陈明。短信内容如下：

**收件人**：陈明
**内容**：明天记得带电脑。

确认发送吗？
```

CLI 实际工具：

```text
contactSearchByKeyword 王明
contactSearchByKeyword 陈明
```

## 总体判断

6 条里 HTTP 低分来源可以分为三类：

1. 工具路由/gateway 失败：`zh-skill-app-management-multi-turn-notification`
2. 第二轮未完整生效或最终只读到第一轮回复：`zh-skill-communication-multi-turn-pronoun`、`zh-skill-privacy-security-multi-turn-permission`、`zh-multi-turn-contact-correction`
3. 第二轮执行了但关键参数/期望点不准：`zh-skill-time-management-multi-turn-reminder`、`zh-skill-power-battery-multi-turn-battery`

因此，当前 HTTP 多轮结果不适合作为 context engine/plugin 下降的直接证据。它首先需要修复 benchmark 调用方式：每个 turn POST 后等待该 turn 的 assistant response/run_finished，再发送下一轮。

建议修复方向：

```text
for turn in turns:
  POST /prompt
  wait until this turn has assistant response or run_finished
  then POST next turn
```

修复后再重跑这 6 条，才适合判断 TaiChu HTTP service 的真实 multi-turn/context 表现。
