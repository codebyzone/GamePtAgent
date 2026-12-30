"""Registers ``gameptagent.next.bag_scan``."""

from __future__ import annotations

from maa.custom_action import CustomAction

from gameptagent.agent.client_config import parse_custom_param
from gameptagent.agent.next.l1 import runtime_adapter
from gameptagent.agent.next.l2.backpack import BagVision
from gameptagent.agent.next.l2.cooking_resources import living_items
from gameptagent.agent.next.l3.backpack import BagMacros
from gameptagent.agent.next.l4.bag_scan import bag_scan_task
from gameptagent.agent.registration import agent_action


def assemble(context) -> BagMacros:
    return BagMacros(BagVision(runtime_adapter.runtime_ops(context)), living_items())


@agent_action("gameptagent.next.bag_scan")
class BagScanAction(CustomAction):
    def run(self, context, argv):
        params = parse_custom_param(argv.custom_action_param, "背包扫描参数")
        return bag_scan_task(assemble(context), params)
