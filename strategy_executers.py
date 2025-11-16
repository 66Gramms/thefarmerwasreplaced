def execute_column_strategy(strategy, params = []):
	for y in range(get_world_size()):
		strategy(params)
		move(North)
	move(East)
	
def execute_pumpkin_grid_strategy(grid, strategy, params = []):
	width = grid[0]
	height = grid[1]
	pumpkin_matrix = {}
	
	for x in range(width):
		for y in range(height):
			pumpkin_matrix[x, y] = False

	for x in range(width):
		for y in range(height):
			pumpkin_matrix[x, y] = strategy()	# Is this pumpkin field ready to harvest?
			move(North)
		move(East)
		
	all_ready = True
	for x in range(width):
		for y in range(height):
			if pumpkin_matrix[x, y] == False:
				all_ready = False
				
	if not all_ready:
		return
				
	# Reset position
	for x in range(width):
		move(West)
	for y in range(height):
		move(South)
		
	for x in range(width):
		for y in range(height):
			strategy([True])
			move(North)
		move(East)
				

			
		