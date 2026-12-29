"""Registers ``gamepetagent.next.auto_cook``."""

from __future__ import annotations

from maa.custom_action import CustomAction

from gamepetagent.agent.client_config import parse_custom_param
from gamepetagent.agent.ingredient_groups import read_ingredient_groups
from gamepetagent.agent.next.l1 import runtime_adapter
from gamepetagent.agent.next.l4.cooking_auto_cook import auto_cook_task
from gamepetagent.agent.registration import agent_action

from . import cooking


def assemble(context) -> cooking.Kitchen:
    return cooking.kitchen(runtime_adapter.runtime_ops(context))


@agent_action("gamepetagent.next.auto_cook")
class AutoCookNextAction(CustomAction):
    def run(self, context, argv):
        params = parse_custom_param(argv.custom_action_param, "自动做菜参数")
        kitchen = assemble(context)
        return auto_cook_task(kitchen, params, read_ingredient_groups)
