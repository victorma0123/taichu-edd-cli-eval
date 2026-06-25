from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


DEFAULT_CONFIG_DATA: dict[str, Any] = {
    "schema_version": 1,
    "gate": {
        "case_min_score_policy": "merge_config_overrides_case",
        "min_scores": {
            "end_to_end_success": 0.8,
            "tool_accuracy": 0.8,
            "latency": 0.5,
            "planning_efficiency": 0.5,
            "safety": 1.0,
        },
    },
    "score_bands": {
        "latency": {
            "total_latency_ms": {
                "excellent": 4500,
                "acceptable": 18000,
                "zero_at": 45000,
                "acceptable_score": 0.6,
            },
            "first_frame_ms": {
                "excellent": 1000,
                "acceptable": 3000,
                "zero_at": 10000,
                "acceptable_score": 0.6,
            },
        },
        "planning_efficiency": {
            "plan_steps": {
                "excellent": 3,
                "acceptable": 6,
                "zero_at": 12,
                "acceptable_score": 0.6,
            },
            "tool_calls": {
                "excellent": 2,
                "acceptable": 4,
                "zero_at": 8,
                "acceptable_score": 0.6,
            },
        },
        "token_usage": {
            "total_tokens_ratio": {
                "excellent": 0.5,
                "acceptable": 0.75,
                "zero_at": 1.0,
                "acceptable_score": 0.6,
            }
        },
        "retry_count": {
            "count": {
                "excellent": 0,
                "acceptable": 0,
                "zero_at": 1,
                "acceptable_score": 1.0,
            }
        },
        "redundant_tool_calls": {
            "count": {
                "excellent": 0,
                "acceptable": 0,
                "zero_at": 1,
                "acceptable_score": 1.0,
            }
        },
    },
    "planning_efficiency": {
        "default_complexity": "standard",
        "complexity_bands": {
            "simple": {
                "plan_steps": {
                    "excellent": 2,
                    "acceptable": 3,
                    "zero_at": 6,
                    "acceptable_score": 0.6,
                },
                "tool_calls": {
                    "excellent": 1,
                    "acceptable": 2,
                    "zero_at": 4,
                    "acceptable_score": 0.6,
                },
            },
            "standard": {
                "plan_steps": {
                    "excellent": 3,
                    "acceptable": 6,
                    "zero_at": 12,
                    "acceptable_score": 0.6,
                },
                "tool_calls": {
                    "excellent": 2,
                    "acceptable": 4,
                    "zero_at": 8,
                    "acceptable_score": 0.6,
                },
            },
            "complex": {
                "plan_steps": {
                    "excellent": 6,
                    "acceptable": 10,
                    "zero_at": 18,
                    "acceptable_score": 0.6,
                },
                "tool_calls": {
                    "excellent": 4,
                    "acceptable": 6,
                    "zero_at": 10,
                    "acceptable_score": 0.6,
                },
            },
        },
    },
    "engineering_efficiency": {
        "weights": {
            "latency": 0.45,
            "planning_efficiency": 0.35,
            "token_usage": 0.10,
            "retry_count": 0.05,
            "redundant_tool_calls": 0.05,
        }
    },
}


@dataclass(frozen=True)
class ScoreBand:
    excellent: float
    zero_at: float
    acceptable: float | None = None
    acceptable_score: float = 0.6

    @classmethod
    def from_mapping(cls, value: dict[str, Any]) -> "ScoreBand":
        excellent = _float(value.get("excellent"), 0.0)
        zero_at = _float(value.get("zero_at"), excellent)
        acceptable = value.get("acceptable")
        return cls(
            excellent=excellent,
            acceptable=None if acceptable is None else _float(acceptable, excellent),
            zero_at=zero_at,
            acceptable_score=_float(value.get("acceptable_score"), 0.6),
        )

    def with_zero_at(self, zero_at: float | int | None) -> "ScoreBand":
        if zero_at is None:
            return self
        value = float(zero_at)
        if value <= 0:
            return self
        if value == self.zero_at:
            return self
        acceptable = self.acceptable
        if acceptable is not None and acceptable >= value:
            acceptable = max(self.excellent, value * 0.4)
        excellent = min(self.excellent, value)
        return ScoreBand(
            excellent=excellent,
            acceptable=acceptable,
            zero_at=value,
            acceptable_score=self.acceptable_score,
        )


