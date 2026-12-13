def has_sub_level(root, level):
    current_level = 0
    for i in range(len(root)):
      if root[i] is None:
        current_level += 1
      if current_level == level:
        return True
    return False

def level_elements(root, level):
    result = []
    current_level = 0
    for i in range(len(root)):
      if root[i] is None:
        current_level += 1
      if current_level == level:
        result.append(root[i])
    return result

def preorder_recursive(root, level):
    if has_sub_level(root, level):
        return [level_elements(root, level)] + preorder_recursive(root, level + 1)

    return []

def preorder(root):
    return preorder_recursive(root, 0)
