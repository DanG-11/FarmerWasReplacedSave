def Plant():
	while True:
		if get_entity_type() != Entities.Carrot:
			till()
			plant(Entities.Carrot)
		elif get_entity_type() == Entities.Carrot:
			if can_harvest():
				harvest()
			plant(Entities.Carrot)
		if get_pos_y() < (get_world_size()-1):
			move(North)
		else:
			move(North)
			move(East)