from strategy_executers import *
from strategies import *

while get_pos_x() != 0:
	move(West)
	
while get_pos_y() != 0:
	move(South)

while True:	
	execute_pumpkin_grid_strategy((6, get_world_size()), pumpkin_strategy)
	execute_column_strategy(grass_strategy)
	execute_column_strategy(grass_strategy)
	execute_column_strategy(grass_strategy)
	execute_column_strategy(grass_strategy)
	execute_column_strategy(tree_strategy, [True])
	execute_column_strategy(tree_strategy)
	execute_column_strategy(tree_strategy, [True])
	execute_column_strategy(carrot_strategy)
	execute_column_strategy(carrot_strategy)
	execute_column_strategy(carrot_strategy)
		
		