def add_item(my_list, item):
    """Додає елемент до списку."""
    my_list.append(item)
    return my_list

def remove_item(my_list, item):
    """Видаляє елемент зі списку, якщо він є."""
    if item in my_list:
        my_list.remove(item)
    return my_list

def show_list(my_list):
    """Виводить список на екран."""
    print("Поточний список:", my_list)
