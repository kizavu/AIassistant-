"""Allow only a knowledge lookup or a local trip-budget calculation."""
import json
import math
import re

from rag import ask, rag_answer

ROUTER = (
    'Для явного расчёта остатка бюджета поездки с двумя числами верни '
    '{"tool":"trip_balance","budget":1000,"spent":300}, подставив числа пользователя. '
    'Отрицательные значения сохрани для валидации. Иначе верни {"tool":"search"}. '
    'Верни только JSON без Markdown.'
)


def trip_balance(budget, spent):
    if any(type(value) not in (int, float) or not 0 <= value <= 1e9
           or not math.isfinite(value) for value in (budget, spent)):
        raise ValueError("Бюджет и траты должны быть числами от 0 до 1 млрд рублей.")
    return round(budget - spent, 2)


def run_agent(client, question):
    call = json.loads(ask(client, ROUTER, question))
    if not isinstance(call, dict):
        raise ValueError("Ожидался объект JSON.")
    tool = call.get("tool")
    if tool == "search":
        answer, sources = rag_answer(client, question)
        return tool, answer, sources
    if tool == "trip_balance":
        if re.search(r"(?<!\w)[−-]\s*\d", question):
            raise ValueError("Отрицательные суммы не допускаются.")
        balance = trip_balance(call.get("budget"), call.get("spent"))
        return tool, f"Остаток бюджета поездки: {balance:.2f} руб.", []
    raise ValueError("Неизвестный инструмент.")
