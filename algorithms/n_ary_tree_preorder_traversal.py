def preorder(root: list[int | None]) -> list[int]:
    if not root or root[0] is None:
        return []

    children = [[] for _ in root]
    parents = [0]
    parent = 0

    for i in range(2, len(root)):
        if root[i] is None:
            parent += 1
        else:
            children[parents[parent]].append(i)
            parents.append(i)

    result = []

    def dfs(i):
        result.append(root[i])

        for child in children[i]:
            dfs(child)

    dfs(0)

    return result