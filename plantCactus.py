def Plant():
	lastSize = 0
	numSwaps = 0
	while True:
		if get_entity_type() != Entities.Cactus:
			if get_ground_type() != Grounds.Soil:
				till()
				plant(Entities.Cactus)
			else:
				plant(Entities.Cactus)
		if get_pos_x() == 0:
			lastSize = measure()
			numSwaps = 0
			move(East)
		else:
			if measure() < lastSize:
				swap(West)
				numSwaps += 1
			lastSize = measure()
			if get_pos_x() == (get_world_size()-1):
				if numSwaps == 0:
					if get_pos_x() == (get_world_size()-1) and get_pos_y() == (get_world_size()-1):
						move(East)
						break
					move(North)
					
			move(East)
	while True:
		if get_entity_type() != Entities.Cactus:
			till()
			plant(Entities.Cactus)
			
		if get_pos_y() == 0:
			lastSize = measure()
			numSwaps = 0
			move(North)
		else:
			if measure() < lastSize:
				swap(South)
				numSwaps += 1
			lastSize = measure()
			if get_pos_y() == (get_world_size()-1):
				if numSwaps == 0:
					if get_pos_x() == (get_world_size()-1) and get_pos_y() == (get_world_size()-1):
						move(North)
						break			
	while True:
		if get_pos_y() != 0:
			move(North)
		if get_pos_x() != 0:
			move(East)
		if get_pos_x() == 0 and get_pos_y() == 0:
			harvest()
			break
	continue