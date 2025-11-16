from utilities import *
 
def grass_strategy(params = []):
	harvest_safe()
	if get_ground_type() != Grounds.Grassland:
		till()
	if num_items(Items.Fertilizer) > 0:
		use_item(Items.Fertilizer)
	
def carrot_strategy(params = []):
	harvest_safe()
	if get_ground_type() == Grounds.Grassland:
		till()
	plant(Entities.Carrot)
	
def bush_strategy(params = []):
	harvest_safe()
	plant(Entities.Bush)
	
### PARAMS:
# alternate: Boolean
def tree_strategy(params = []):
	alternate = False
	if len(params) != 0:
		alternate = params[0]
		
	harvest_safe()
	if alternate == True:
		if is_even(get_pos_y()):
			plant(Entities.Tree)
		else:
			plant(Entities.Bush)
	else:
		if is_even(get_pos_y()):
			plant(Entities.Bush)
		else:
			plant(Entities.Tree)
			
### PARAMS:
# do_harvest: Boolean
### RETURN: 
# Boolean: Ready to harvest
def pumpkin_strategy(params = []):
	do_harvest = False
	if len(params) != 0:
		do_harvest = params[0]
		
	if do_harvest or get_entity_type() != Entities.Pumpkin:
		harvest_safe()
		if get_ground_type() != Grounds.Soil:
			till()
		plant(Entities.Pumpkin)
		return False
	
	if get_entity_type() == Entities.Pumpkin and can_harvest():
		return True

### PARAMS:
# do_harvest: Boolean
### RETURN: 
# number: Number of petals on this plant
############# WIP:
def sunflower_strategy(params = []):
	do_harvest = False
	if len(params) != 0:
		do_harvest = params[0]
	
	if do_harvest or get_entity_type() != Entities.Sunflower:
		harvest_safe()
		if get_ground_type() != Grounds.Soil:
			till()
		plant(Entities.Sunflower)
		
	if get_entity_type() == Entities.Sunflower:
		return measure()
	else:
		return -1


	
	