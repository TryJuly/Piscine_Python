# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    find_ft_type.py                                    :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: seully <seully@student.42.fr>              +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/06/08 16:43:32 by seully            #+#    #+#              #
#    Updated: 2026/06/08 17:09:07 by seully           ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def all_thing_is_obj(object: any) -> int:
	if isinstance(object, list):
		print("List: ", type(object))

	elif isinstance(object, tuple):
		print("Tuple: ", type(object))

	elif isinstance(object, set):
		print("Set: ", type(object))

	elif isinstance(object, dict):
		print("Dict: ", type(object))

	elif isinstance(object, str):
		print(object, "is in the kitchen: ", type(object))

	else:
		print("Type not found")

	return (42)