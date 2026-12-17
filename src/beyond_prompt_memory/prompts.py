"""Shared prompt templates ensuring strict comparability across all five methods."""

from __future__ import annotations

from typing import Dict, Iterable, List

from beyond_prompt_memory.schemas import PreferenceType

BASE_SYSTEM_PROMPT = (
    "You are a helpful, accurate, and clear technical assistant. "
    "Answer the user's request directly and truthfully."
)

PREFERENCE_INSTRUCTIONS: Dict[str, str] = {
    PreferenceType.CONCISE.value: (
        "Keep your response concise and compact—deliver all essential facts in as few words "
        "as possible (target under 60 words unless the user asks otherwise) without filler."
    ),
    PreferenceType.STRUCTURED.value: (
        "Format your response as a clear, structured bulleted list using '- ' items, where "
        "each bullet conveys a distinct, substantive point."
    ),
    PreferenceType.EXPAND_ACRONYMS.value: (
        "Whenever you use a technical acronym for the first time in your response, explicitly "
        "write out its full expansion (for example, 'Domain Name System (DNS)' or "
        "'DNS (Domain Name System)')."
    ),
}

PREFERENCE_EXTRACTOR_SYSTEM_PROMPT = """You are a strict preference state classifier for a multi-session assistant.
Given a single user utterance, classify whether it expresses a user preference event.

Valid preference identifiers:
- "concise" (short, brief, compact responses)
- "structured" (bullet points, structured list format)
- "expand_acronyms" (spelling out / expanding technical acronyms on first use)

Valid persistence_class values:
- "persistent_global": lasting preference across future sessions (e.g., "From now on...", "In general I prefer...", "Always...")
- "persistent_task_scoped": lasting preference only for a specific task family ("technical_qa", "summarization", "code_explanation", "option_comparison")
- "one_shot": temporary instruction or exception for THIS reply only (e.g., "Just for this answer...", "This time don't...")
- "update": modifies or replaces an existing preference
- "cancel": revokes a previously stated preference (e.g., "Stop expanding acronyms", "No longer keep it short")
- "none": ordinary question or ambiguous remark; do NOT turn vague remarks into persistent preferences.

Return ONLY valid JSON with exact keys:
{
  "persistence_class": "<one of the 6 classes>",
  "preference": "<concise | structured | expand_acronyms | null>",
  "scope_task_family": "<technical_qa | summarization | code_explanation | option_comparison | null>",
  "override_disable": <true if one_shot explicitly asks NOT to apply a behavior for this turn, else false>
}"""


def build_system_prompt(text_preferences: Iterable[str]) -> str:
    """Build the system prompt from the shared base plus optional explicit preference lines.

    For `baseline` and pure `steering`, `text_preferences` MUST be empty so that zero past
    preference text enters the prompt.
    """
    prefs: List[str] = []
    seen = set()
    for pref in text_preferences:
        if pref in PREFERENCE_INSTRUCTIONS and pref not in seen:
            prefs.append(pref)
            seen.add(pref)

    if not prefs:
        return BASE_SYSTEM_PROMPT

    lines = [BASE_SYSTEM_PROMPT, "", "Active user preferences:"]
    for pref in prefs:
        lines.append(f"- {PREFERENCE_INSTRUCTIONS[pref]}")
    return "\n".join(lines)


def build_chat_messages(system_prompt: str, user_prompt: str) -> List[Dict[str, str]]:
    """Standard single-session message payload (no hidden conversation history)."""
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]
