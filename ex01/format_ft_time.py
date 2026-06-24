# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    format_ft_time.py                                  :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: seully <seully@student.42.fr>              +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/06/02 18:51:05 by seully            #+#    #+#              #
#    Updated: 2026/06/08 16:42:18 by seully           ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

import time
temps = time.time()
hours = time.localtime()
date = time.strftime("%b %d %Y", hours)


print(f"Seconds since January 1, 1970: {temps:,.4f} or {temps:.2e} in scientific notation.")
print(date)