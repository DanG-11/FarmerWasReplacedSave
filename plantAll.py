def Plant():
	while True:
		if get_pos_x() % 2 == 0:
			if can_harvest():
				harvest()
			if get_pos_y() % 2 == 0:
				plant(Entities.Tree)
			else:
				plant(Entities.Bush)
		else:
			if can_harvest():
				harvest()
			till()
			plant(Entities.Carrot)
		if get_pos_y() < (get_world_size()-1):
			move(North)
		else:
			move(North)
			move(East)