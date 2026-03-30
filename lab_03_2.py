
def find_common_participants(str_participants_1, str_participants_2, delimiter =','):
    str_participants_1 = str_participants_1.split(delimiter)
    str_participants_2 = str_participants_2.split(delimiter)
    common_participants = list(set(str_participants_1).intersection(str_participants_2))
    return sorted(common_participants)

participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

result = find_common_participants(participants_first_group, participants_second_group, delimiter ='|')
print(result)
