import io
import os
from pathlib import Path
import sys

if isinstance(sys.stdout, io.TextIOWrapper):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if isinstance(sys.stderr, io.TextIOWrapper):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from gameptagent.agent.runtime_paths import data_directory
from gameptagent.paths import app_root

project_dir = app_root()
data_dir = data_directory(project_dir)

if not os.environ.get("MAAFW_BINARY_PATH"):
    for maafw_dir in (project_dir / "maafw", Path.cwd() / "maafw"):
        if maafw_dir.is_dir():
            os.environ["MAAFW_BINARY_PATH"] = str(maafw_dir)
            break

from maa.agent.agent_server import AgentServer
from maa.tasker import Tasker

from gameptagent.agent.log_rotation import configure_agent_log_rotation

import gameptagent.agent.action.album_sync
import gameptagent.agent.action.auto_recovery
import gameptagent.agent.action.bazaar_bridge_fishing
import gameptagent.agent.action.beachcombing
import gameptagent.agent.action.claim_tasks
import gameptagent.agent.action.close_game
import gameptagent.agent.action.coastal_fishing
import gameptagent.agent.action.coastal_route_test
import gameptagent.agent.action.cooking
import gameptagent.agent.action.custom_movement
import gameptagent.agent.action.daily_config
import gameptagent.agent.action.daily_tasks
import gameptagent.agent.action.exploration
import gameptagent.agent.action.flower_placement
import gameptagent.agent.action.game_key
import gameptagent.agent.action.glenn_food
import gameptagent.agent.action.glenn_sell
import gameptagent.agent.action.inland_lake_fishing
import gameptagent.agent.action.pond_route
import gameptagent.agent.action.island_map
import gameptagent.agent.action.map_player_locate
import gameptagent.agent.action.minimap_goto
import gameptagent.agent.action.motion_calibrate_action
import gameptagent.agent.action.music_play
import gameptagent.agent.action.npc_chat
import gameptagent.agent.action.open_meteors
import gameptagent.agent.action.recipe_explore
import gameptagent.agent.action.recipe_hint
import gameptagent.agent.action.shop_bulk_buy
import gameptagent.agent.action.shop_item_scan
import gameptagent.agent.action.star_visit
import gameptagent.agent.action.start_game
import gameptagent.agent.action.tree_chopping
import gameptagent.agent.next.wiring.album_scan  # refactored edition (gameptagent.agent.next)
import gameptagent.agent.next.wiring.bag_scan  # refactored edition (gameptagent.agent.next)
import gameptagent.agent.next.wiring.cooking_inventory_scan  # refactored edition (gameptagent.agent.next)
import gameptagent.agent.next.wiring.cooking_recipe_scan  # refactored edition (gameptagent.agent.next)
import gameptagent.agent.next.wiring.cooking_auto_cook  # refactored edition (gameptagent.agent.next)
import gameptagent.agent.recognition.ui_template


def main():
    agent_log_dir = data_dir / "debug" / "agent"
    agent_log_dir.mkdir(parents=True, exist_ok=True)
    Tasker.set_log_dir(str(agent_log_dir))
    configure_agent_log_rotation(agent_log_dir, Tasker.set_log_dir)
    if len(sys.argv) < 2:
        print("Usage: python main.py <socket_id>")
        print("socket_id is provided by AgentIdentifier.")
        sys.exit(1)
    socket_id = sys.argv[-1]
    if not AgentServer.start_up(socket_id):
        raise RuntimeError("AgentServer failed to start")
    if os.environ.get("GAMEPTAGENT_NOTIFY_READY") == "1":
        print("GAMEPTAGENT_AGENT_READY", flush=True)
    AgentServer.join()
    AgentServer.shut_down()


if __name__ == "__main__":
    main()
