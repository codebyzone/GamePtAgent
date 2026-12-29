from __future__ import annotations

from maa.custom_action import CustomAction

from gamepetagent.agent.daily.exploration import Exploration
from gamepetagent.agent.registration import agent_action


@agent_action("gamepetagent.exploration")
class ExplorationAction(CustomAction):
    def run(self, context, argv):
        del argv
        return Exploration(context).run_assist()
