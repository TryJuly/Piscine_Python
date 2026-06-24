# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    Hello.py                                           :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: seully <seully@student.42.fr>              +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/06/02 18:14:25 by seully            #+#    #+#              #
#    Updated: 2026/06/02 18:50:32 by seully           ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello" : "titi!"}

ft_list[1] = "World!"
ft_set.remove("tutu!")
ft_set.add("Lausanne!")
ft_tuple = ("Hello", "Suisse!")
ft_dict["Hello"] = "42Lausanne!"

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)