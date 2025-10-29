def Plant():
	x = 0
	while True:
		if get_pos_x() == 0 and get_pos_y() == 0:
			x=0
		x += 1
		if x // 256 == 1:
			harvest()
		if get_entity_type() == Entities.Grass:
			till()
		if get_entity_type() == Entities.Dead_Pumpkin:
			harvest()
			plant(Entities.Pumpkin)
		if get_entity_type() != Entities.Pumpkin:
			plant(Entities.Pumpkin)
		if get_pos_y() < (get_world_size()-1):
			move(North)
		else:
			move(North)
			move(East)