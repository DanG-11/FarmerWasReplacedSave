def Plant():
	while True:
		if get_entity_type() == Entities.Grass:
			if can_harvest():
				harvest()
				plant(Entities.Grass)
		if get_pos_y() < (get_world_size()-1):
			move(North)
		else:
			move(North)
			move(East)