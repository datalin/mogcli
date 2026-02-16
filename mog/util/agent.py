"""
Agent mode enforcement.

Central place to determine whether we are running in agent mode
and what guarantees must be enforced.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ExecutionContext:
    agent: bool
    json_out: bool
    dry_run: bool

    @property
    def interactive_allowed(self) -> bool:
        return not self.agent

    @property
    def force_json(self) -> bool:
        return self.agent or self.json_out


# Global execution context (set once at startup)
_CONTEXT: ExecutionContext | None = None


def init_context(*, agent: bool, json_out: bool, dry_run: bool) -> None:
    global _CONTEXT
    if _CONTEXT is not None:
        return
    _CONTEXT = ExecutionContext(agent=agent, json_out=json_out, dry_run=dry_run)


def ctx() -> ExecutionContext:
    if _CONTEXT is None:
        raise RuntimeError("Execution context not initialized")
    return _CONTEXT
