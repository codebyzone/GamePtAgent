import io
import os
from pathlib import Path
import sys

if isinstance(sys.stdout, io.TextIOWrapper):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if isinstance(sys.stderr, io.TextIOWrapper):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from gamepetagent.agent.runtime_paths import data_directory
from gamepetagent.paths import app_root

project_dir = app_root()
data_dir = data_directory(project_dir)

if not os.environ.get("MAAFW_BINARY_PATH"):
    for maafw_dir in (project_dir / "maafw", Path.cwd() / "maafw"):
        if maafw_dir.is_dir():
            os.environ["MAAFW_BINARY_PATH"] = str(maafw_dir)
            break

from maa.agent.agent_server import AgentServer
from maa.tasker import Tasker

from gamepetagent.agent.log_rotation import configure_agent_log_rotation

import gamepetagent.agent.action.album_sync
import gamepetagent.agent.action.auto_recovery
import gamepetagent.agent.action.bazaar_bridge_fishing
import gamepetagent.agent.action.beachcombing
import gamepetagent.agent.action.claim_tasks
import gamepetagent.agent.action.close_game
import gamepetagent.agent.action.coastal_fishing
import gamepetagent.agent.action.coastal_route_test
import gamepetagent.agent.action.cooking
import gamepetagent.agent.action.custom_movement
import gamepetagent.agent.action.daily_config
import gamepetagent.agent.action.daily_tasks
import gamepetagent.agent.action.exploration
import gamepetagent.agent.action.flower_placement
import gamepetagent.agent.action.game_key
import gamepetagent.agent.action.glenn_food
import gamepetagent.agent.action.glenn_sell
import gamepetagent.agent.action.inland_lake_fishing
import gamepetagent.agent.action.pond_route
import gamepetagent.agent.action.island_map
import gamepetagent.agent.action.map_player_locate
import gamepetagent.agent.action.minimap_goto
import gamepetagent.agent.action.motion_calibrate_action
import gamepetagent.agent.action.music_play
import gamepetagent.agent.action.npc_chat
import gamepetagent.agent.action.open_meteors
import gamepetagent.agent.action.recipe_explore
import gamepetagent.agent.action.recipe_hint
import gamepetagent.agent.action.shop_bulk_buy
import gamepetagent.agent.action.shop_item_scan
import gamepetagent.agent.action.star_visit
import gamepetagent.agent.action.start_game
import gamepetagent.agent.action.tree_chopping
import gamepetagent.agent.next.wiring.album_scan  # refactored edition (gamepetagent.agent.next)
import gamepetagent.agent.next.wiring.bag_scan  # refactored edition (gamepetagent.agent.next)
import gamepetagent.agent.next.wiring.cooking_inventory_scan  # refactored edition (gamepetagent.agent.next)
import gamepetagent.agent.next.wiring.cooking_recipe_scan  # refactored edition (gamepetagent.agent.next)
import gamepetagent.agent.next.wiring.cooking_auto_cook  # refactored edition (gamepetagent.agent.next)
import gamepetagent.agent.recognition.ui_template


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
    if os.environ.get("GAMEPETAGENT_NOTIFY_READY") == "1":
        print("GAMEPETAGENT_AGENT_READY", flush=True)
    AgentServer.join()
    AgentServer.shut_down()


if __name__ == "__main__":
    main()
