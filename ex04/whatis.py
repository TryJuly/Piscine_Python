# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    whatis.py                                          :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: seully <seully@student.42.fr>              +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/06/23 17:25:35 by seully            #+#    #+#              #
#    Updated: 2026/06/24 07:49:23 by seully           ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

import sys

if len(sys.argv) > 2:
    print("AssertionError: more than one argument is provided.")
    exit()
elif len(sys.argv) < 2:
    print("")
    exit()

try:
    number = int(sys.argv[1])
except ValueError:
    print("AssertionError: argument is not an integer.")
    exit()

if number % 2 == 0:
    print("I'm Even.")
    exit()
else:
    print("I'm Odd.")