import logging
from orchestrator import Orchestrator as O
logging.basicConfig(level=logging.INFO)
roles = set(O.ROLES)
seen, todo = set(), [O.INITIAL_ROLE]
while todo:
    role = todo.pop()
    if role not in seen:
        seen.add(role)
        todo.extend(O.TRANSITIONS[role])
assert seen == roles == set(O.INTENT_TO_ROLE.values()) == set(O.TRANSITIONS)
o = O()
try:
    for phrase, want, role in [
        ("Какой срок подачи на грант?", "clarify", "clarifier"),
        ("Какие документы нужны для заявки?", "clarify", "clarifier"),
        ("РНФ, молодежные группы: кто может руководить?", "question", "analyst"),
        ("Старт-ИИ-1: как подать заявку?", "question", "analyst"),
        ("Перепроверь это требование", "verify", "verifier"),
        ("Подтверди срок", "verify", "analyst"),
        ("asdf qwerty", "question", "analyst"),
    ]:
        intent = o.detect_intent(phrase)
        actual = o.route("p3-test", intent)
        print(phrase, intent, actual)
        assert (intent, actual) == (want, role)
    chunks = o.tools.search("Молодежные группы РНФ: возраст руководителя")
    assert chunks
    for c in chunks:
        print(c.score, c.source, c.page, c.category)
finally:
    o.close()
