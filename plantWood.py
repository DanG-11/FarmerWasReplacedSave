def Plant():
	while True:
		if get_entity_type() != Entities.Tree or Entities.Bush:
			if get_pos_y() % 2 == 0  and get_pos_x() % 2 == 0:
				plant(Entities.Tree)
			elif get_pos_y() % 2 == 1  and get_pos_x() % 2 == 1:
				plant(Entities.Tree)
			else:
				plant(Entities.Bush)
			if can_harvest():
				harvest()
				if get_entity_type() != Entities.Tree or Entities.Bush:
					if get_pos_y() % 2 == 0  and get_pos_x() % 2 == 0:
						plant(Entities.Tree)
					elif get_pos_y() % 2 == 1  and get_pos_x() % 2 == 1:
						plant(Entities.Tree)
					else:
						plant(Entities.Bush)
		if get_pos_y() < (get_world_size()-1):
			move(North)
		else:
			move(North)
			move(East)