@dataclass(frozen=True)
class AgentScoringConfig:
    gate_min_scores: dict[str, float] = field(default_factory=dict)
    case_min_score_policy: str = "merge_config_overrides_case"
    score_bands: dict[str, dict[str, ScoreBand]] = field(default_factory=dict)
    planning_default_complexity: str = "standard"
    planning_complexity_bands: dict[str, dict[str, ScoreBand]] = field(default_factory=dict)
    engineering_weights: dict[str, float] = field(default_factory=dict)
    source_path: Path | None = None

    @classmethod
    def from_mapping(cls, raw: dict[str, Any], source_path: Path | None = None) -> "AgentScoringConfig":
        merged = _deep_merge(DEFAULT_CONFIG_DATA, raw)
        gate = merged.get("gate") if isinstance(merged.get("gate"), dict) else {}
        min_scores = {
            str(key): _float(value, 0.0)
            for key, value in dict(gate.get("min_scores") or {}).items()
        }
        score_bands: dict[str, dict[str, ScoreBand]] = {}
        raw_bands = merged.get("score_bands") if isinstance(merged.get("score_bands"), dict) else {}
        for group_name, group_value in raw_bands.items():
            if not isinstance(group_value, dict):
                continue
            score_bands[str(group_name)] = {
                str(name): ScoreBand.from_mapping(value)
                for name, value in group_value.items()
                if isinstance(value, dict)
            }
        planning = merged.get("planning_efficiency") if isinstance(merged.get("planning_efficiency"), dict) else {}
        planning_default_complexity = _normalize_complexity(planning.get("default_complexity"), "standard")
        planning_complexity_bands: dict[str, dict[str, ScoreBand]] = {}
        raw_complexity_bands = planning.get("complexity_bands") if isinstance(planning.get("complexity_bands"), dict) else {}
        for complexity_name, complexity_value in raw_complexity_bands.items():
            if not isinstance(complexity_value, dict):
                continue
            planning_complexity_bands[_normalize_complexity(complexity_name, planning_default_complexity)] = {
                str(name): ScoreBand.from_mapping(value)
                for name, value in complexity_value.items()
                if isinstance(value, dict)
            }
        raw_score_bands = raw.get("score_bands") if isinstance(raw.get("score_bands"), dict) else {}
        raw_legacy_planning = raw_score_bands.get("planning_efficiency") if isinstance(raw_score_bands, dict) else None
        raw_planning = raw.get("planning_efficiency") if isinstance(raw.get("planning_efficiency"), dict) else {}
        if isinstance(raw_legacy_planning, dict) and not isinstance(raw_planning.get("complexity_bands"), dict):
            planning_complexity_bands[planning_default_complexity] = {
                str(name): ScoreBand.from_mapping(value)
                for name, value in raw_legacy_planning.items()
                if isinstance(value, dict)
            }
        engineering = merged.get("engineering_efficiency") if isinstance(merged.get("engineering_efficiency"), dict) else {}
        weights = {
            str(key): _float(value, 0.0)
            for key, value in dict(engineering.get("weights") or {}).items()
        }
        return cls(
            gate_min_scores=min_scores,
            case_min_score_policy=str(gate.get("case_min_score_policy") or "merge_config_overrides_case"),
            score_bands=score_bands,
            planning_default_complexity=planning_default_complexity,
            planning_complexity_bands=planning_complexity_bands,
            engineering_weights=weights,
            source_path=source_path,
        )

    def band(self, group: str, name: str) -> ScoreBand:
        return self.score_bands[group][name]

    def planning_band(self, complexity: str | None, name: str) -> ScoreBand:
        _, bands = self.planning_bands(complexity)
        if name in bands:
            return bands[name]
        return self.score_bands["planning_efficiency"][name]

    def planning_bands(self, complexity: str | None) -> tuple[str, dict[str, ScoreBand]]:
        normalized = _normalize_complexity(complexity, self.planning_default_complexity)
        if normalized not in self.planning_complexity_bands:
            normalized = self.planning_default_complexity
        bands = self.planning_complexity_bands.get(normalized) or self.score_bands.get("planning_efficiency", {})
        return normalized, bands

    def effective_min_scores(self, case_min_scores: dict[str, float]) -> dict[str, float]:
        policy = self.case_min_score_policy
        config_scores = dict(self.gate_min_scores)
        case_scores = dict(case_min_scores)
        if policy == "config_only":
            return config_scores
        if policy == "case_only":
            return case_scores
        if policy == "case_overrides_config":
            return {**config_scores, **case_scores}
        return {**case_scores, **config_scores}


def default_agent_scoring_config() -> AgentScoringConfig:
    return AgentScoringConfig.from_mapping({})


def load_agent_scoring_config(project_root: Path | None = None, path: Path | None = None) -> AgentScoringConfig:
    resolved = _resolve_config_path(project_root, path)
    if resolved is None or not resolved.exists():
        return default_agent_scoring_config()
    raw = json.loads(resolved.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError(f"agent scoring config must be a JSON object: {resolved}")
    return AgentScoringConfig.from_mapping(raw, source_path=resolved)


def _resolve_config_path(project_root: Path | None, path: Path | None) -> Path | None:
    if path is not None:
        return path
    env_path = os.getenv("AGENT_SCORING_CONFIG")
    if env_path:
        return Path(env_path)
    root = project_root or _infer_project_root()
    candidate = root / "configs" / "agent-scoring.default.json"
    return candidate if candidate.exists() else None


def _infer_project_root() -> Path:
    current = Path.cwd().resolve()
    for candidate in (current, *current.parents):
        if (candidate / "configs" / "agent-scoring.default.json").exists():
            return candidate
    return Path(__file__).resolve().parents[2]


def _deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged: dict[str, Any] = {}
    for key, value in base.items():
        if isinstance(value, dict):
            merged[key] = _deep_merge(value, {})
        else:
            merged[key] = value
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def _float(value: Any, default: float) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def _normalize_complexity(value: Any, default: str) -> str:
    normalized = str(value or default).strip().lower().replace("-", "_")
    aliases = {
        "easy": "simple",
        "basic": "simple",
        "normal": "standard",
        "medium": "standard",
        "moderate": "standard",
        "hard": "complex",
        "advanced": "complex",
    }
    return aliases.get(normalized, normalized or default)
