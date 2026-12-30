from __future__ import annotations

from maa.custom_action import CustomAction

from gameptagent.agent.daily.exploration import Exploration
from gameptagent.agent.registration import agent_action


@agent_action("gameptagent.exploration")
class ExplorationAction(CustomAction):
    def run(self, context, argv):
        del argv
        return Exploration(context).run_assist()
