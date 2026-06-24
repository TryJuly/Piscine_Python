# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    NULL_not_found.py                                  :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: seully <seully@student.42.fr>              +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/06/08 17:12:22 by seully            #+#    #+#              #
#    Updated: 2026/06/23 17:14:42 by seully           ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

import math

def NULL_not_found(object: any) -> int:

	if object is None:
		print("Nothing: ", object, type(object))
	elif isinstance(object, float) and math.isnan(object):
		print("Cheese:", object , type(object))
	elif object == False:
		print("Fake:", object , type(object))
	elif object == 0:
		print("Zero:", object , type(object))
	elif object == "":
		print("Empty:", type(object))
	else:
		print("Type not found")
		return (1)

	return (0)